# Environment Setup Guide

## Step 1: Create Virtual Environment

```powershell
# Create a virtual environment named 'venv'
python -m venv venv
```

## Step 2: Activate Virtual Environment

```powershell
# Activate the virtual environment (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# If you get an execution policy error, run this first:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Step 3: Install Dependencies

```powershell
# Install required packages
pip install -r requirements.txt

# Install Jupyter Notebook (for running the notebook)
pip install jupyter notebook

# Install matplotlib (for visualizations in the notebook)
pip install matplotlib

# Optional: Install openpyxl (for Excel export in notebook)
pip install openpyxl
```

## Step 4: Install the Package in Development Mode

```powershell
# Install the omie-data package in editable mode
pip install -e .
```

## Step 5: Launch Jupyter Notebook

```powershell
# Start Jupyter Notebook
jupyter notebook
```

This will open Jupyter in your browser. Navigate to `test_omie_data.ipynb` and run the cells.

## Alternative: Update requirements.txt

You can also add all dependencies to `requirements.txt` and install everything at once.
