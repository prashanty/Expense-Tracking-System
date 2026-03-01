import streamlit as st
from add_update_ui import add_update_tab
from analytics_ui import analytics_tab
from analytics_by_months import analytics_months_tab

API_URL = "http://127.0.0.1:8000"

st.title("Expense Management system")

# expense_dt = st.date_input("Expense Date: ")
# if expense_dt:
#     st.write(f"Fetching expense for {expense_dt}")


tab1, tab2, tab3 = st.tabs(["Add/Update", "Analytics By Category", "Analytics By Months"])

with tab1:
    add_update_tab()

with tab2:
    analytics_tab()

with tab3:
    analytics_months_tab()