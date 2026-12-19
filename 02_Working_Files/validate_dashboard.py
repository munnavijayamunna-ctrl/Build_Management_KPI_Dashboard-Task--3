import sys
import pandas as pd

file_path = sys.argv[1] if len(sys.argv) > 1 else "01_Input_Files/cleaned_transactions.csv"

try:
    df = pd.read_csv(file_path)

    if df.empty:
        print("VALIDATION FAILED - Input file has no rows.")
        sys.exit(1)

    required = ["quantity", "unit_price", "unit_cost"]
    missing = [col for col in required if col not in df.columns]

    if missing:
        print("VALIDATION FAILED - Missing columns:", ", ".join(missing))
        sys.exit(1)

    errors = []

    if (df["quantity"] <= 0).any():
        errors.append("Invalid quantity found: quantity must be greater than zero.")

    if (df["unit_price"] < 0).any():
        errors.append("Invalid unit_price found.")

    if (df["unit_cost"] < 0).any():
        errors.append("Invalid unit_cost found.")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print("-", error)
        sys.exit(1)

    print("VALIDATION PASSED")

except pd.errors.EmptyDataError:
    print("VALIDATION FAILED - Input file is empty.")
    sys.exit(1)

except FileNotFoundError:
    print("VALIDATION FAILED - Input file not found.")
    sys.exit(1)