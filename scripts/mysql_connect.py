from sqlalchemy import create_engine
import pandas as pd

# ----------- CONFIGURATION -----------

# Replace these values with your actual MySQL credentials
username = 'root'              # Typically 'root' for local dev
password = '9100848215'      # Your MySQL password
host = 'localhost:3306'             # Change if running on another machine
database = 'finance_analysis_new'  # Name of your database

# ----------- CONNECTION STRING -----------

# Format: 'mysql+mysqlconnector://user:password@host/database'
engine = create_engine(
    f'mysql+mysqlconnector://{username}:{password}@{host}/{database}'
)

# ----------- DATA QUERY -----------

try:
    # The table you want to load (change if needed)
    table_name = 'cleaned_financials'

    # SQL query to fetch all rows
    query = f'SELECT * FROM {table_name}'

    # Read results into pandas DataFrame
    df = pd.read_sql(query, engine)

    # Print the first 5 rows
    print(f"First few rows of '{table_name}' table:")
    print(df.head())

except Exception as e:
    print("Error connecting to MySQL or fetching data:")
    print(e)
