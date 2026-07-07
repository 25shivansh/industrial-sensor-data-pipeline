"""Cleaning helpers for preparing raw dataset records."""
import pandas as pd
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
	"""Return a cleaned copy of the DataFrame."""
	cleaned_df = df.copy()
	cleaned_df.columns = cleaned_df.columns.str.strip()
	cleaned_df = cleaned_df.drop_duplicates().dropna()

	if "Type" in cleaned_df.columns:
		cleaned_df["Type"] = cleaned_df["Type"].astype(str).str.upper()

	return cleaned_df.reset_index(drop=True)