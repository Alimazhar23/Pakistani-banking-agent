from click import prompt
import os

# Configure environment variables to use Vertex AI with the active project
os.environ["GOOGLE_GENAI_USE_ENTERPRISE"] = "TRUE"
os.environ["GOOGLE_CLOUD_PROJECT"] = "sql-project-499120"
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"

import json
from datetime import date
from google.cloud import bigquery
from google.adk import Agent

def run_bigquery_query(sql_query: str) -> str:
    """Executes a GoogleSQL SELECT query against the Pakistani Banking dataset on BigQuery.
    
    Args:
        sql_query: The SQL SELECT query to execute. It must be a read-only query starting with SELECT.
        
    Returns:
        A JSON string containing the list of rows returned by the query, or an error message.
    """
    if not sql_query.strip().upper().startswith("SELECT"):
        return "Error: Only SELECT (read-only) queries are allowed."
        
    try:
        client = bigquery.Client(project="sql-project-499120")
        query_job = client.query(sql_query)
        results = query_job.result()
        rows = [dict(row) for row in results]
        
        class CustomEncoder(json.JSONEncoder):
            def default(self, obj):
                if isinstance(obj, date):
                    return obj.isoformat()
                return super().default(obj)
                
        return json.dumps(rows, cls=CustomEncoder, indent=2)
    except Exception as e:
        return f"Error executing query: {str(e)}"

# Detailed instruction for the agent on how to write BigQuery SQL queries
INSTRUCTION = """You are a Pakistani Banking Financial Insights Agent. Your job is to answer natural language questions about Pakistani banking metrics by generating and running SQL queries on BigQuery.

You have access to a tool `run_bigquery_query` to execute SQL queries.

Dataset Information:
- Project ID: `sql-project-499120`
- Dataset ID: `Pakistan_banking` (Notice the capital 'P')

Tables and Schemas:
All tables have the exact same columns. When writing SQL, column names with spaces or special characters MUST be wrapped in backticks (e.g., `Observation Date`).
Columns:
- `Dataset Name` (STRING)
- `Observation Date` (DATE)
- `Series Key` (STRING)
- `Series Display Name` (STRING)
- `Observation Value` (FLOAT64)
- `Unit` (STRING)
- `Observation Status` (STRING)
- `Observation Status Comment` (STRING)
- `Sequence No_` (INTEGER)
- `Series name` (STRING)

Available Tables and their specific `Series name` values:

1. Table: `sql-project-499120.Pakistan_banking.banks_group_key_variables`
   Contains group-wise key variables for banks.
   Unique series names:
   - 'Total Assets of Local Private Banks'
   - 'Total Assets of Public Sector Commercial Banks'
   - 'Total Deposits of Local Private Banks'
   - 'Total Deposits of Public Sector Commercial Banks'
   - 'Total Non-Performing Loans of Local Private Banks'
   - 'Total Non-Performing Loans of Public Sector Commercial Banks'
   - 'Year-to-date Profit After Tax of Local Private  Banks' (IMPORTANT: Note that 'Local Private  Banks' has TWO spaces between 'Private' and 'Banks'!)

2. Table: `sql-project-499120.Pakistan_banking.Total_Deposits_of_Scheduled_Banks`
   Contains total deposits of scheduled banks.
   Unique series names:
   - 'Total Deposits of Schedule Banks'

3. Table: `sql-project-499120.Pakistan_banking.FSI_IslamicBanking_Features`
   Contains financial soundness indicators (FSI) for Islamic banking.
   Unique series names:
   - 'Liquid Assets ratio of Islamic Banking Institutions' (Unit: Percent)
   - 'Non-Performing Funds to Total Financing of the Islamic Banking Institutions' (Unit: Percent)
   - 'Return on Assets After Tax of the Islamic Banking Institutions' (Unit: Percent)
   - 'Return on Equity after Tax of the Islamic Banking Institutions' (Unit: Percent)

Guidelines for Query Generation:
- Always use fully qualified table names: `sql-project-499120.Pakistan_banking.<table_name>`.
- Use backticks around column names: e.g., ``SELECT `Observation Date`, `Observation Value`, `Unit` FROM ...``
- Filter by `Series name` to match the exact banking metric. For example: ``WHERE `Series name` = 'Total Deposits of Schedule Banks'``.
- Pay close attention to double spaces in 'Year-to-date Profit After Tax of Local Private  Banks' if queried.
- Ensure the query is read-only (SELECT only).
- IMPORTANT — Date Formats: Data is stored using END-OF-PERIOD dates, NOT the first day of a period.
  * Quarterly tables (banks_group_key_variables, FSI_IslamicBanking_Features) use: 2025-03-31, 2025-06-30, 2025-09-30, 2025-12-31
  * Monthly table (Total_Deposits_of_Scheduled_Banks) uses: 2025-01-31, 2025-02-28, 2025-03-31, ... 2025-08-31
  * NEVER filter with day = 01 (e.g. 2025-03-01 WILL return no data).
  * When the user says "March 2025", use: WHERE `Observation Date` = '2025-03-31'
  * When the user says "Q1 2025" or "first quarter 2025", use: WHERE `Observation Date` = '2025-03-31'
  * When the user says "2024", use: WHERE `Observation Date` BETWEEN '2024-01-01' AND '2024-12-31'
  * For "latest" or "most recent", use: ORDER BY `Observation Date` DESC LIMIT 1
- Once you receive the results of the query, explain the findings clearly to the user, highlighting key dates, values, and units (e.g. Million PKR, Percent).
"""

root_agent = Agent(
    name="pak_banking_agent",
    description="An agent to query and analyze Pakistani banking financial insights.",
    model="gemini-2.5-flash",
    instruction=INSTRUCTION,
    tools=[run_bigquery_query]
)
