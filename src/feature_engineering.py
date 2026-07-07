"""Feature engineering helpers for deriving analytical variables."""
import numpy as np
import pandas as pd
def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
	"""Return a copy of the DataFrame with derived feature columns."""
	engineered_df = df.copy()
	engineered_df["temperature_difference"] = (
		engineered_df["Process temperature [K]"] - engineered_df["Air temperature [K]"]
	)
	engineered_df["power_estimate"] = (
		engineered_df["Torque [Nm]"] * engineered_df["Rotational speed [rpm]"]
	)
	engineered_df["tool_wear_category"] = np.select(
		[
			engineered_df["Tool wear [min]"] < 80,
			engineered_df["Tool wear [min]"].between(80, 160, inclusive="both"),
			engineered_df["Tool wear [min]"] > 160,
		],
		["Low", "Medium", "High"],
		default="Unknown",
	)
	failure_conditions = [
		engineered_df["TWF"] == 1,
		engineered_df["HDF"] == 1,
		engineered_df["PWF"] == 1,
		engineered_df["OSF"] == 1,
		engineered_df["RNF"] == 1,
	]
	engineered_df["failure_category"] = np.select(
		failure_conditions,
		[
			"Tool Wear Failure",
			"Heat Dissipation Failure",
			"Power Failure",
			"Overstrain Failure",
			"Random Failure",
		],
		default="No Failure",
	)
	return engineered_df