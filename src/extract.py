from pathlib import Path

import pandas as pd
def extract_data(file_path: str) -> pd.DataFrame:
    """Read a CSV file into a pandas DataFrame."""
    csv_path = Path(file_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    try:
        data = pd.read_csv(csv_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"CSV file is empty: {file_path}") from exc

    if data.empty:
        raise ValueError(f"CSV file is empty: {file_path}")

    return data