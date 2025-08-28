
# Machine-Learning-Financial-Analysis-Project
Machine Learning Financial Analysis Project automates financial data collection, applies ML models to provide pros and cons insights on company financials, and integrates with a MySQL database and PHP frontend for visualization of 100+ companies’ financial health.

# Machine Learning Financial Analysis Project

## Project Overview

This project automates the retrieval of financial data for companies, applies machine learning techniques to generate meaningful financial insights (pros and cons), and stores results in a MySQL database for visualization via a web frontend. It supports analysis of 100+ companies, enabling real-time or manual batch runs while visualizing key financial metrics and trends for decision support.

## Tech Stack

- **Programming Language:** Python  
- **Database:** MySQL  
- **Frontend:** Custom PHP/HTML/CSS/JavaScript web application  
- **Python Libraries:** Pandas, Requests, SQLAlchemy, Scikit-learn  
- **Tools:** VS Code IDE, MySQL Workbench, local or cloud MySQL server  

## Data Source and API

- Data fetched from an external API:  
  `https://bluemutualfund.in/server/api/company.php`  
- API parameters:  
  - `id`: company identifier (e.g., TCS, HDFCBANK)  
  - `api_key`: authorization key  
- Returns structured financial data: balance sheet, profit & loss, cash flow, and metrics.

## Project Workflow

1. Load company IDs from the Nifty100Companies Excel/CSV file.  
2. Query the API for each company’s financial data.  
3. Perform machine learning analysis to classify metrics into pros (>10%) and cons (<10%).  
4. Store ML-generated insights and metrics into MySQL `ml` table.  
5. Display insights and charts on the frontend web interface by company.

## Machine Learning Logic

- Values > 10% are considered pros with positive statements.  
- Values between 0% and 10% flagged as cons denoting underperformance.  
- Zero or missing data marked as unavailable.  
- Up to 3 pros and 3 cons generated per company for concise reporting.

## Database Schema

- Core tables:  
  - `companies`: Master company metadata  
  - `ml`: Stores analysis results with `company_id`, `pros`, `cons`  
- Schema imported from provided SQL dump (`ml.sql`) and maintained with SQLAlchemy.

## Backend Batch Script

- `batch_pros_cons_to_mysql.py`:  
  - Fetches data from API  
  - Applies ML analysis  
  - Performs bulk insert/update in MySQL  
- Logs progress and errors during execution.

## Frontend Web Application

- Hosted at: `https://bluemutualfund.in/app1/`  
- Features include:  
  - Company overview pages with financial charts  
  - ML-generated pros and cons display  
- Future plans: search, filter, multi-company comparison, batch run buttons.

## Setup Instructions

### Database Setup

1. Import `ml.sql` file via MySQL Workbench or CLI.  
2. Confirm existence of `ml` and `companies` tables.

### Python Environment

1. Create virtual environment:

python -m venv finance-env

2. Activate environment:
- Windows: `finance-env\Scripts\activate`  
- Linux/macOS: `source finance-env/bin/activate`

3. Install dependencies:

pip install pandas requests sqlalchemy mysql-connector-python scikit-learn

4. Configure API key and MySQL credentials in Python scripts.

## Running the Batch ML Script

python scripts/batch_pros_cons_to_mysql.py

Monitor terminal output and verify inserted records.

## Testing and Quality Assurance

- Unit tests for API calls, ML logic, and DB operations.  
- Manual testing for frontend and UI functionality.  
- Integration testing covering full data flow.  
- Planned CI/CD workflow.

## Troubleshooting & FAQs

- **No data visible?** Check API key and data availability.  
- **DB insert errors?** Verify schema compatibility.  
- **Frontend issues?** Confirm DB is populated and frontend loads correct data.

## Future Enhancements

- Add UI controls for batch processing.  
- Extend ML models and features.  
- Develop REST API backend.  
- Enhance frontend with search/filter/comparison.  
- Automate testing and deployment.

## References

- [Pandas Documentation](https://pandas.pydata.org/)  
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)  
- [Scikit-learn Documentation](https://scikit-learn.org/)  
- [MySQL Workbench](https://www.mysql.com/products/workbench/)

 c6728d5 (Initial commit - Machine Learning Financial Analysis Project)
