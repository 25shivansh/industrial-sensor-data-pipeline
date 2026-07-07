"""Entry point for the industrial sensor ETL pipeline."""
from pathlib import Path
from src.clean import clean_data
from src.extract import extract_data
from src.feature_engineering import engineer_features
from src.load import load_data
from src.validate import validate_data
def main() -> None:
	"""Run the ETL pipeline end to end."""
	dataset_path = Path(__file__).resolve().parent / "data" / "raw" / "ai4i2020.csv"
	df = extract_data(str(dataset_path))
	validation_results = validate_data(df)
	missing_values = any(count > 0 for count in validation_results["missing_values"].values())
	other_issues = (
		validation_results["duplicate_rows"] > 0
		or validation_results["invalid_machine_types"] > 0
		or validation_results["negative_tool_wear"] > 0
		or validation_results["non_positive_rotational_speed"] > 0
	)
	issues_found = missing_values or other_issues
	if issues_found:
		print("Validation completed with warnings.")
	else:
		print("Validation completed. No data quality issues found.")
	for column, count in validation_results["missing_values"].items():
		if count > 0:
			print(f"Warning: Column '{column}' has {count} missing values.")
	if validation_results["duplicate_rows"] > 0:
		print(f"Warning: {validation_results['duplicate_rows']} duplicate rows found.")
	if validation_results["invalid_machine_types"] > 0:
		print(f"Warning: Found {validation_results['invalid_machine_types']} invalid machine types.")
	if validation_results["negative_tool_wear"] > 0:
		print(f"Warning: Found {validation_results['negative_tool_wear']} records with negative tool wear.")
	if validation_results["non_positive_rotational_speed"] > 0:
		print(f"Warning: Found {validation_results['non_positive_rotational_speed']} records with non-positive rotational speed.")
	df = clean_data(df)
	df = engineer_features(df)
	processed_path = Path(__file__).resolve().parent / "data" / "processed" / "processed_sensor_data.csv"
	processed_path.parent.mkdir(parents=True, exist_ok=True)
	df.to_csv(processed_path, index=False)
	load_data(df)


if __name__ == "__main__":
    main()
