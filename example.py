"""
Example usage of omie-data library.
"""

from datetime import datetime
from omie_data import get_omie_data

# Example: Fetch data for October 1, 2025
date = datetime(2025, 10, 1)
print(f"Fetching OMIE data for {date.date()}...")

df = get_omie_data(date)

if df is not None:
    print(f"\nSuccessfully fetched data!")
    print(f"Shape: {df.shape}")
    print(f"\nFirst few rows:")
    print(df.head())
    print(f"\nAvailable metrics:")
    print(df['Metric'].unique())
else:
    print("Data not available for this date.")
