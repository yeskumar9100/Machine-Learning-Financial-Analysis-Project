def generate_pros_cons(financial_data):
    insights = []
    pros = []
    cons = []

    # Example metrics from API
    metrics = {
        "ROE": float(financial_data.get("roce_percentage", 0)),
        "Dividend Payout": float(financial_data.get("dividend_payout", 0)),
        "Sales Growth": float(financial_data.get("sales_growth", 0)),
        "Profit Growth": float(financial_data.get("profit_growth", 0)),
    }

    titles = {
        "ROE": "Company has a good return on equity (ROE)",
        "Dividend Payout": "Company has been maintaining a healthy dividend payout",
        "Sales Growth": "Company's median sales growth",
        "Profit Growth": "Company has delivered good profit growth",
    }

    # Algorithmic logic for pros/cons
    for metric, value in metrics.items():
        if value > 10:
            pros.append(f"{titles[metric]}: {value}%")
        elif value < 10:
            cons.append(f"{titles[metric]} is low: {value}%")

    # Limit to 3 pros/cons each.
    pros = pros[:3]
    cons = cons[:3]

    return {
        "pros": pros,
        "cons": cons
    }

# Example usage
company_financial_data = {
    "roce_percentage": "64.30",
    "dividend_payout": "66.2",
    "sales_growth": "28.3",
    "profit_growth": "23.0"
}

result = generate_pros_cons(company_financial_data)
print("Pros:", result["pros"])
print("Cons:", result["cons"])
