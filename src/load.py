"""Loading helpers for writing processed data to PostgreSQL."""
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
def load_data(df: pd.DataFrame, table_name: str = "sensor_data") -> None:
	"""Load a DataFrame into PostgreSQL, replacing the target table."""
	load_dotenv()
	engine = create_engine(
		f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
		f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
	)
	df.to_sql(table_name, engine, if_exists="replace", index=False)