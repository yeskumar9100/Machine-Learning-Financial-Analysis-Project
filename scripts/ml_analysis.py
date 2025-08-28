# ml_analysis.py
def analyze_metrics(cleaned_data):
    pros, cons = [], []

    # Rule-based logic
    metrics_defs = {
        "ROE": cleaned_data.get("roce_percentage", 0),
        "Dividend Payout": cleaned_data.get("dividend_payout", 0),
        "Sales Growth": cleaned_data.get("compounded_sales_growth", 0),
        "Profit Growth": cleaned_data.get("compounded_profit_growth", 0)
    }

    titles = {
        "ROE": "good return on equity (ROE)",
        "Dividend Payout": "healthy dividend payout",
        "Sales Growth": "median sales growth",
        "Profit Growth": "good profit growth"
    }

    for metric, value in metrics_defs.items():
        if value > 10:
            pros.append(f"Company has a {titles[metric]}: {value}%")
        elif 0 < value < 10:
            cons.append(f"{titles[metric]} is low: {value}%")
        else:
            cons.append(f"{titles[metric]} data unavailable or zero")

    return {"pros": pros[:3], "cons": cons[:3]}
