import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

df = pd.read_csv("Luxury_Housing_Cleaned.csv")

username = "root"
password = "Jinaldodiya@15"
host = "localhost"
port = 3306
database = "luxury_housing"

encoded_password = quote_plus(password)

engine = create_engine(
    f"mysql+pymysql://{username}:{encoded_password}@{host}:{port}/{database}"
)

df.to_sql(
    name="luxury_housing_data",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data Loaded Successfully into MySQL!")