from data_cleaning import clean_financial_data
from ml_analysis import analyze_metrics

# Example raw data (from API)
raw_data = {
    "roce_percentage": "18%",
    "dividend_payout": "7.5%",
    "compounded_sales_growth": "15",
    "compounded_profit_growth": "9%",
    "other_field": None
}

cleaned = clean_financial_data(raw_data)
result = analyze_metrics(cleaned)
print(result)
