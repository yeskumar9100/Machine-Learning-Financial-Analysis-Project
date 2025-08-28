# data_cleaning.py
import pandas as pd

def clean_financial_data(data):
    # Remove nulls, invalids
    cleaned = {k: v if v not in [None, '', 'NA'] else 0 for k, v in data.items()}
    # Convert numeric strings to float
    for k in ['roce_percentage', 'dividend_payout', 'compounded_sales_growth', 'compounded_profit_growth']:
        if k in cleaned:
            try:
                cleaned[k] = float(str(cleaned[k]).replace('%', '').strip())
            except:
                cleaned[k] = 0
    return cleaned
