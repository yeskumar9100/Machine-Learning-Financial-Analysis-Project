from sqlalchemy import create_engine
import pandas as pd

engine = create_engine('mysql+mysqlconnector://root:9100848215@localhost:3306/finance_analysis_new')

df = pd.read_sql('SELECT * FROM cleaned_financials', engine)
print(df.head())
print(df.isnull().sum())
import json
df_data_expanded = df['data'].apply(json.loads).apply(pd.Series)
df = pd.concat([df, df_data_expanded], axis=1).drop('data', axis=1)
print(df.head())
