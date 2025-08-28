import pandas as pd
import requests
import time
from sqlalchemy import create_engine

# Load company IDs from CSV
company_ids = pd.read_csv('company_id.csv')['company_id'].tolist()

API_URL = 'https://bluemutualfund.in/server/api/company.php'
API_KEY = 'ghfkffu6378382826hhdjgk'

def fetch_company_data(company_id):
    params = {'id': company_id, 'api_key': API_KEY}
    response = requests.get(API_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"API request failed for {company_id} with status {response.status_code}")
        return None

def generate_pros_cons(financial_data):
    pros = []
    cons = []
    def safe_float(val):
        try:
            return float(val)
        except:
            return 0

    # Extract metrics safely
    roec = safe_float(financial_data.get("roce_percentage", 0))
    div_payout = safe_float(financial_data.get("dividend_payout", 0))

    # Default zero for sales and profit growth
    sales_growth = 0
    profit_growth = 0

    # Try to extract sales and profit growth from 'analysis' if present
    analysis_list = financial_data.get('analysis', [])
    for item in analysis_list:
        # "compounded_sales_growth" and "compounded_profit_growth" keys example
        if "compounded_sales_growth" in item:
            try:
                sales_growth = float(item["compounded_sales_growth"].split(":")[-1].replace("%","").strip())
            except:
                sales_growth = 0
        if "compounded_profit_growth" in item:
            try:
                profit_growth = float(item["compounded_profit_growth"].split(":")[-1].replace("%","").strip())
            except:
                profit_growth = 0

    metrics = {
        "ROE": roec,
        "Dividend Payout": div_payout,
        "Sales Growth": sales_growth,
        "Profit Growth": profit_growth,
    }

    titles = {
        "ROE": "Company has a good return on equity (ROE)",
        "Dividend Payout": "Company has been maintaining a healthy dividend payout",
        "Sales Growth": "Company's median sales growth",
        "Profit Growth": "Company has delivered good profit growth",
    }

    for metric, value in metrics.items():
        if value > 10:
            pros.append(f"{titles[metric]}: {value}%")
        elif 0 < value < 10:  # Only positive but low values considered cons
            cons.append(f"{titles[metric]} is low: {value}%")
        elif value == 0:
            cons.append(f"{titles[metric]} data unavailable or zero")

    # Limit to 3 each
    pros = pros[:3]
    cons = cons[:3]

    return {"pros": pros, "cons": cons}

def main():
    results = []
    failed_ids = []

    # Setup MySQL connection
    engine = create_engine('mysql+mysqlconnector://root:9100848215@localhost:3306/finance_analysis_new')

    for company_id in company_ids:
        data = fetch_company_data(company_id)
        if data and 'company' in data:
            financial_metrics = data['company']
            # Include 'analysis' key if exists for sales/profit growth extraction
            if 'analysis' in data:
                financial_metrics['analysis'] = data['analysis']
            else:
                financial_metrics['analysis'] = []

            analysis = generate_pros_cons(financial_metrics)
            results.append({
                "company_id": company_id,
                "pros": ', '.join(analysis["pros"]),
                "cons": ', '.join(analysis["cons"])
            })
        else:
            failed_ids.append(company_id)
            print(f"Data not found or invalid for company: {company_id}")

        time.sleep(0.25)  # to avoid API rate limit

    # Convert to DataFrame
    df_results = pd.DataFrame(results)
    print(df_results.columns)
    print(df_results.head())


    # Save to MySQL (appending)
    try:
        df_results.to_sql('ml', con=engine, if_exists='append', index=False, method='multi', chunksize=500)
        print(f"Uploaded {len(df_results)} company analyses to MySQL.")
    except Exception as e:
        print(f"Error uploading data to DB: {e}")

    if failed_ids:
        print(f"Failed to fetch data for {len(failed_ids)} companies:", failed_ids)

if __name__ == '__main__':
    main()
