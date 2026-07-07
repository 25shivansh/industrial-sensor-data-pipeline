"""Validation helpers for basic dataset quality checks."""
import pandas as pd
def validate_data(df: pd.DataFrame) -> dict:
	"""Validate key data quality rules without modifying the DataFrame."""
	results = {
		"missing_values": df.isna().sum().to_dict(),
		"duplicate_rows": int(df.duplicated().sum()),
		"invalid_machine_types": 0,
		"negative_tool_wear": 0,
		"non_positive_rotational_speed": 0,
	}

	if "Type" in df.columns:
		results["invalid_machine_types"] = int((~df["Type"].isin(["L", "M", "H"])).sum())

	if "Tool wear [min]" in df.columns:
		results["negative_tool_wear"] = int((df["Tool wear [min]"] < 0).sum())

	if "Rotational speed [rpm]" in df.columns:
		results["non_positive_rotational_speed"] = int((df["Rotational speed [rpm]"] <= 0).sum())

	return results