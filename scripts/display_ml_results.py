from sqlalchemy import create_engine
import pandas as pd

engine = create_engine('mysql+mysqlconnector://root:9100848215@localhost:3306/finance_analysis_new')
df = pd.read_sql('SELECT * FROM ml LIMIT 10', engine)

for idx, row in df.iterrows():
    print(f"Company: {row['company_id']}")
    print(f"Pros: {row['pros']}")
    print(f"Cons: {row['cons']}")
    print("-" * 50)
