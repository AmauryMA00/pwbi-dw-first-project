import requests, json
import pandas as pd

dim_customers = pd.read_csv("resources/dim_customers.csv");
dim_products = pd.read_csv("resources/dim_products.csv");
fact_sales = pd.read_csv("resources/fact_sales.csv");

prompt = f"""
You are an expert data analyst. Analyze these clean tables from a star schema model and give me actionable insights for Power BI.
This analysis is a year-over-year comparison, in this case from 2011 to 2012.

Model context:
- fact_sales is the main fact table.
- dim_customers and dim_products are dimension tables related to fact_sales.
- The analysis should focus on relationships between sales, customers, and products.
- There are some columns that I created myself; do not take them into account. Below I show the columns I created:
  In dim_customers I created 'last_name clean', Index, full_name.
  In dim_products I did not create any new columns.
  In fact_sales I did not create any new columns.

What do I currently have in Power BI?
Let me explain what I currently have so you can suggest improvements or changes. My project is divided into the following 3 pages:

- Overview:
  I have KPIs for total number of orders, total sales, and total profit comparing 2011 and 2012.
  A line chart comparing the number of orders in 2011 and 2012, where the X axis shows the months and the Y axis shows the number of orders.
  A bar chart showing profit by month for both years.
  A table showing all orders grouped by year and month, with the following columns: year, number of orders, total sales amount, and total profit.

- Where it changed?:
  I have KPIs for top subcategory in 2012 and 2011, worst product in 2011 and 2012.
  A KPI for total number of orders, profit, and the percentage increase in profit compared to last year, which in this case is 2011.
  A bar chart where the X axis shows countries, the Y axis shows the number of orders, and the legend compares 2011 and 2012.
  A bar chart of orders by category.
  A table with all products and their change from 2011 to 2012, including percentage increases in number of orders, sales, and profit.

- Detail:
  I have KPIs for the top customer in 2011 and 2012, the best product in 2011 and 2012, and the average order price in 2011 and 2012.
  A bar chart showing number of orders with product line and year.
  A bar chart of customer gender for customers who placed orders in 2011 and 2012.
  A bar chart of customer marital status for customers who placed orders in 2011 and 2012.


dim_customers:
- shape: {dim_customers.shape}
- columns: {list(dim_customers.columns)}
- sample:
{dim_customers.head(5).to_csv(index=False)}

dim_products:
- shape: {dim_products.shape}
- columns: {list(dim_products.columns)}
- sample:
{dim_products.head(5).to_csv(index=False)}

fact_sales:
- shape: {fact_sales.shape}
- columns: {list(fact_sales.columns)}
- sample:
{fact_sales.head(5).to_csv(index=False)}

What do I want for you? Be aware to not repeat what I told you I had now in my Power BI project:
1. Key business insights.
2. Suggested KPIs.
3. Possible Power BI visualizations.
4. Interesting anomalies, patterns, or segmentations.
5. Improvements about the Power BI information I told you.

Recommendations to improve the model or the dashboard.
"""

# The ip was hidden
url = "http://ip.ip.ip.ip/api/generate"

payload = {
    "model": "qwen2.5:14b",
    "prompt": prompt,
    "stream": True
}
print("Enviando solicitud...")
r = requests.post(url, json=payload, stream=True)
print("Respuesta recibida, entrando al stream...")

for line in r.iter_lines():
    if line:
        data = json.loads(line)
        print(data.get("response", ""), end="", flush=True)