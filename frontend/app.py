import requests
import streamlit as st
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.title("Expense Management system")

# expense_dt = st.date_input("Expense Date: ")
# if expense_dt:
#     st.write(f"Fetching expense for {expense_dt}")


tab1, tab2 = st.tabs(["Add/Update", "Analytics"])
with tab1:
    selected_date = st.date_input("Enter Date", datetime(2024,8,1), label_visibility="collapsed")
    # Clear form when date changes
    # if "last_date" not in st.session_state or st.session_state["last_date"] != selected_date:
    #     st.session_state["last_date"] = selected_date
    #     for i in range(5):
    #         st.session_state.pop(f"amount_{i}", None)
    #         st.session_state.pop(f"category_{i}", None)
    #         st.session_state.pop(f"notes_{i}", None)

    response = requests.get(f"{API_URL}/expenses/{selected_date}")

    if response.status_code == 200:
        existing_expenses = response.json()
        # st.write(existing_expenses)
    else:
        st.write("Failed to retrieve expenses")
        existing_expenses = []

    # for expense in existing_expenses:
    #     print(repr(expense["category"]))

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    with st.form(key="expense_form"):

        # Header row
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**Amount**")
        with col2:
            st.markdown("**Category**")
        with col3:
            st.markdown("**Notes**")

        expenses = []
        for i in range(5):

            if i < len(existing_expenses):
                amount = existing_expenses[i]["amount"]
                category = existing_expenses[i]["category"]
                notes = existing_expenses[i]["notes"]
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(label="Amount", min_value=0.0, step=1.0, value=float(amount), key=f"amount_{selected_date}_{i}", label_visibility="collapsed")
            with col2:
                category_input = st.selectbox(label="Category", options=categories, index=categories.index(category), key=f"category_{selected_date}_{i}", label_visibility="collapsed")
            with col3:
                notes_input = st.text_input(label="Notes", value=notes, key=f"notes_{selected_date}_{i}", label_visibility="collapsed")

            expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense['amount'] > 0.0]
            requests.post(f"{API_URL}/expenses/{selected_date}", json=filtered_expenses)
            if response.status_code == 200:
                st.success("Successfully updated expenses")
            else:
                st.error("Failed to update expenses")