# Minimal starter: place downloaded CSVs into data/ if automatic download fails.
import os, pandas as pd
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)
print("Place these files in the data/ folder if not downloaded automatically:")
print(" - jkpfactors.csv")
print(" - french.csv")
print(" - macro.csv")
for fname in ['jkpfactors.csv','french.csv','macro.csv']:
    path = os.path.join(DATA_DIR, fname)
    if os.path.exists(path):
        print(f"Found {fname}:")
        print(pd.read_csv(path, nrows=3))
    else:
        print(f"{fname} not found.")
