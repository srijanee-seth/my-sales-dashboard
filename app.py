import os
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import streamlit as st


def generate_mock_sales_csv(file_path: str = "mock_sales.py", rows: int = 100) -> None:
    """Generate mock sales data and save as CSV-formatted file."""
    np.random.seed(42)

    products = ["Laptop", "Phone", "Tablet", "Monitor", "Headphones"]
    regions = ["North", "South", "East", "West"]
    start_date = datetime.today() - timedelta(days=180)

    # Sidebar filter for region selection
    selected_region = st.sidebar.selectbox("Select Region", ["All"] + regions)

    dates = [
        (start_date + timedelta(days=int(x))).date()
        for x in np.random.randint(0, 181, size=rows)
    ]
    units_sold = np.random.randint(1, 25, size=rows)
    unit_prices = np.random.randint(50, 1500, size=rows)
    revenue = units_sold * unit_prices

    df = pd.DataFrame(
        {
            "Date": dates,
            "Product": np.random.choice(products, size=rows),
            "Region": np.random.choice(regions, size=rows),
            "Revenue": revenue.astype(float),
            "Units_Sold": units_sold,
        }
    ).sort_values("Date")

    df.to_csv(file_path, index=False)


st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Dashboard")

csv_file = "mock_sales.py"
if not os.path.exists(csv_file):
    generate_mock_sales_csv(csv_file, rows=100)

df = pd.read_csv(csv_file)
df["Date"] = pd.to_datetime(df["Date"])

total_revenue = float(df["Revenue"].sum())
st.metric("Total Revenue", f"${total_revenue:,.2f}")

revenue_over_time = (
    df.groupby("Date", as_index=False)["Revenue"].sum().sort_values("Date")
)
st.subheader("Revenue Over Time")
st.line_chart(revenue_over_time.set_index("Date")["Revenue"])

revenue_by_region = (
    df.groupby("Region", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
)
st.subheader("Revenue by Region")
st.bar_chart(revenue_by_region.set_index("Region")["Revenue"])
