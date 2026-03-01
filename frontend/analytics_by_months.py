import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

def analytics_months_tab():
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", datetime(2024,8,1), key="month_start")
    with col2:
        end_date = st.date_input("End Date", datetime(2024,10,31), key="month_end")

    if st.button("Get Monthly Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d"),
        }
        response = requests.post(f"{API_URL}/analytics_by_months/", json=payload)

        if response.status_code == 200:
            data = response.json()

            if not data:
                st.warning("No data found for selected date")
            else:
                st.subheader("Expense Breakdown By Months")

                df = pd.DataFrame({
                    "Month Name": list(data.keys()),
                    "Total Expenditures": [data[m]["total"] for m in data]
                })

                st.bar_chart(df.set_index("Month Name")["Total Expenditures"], use_container_width=True)

                st.table(df)

        else:
            st.error("Failed to fetch monthly analytics")




