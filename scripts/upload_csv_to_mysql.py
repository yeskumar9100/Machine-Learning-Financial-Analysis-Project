import pandas as pd
from sqlalchemy import create_engine
import json

# Load CSV file into pandas DataFrame
df = pd.read_csv('company_id.csv')

# Add sample columns 'report_type' and 'data' with dummy JSON content
df['report_type'] = 'Balance Sheet'  # Example value for all rows

# Create a dummy JSON string for financial data per company
df['data'] = df['company_id'].apply(lambda x: json.dumps({
    "total_assets": 100000,
    "total_liabilities": 50000,
    "company": x
}))

# MySQL connection details
username = 'root'
password = '9100848215'   # Your password
host = 'localhost'
port = 3306
database = 'finance_analysis_new'

# Create the SQLAlchemy engine
engine = create_engine(
    f'mysql+mysqlconnector://{username}:{password}@{host}:{port}/{database}'
)

# Upload data to 'cleaned_financials' table (append mode)
df.to_sql('cleaned_financials', engine, if_exists='append', index=False)

print(f"Uploaded {len(df)} rows into 'cleaned_financials' table.")
