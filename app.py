
import streamlit as st

st.set_page_config(
    page_title="Finance Calculator",
    page_icon="💰",
    layout="centered"
)

# Initialize session state
defaults = {
    "income": 0.0,
    "purchase_items": [],
    "calculated": False,
    "total_expenses": 0.0,
    "remaining": 0.0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

st.title("💰 Simple Finance Calculator")
st.divider()

# Income
st.subheader("Income")

income = st.number_input(
    "Enter your income",
    min_value=0.0,
    step=100.0,
    format="%.2f",
    value=st.session_state.income
)

st.session_state.income = income

st.divider()

# Purchase configuration
st.subheader("Planned Purchases")

count = st.number_input(
    "How many items are you planning to buy?",
    min_value=0,
    max_value=50,
    step=1,
    value=len(st.session_state.purchase_items)
)

if st.button("Create Fields", use_container_width=True):
    current_items = st.session_state.purchase_items

    if count > len(current_items):
        for i in range(len(current_items), int(count)):
            current_items.append({
                "name": f"Item {i + 1}",
                "amount": 0.0
            })

    else:
        current_items = current_items[:int(count)]

    st.session_state.purchase_items = current_items
    st.session_state.calculated = False
    st.rerun()

# Dynamic purchase fields
if st.session_state.purchase_items:

    st.divider()
    st.subheader("Purchase Details")

    with st.form("purchase_form"):

        updated_items = []

        for i, item in enumerate(st.session_state.purchase_items):

            st.markdown(f"**Purchase {i + 1}**")

            col1, col2 = st.columns(2)

            with col1:
                name = st.text_input(
                    "Item name",
                    value=item["name"],
                    key=f"item_name_{i}"
                )

            with col2:
                amount = st.number_input(
                    "Amount",
                    min_value=0.0,
                    value=float(item["amount"]),
                    step=100.0,
                    format="%.2f",
                    key=f"item_amount_{i}"
                )

            updated_items.append({
                "name": name,
                "amount": amount
            })

        submitted = st.form_submit_button(
            "Calculate Financials",
            use_container_width=True
        )

        if submitted:
            st.session_state.purchase_items = updated_items

            total = sum(
                item["amount"]
                for item in updated_items
            )

            st.session_state.total_expenses = total

            st.session_state.remaining = (
                st.session_state.income - total
            )

            st.session_state.calculated = True

            st.rerun()

# Financial results
if st.session_state.calculated:

    income = st.session_state.income
    expenses = st.session_state.total_expenses
    remaining = st.session_state.remaining

    st.divider()
    st.subheader("Financial Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Income",
        f"{income:,.2f}"
    )

    col2.metric(
        "Expenses",
        f"{expenses:,.2f}"
    )

    col3.metric(
        "Balance",
        f"{remaining:,.2f}",
        delta=f"{remaining:,.2f}"
    )

    st.divider()
    st.subheader("Purchase Breakdown")

    for item in st.session_state.purchase_items:

        col1, col2 = st.columns(2)

        col1.write(item["name"])
        col2.write(f"{item['amount']:,.2f}")

    st.divider()
    st.subheader("Budget Analysis")

    if income > 0:

        percentage = (expenses / income) * 100

        st.progress(
            min(percentage / 100, 1.0)
        )

        st.write(
            f"**{percentage:.1f}%** of your income allocated."
        )

    else:
        percentage = 0
        st.info("Enter an income greater than zero to calculate your budget percentage.")

    if remaining > 0:
        st.success(
            f"You have {remaining:,.2f} remaining."
        )

    elif remaining == 0:
        st.warning(
            "Your income is fully allocated."
        )

    else:
        st.error(
            f"You are over budget by {abs(remaining):,.2f}."
        )

# Reset
st.divider()

if st.button("Reset Calculator", use_container_width=True):

    for key in defaults:
        st.session_state[key] = defaults[key]

    st.rerun()
