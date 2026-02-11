"""
Main module for fetching OMIE electricity market data.
"""

from datetime import datetime, timedelta
from typing import Optional
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

import pandas as pd


def get_omie_data(date: datetime) -> Optional[pd.DataFrame]:
    """
    Fetch OMIE electricity market data for a given date.
    
    Args:
        date: datetime object representing the date to fetch data for
        
    Returns:
        pandas DataFrame with the market data, or None if the data doesn't exist
        
    Example:
        >>> from datetime import datetime
        >>> from omie_data import get_omie_data
        >>> date = datetime(2025, 10, 1)
        >>> df = get_omie_data(date)
    """
    # Construct URL based on date
    url = _construct_url(date)
    
    # Try to fetch the data
    try:
        response = urlopen(url)
        content = response.read().decode('utf-8', errors='ignore')
    except HTTPError as e:
        if e.code == 404:
            print(f"URL tried (404 Not Found): {url}")
            return None
        print(f"URL tried (HTTP {e.code}): {url}")
        raise
    except URLError as e:
        print(f"URL tried (request failed): {url}")
        return None
    
    # Parse the content into a DataFrame
    df = _parse_omie_txt(content, date)
    # Reshape to one row per 15-min period with start_period, end_period, metrics as columns
    return _reshape_to_periods(df, date)


def get_omie_url(date: datetime) -> str:
    """
    Return the OMIE data URL for a given date (useful for debugging).
    
    Args:
        date: datetime object representing the date
        
    Returns:
        The full URL string that would be used to fetch data.
    """
    return _construct_url(date)


def _construct_url(date: datetime) -> str:
    """
    Construct the OMIE URL based on the date.
    
    URL format:
    https://www.omie.es/sites/default/files/dados/AGNO_{yyyy}/MES_{MM}/TXT/INT_PBC_EV_H_1_{dd_MM_yyyy}_{dd_MM_yyyy}.TXT
    """
    yyyy = date.strftime("%Y")
    MM = date.strftime("%m")
    dd_MM_yyyy = date.strftime("%d_%m_%Y")
    
    url = (
        f"https://www.omie.es/sites/default/files/dados/"
        f"AGNO_{yyyy}/MES_{MM}/TXT/"
        f"INT_PBC_EV_H_1_{dd_MM_yyyy}_{dd_MM_yyyy}.TXT"
    )
    return url


def _parse_omie_txt(content: str, date: datetime) -> pd.DataFrame:
    """
    Parse the OMIE TXT file content into a pandas DataFrame.
    
    The file format has:
    - Header rows with metadata
    - Column headers: H1Q1, H1Q2, ..., H24Q4 (96 quarters per day)
    - Data rows with semicolon-separated values
    - Values use comma as decimal separator
    """
    lines = content.strip().split('\n')
    
    # Find the header row with hour/quarter columns (H1Q1, H1Q2, etc.)
    header_idx = None
    for i, line in enumerate(lines):
        if 'H1Q1' in line and 'H24Q4' in line:
            header_idx = i
            break
    
    if header_idx is None:
        raise ValueError("Could not find header row with hour/quarter columns")
    
    # Extract column headers (header line starts with semicolon, so skip first empty element)
    header_line = lines[header_idx]
    header_parts = [col.strip() for col in header_line.split(';')]
    # Skip the first empty element if present, get all non-empty column names
    columns = [col for col in header_parts if col]
    
    # Find data rows (skip empty lines and metadata)
    data_rows = []
    metric_names = []
    
    for i in range(header_idx + 1, len(lines)):
        line = lines[i].strip()
        
        # Skip empty lines
        if not line:
            continue
        
        # Skip lines that are all semicolons (separator lines)
        if line.replace(';', '').strip() == '':
            continue
        
        # Skip metadata lines
        if line.startswith('OMIE') or 'Fecha Emisión' in line:
            continue
        
        # Split by semicolon
        parts = [p.strip() for p in line.split(';')]
        
        # Filter out empty parts at the end
        while parts and not parts[-1]:
            parts.pop()
        
        # Need at least metric name + some values
        if len(parts) < 2:
            continue
        
        # First part is the metric name
        metric_name = parts[0]
        if not metric_name:
            continue
        
        # Remaining parts are values
        values = parts[1:]
        
        # Only process rows that have values (at least some columns)
        if len(values) > 0:
            # Pad or truncate to match column count
            if len(values) < len(columns):
                values.extend([''] * (len(columns) - len(values)))
            elif len(values) > len(columns):
                values = values[:len(columns)]
            
            metric_names.append(metric_name)
            data_rows.append(values)
    
    if not data_rows:
        raise ValueError("No data rows found in the file")
    
    # Create DataFrame
    df = pd.DataFrame(data_rows, columns=columns)
    
    # Add metric name as a column
    df.insert(0, 'Metric', metric_names)
    
    # Convert numeric columns (replace comma with dot, handle spaces)
    for col in columns:
        df[col] = df[col].astype(str).str.replace(',', '.', regex=False)
        df[col] = df[col].str.replace(' ', '', regex=False)
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Add date column
    df['Date'] = date.date()
    
    return df


def _reshape_to_periods(df: pd.DataFrame, date: datetime) -> pd.DataFrame:
    """
    Reshape wide format (one row per metric, columns H1Q1..H24Q4) to long format:
    one row per 15-minute period with start_period, end_period, and each metric as a column.
    H1Q1 = 00:00-00:15, H1Q2 = 00:15-00:30, ..., H24Q4 = 23:45-24:00.
    """
    hour_cols = [c for c in df.columns if c.startswith("H") and "Q" in c]
    hour_cols = sorted(hour_cols, key=lambda x: (int(x[1:].split("Q")[0]), int(x.split("Q")[1])))
    
    base_date = datetime(date.year, date.month, date.day)
    n_periods = len(hour_cols)
    
    start_periods = [base_date + timedelta(minutes=i * 15) for i in range(n_periods)]
    end_periods = [base_date + timedelta(minutes=(i + 1) * 15) for i in range(n_periods)]
    
    result = pd.DataFrame({
        "start_period": start_periods,
        "end_period": end_periods,
    })
    
    for _, row in df.iterrows():
        metric_name = row["Metric"]
        result[metric_name] = [row[col] for col in hour_cols]
    
    return result
