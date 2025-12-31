import streamlit as st
import pandas as pd
import os
from datetime import datetime

# --- CONFIGURATION ---
st.set_page_config(page_title="Expense Hero", page_icon="💰")
DATA_FILE = "my_expenses.csv"

# --- DATA STORAGE LOGIC ---
def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Date", "Item", "Cost"])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

# Load existing data at start
if 'df' not in st.session_state:
    st.session_state.df = load_data()

# --- UI HEADER ---
st.title("💰 My Daily Expense Hero")
st.markdown("### Never forget where your money goes again!")

# --- SECTION 1: ADD DATA ---
st.write("---")
t1, t2 = st.tabs(["✍️ Manual Entry", "📸 Scan List"])

with t1:
    col_a, col_b = st.columns(2)
    with col_a:
        item = st.text_input("Item Name", placeholder="Lunch, Petrol, etc.")
    with col_b:
        price = st.number_input("Cost ($)", min_value=0.0, step=0.1)
    
    if st.button("➕ Save to Diary", use_container_width=True):
        if item and price > 0:
            new_row = pd.DataFrame({
                "Date": [datetime.now().strftime("%Y-%m-%d")],
                "Item": [item],
                "Cost": [price]
            })
            # Combine new data with old data
            st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
            save_data(st.session_state.df)
            st.success(f"Successfully saved {item}!")
        else:
            st.error("Please enter both an item name and a cost.")

with t2:
    st.info("Point your camera at a receipt or a written list.")
    img = st.camera_input("Scanner")
    if img:
        st.image(img, caption="Image captured! Processing...")
        # Future: Add OCR logic here to auto-fill the form
        st.warning("Note: Automatic text reading is being prepared for the next update!")

# --- SECTION 2: DASHBOARD ---
st.write("---")
st.header("📊 Spending Reports")

if not st.session_state.df.empty:
    current_df = st.session_state.df
    
    # Math for Metrics
    today = datetime.now().strftime("%Y-%m-%d")
    daily_total = current_df[current_df['Date'] == today]['Cost'].sum()
    monthly_total = current_df['Cost'].sum()

    m1, m2 = st.columns(2)
    m1.metric("Spent Today", f"${daily_total:.2f}")
    m2.metric("Total This Month", f"${monthly_total:.2f}")

    # Visual Chart
    st.write("### Spending Over Time")
    chart_data = current_df.groupby('Date')['Cost'].sum()
    st.area_chart(chart_data)

    # History Table
    with st.expander("See All History"):
        st.dataframe(current_df.sort_values(by="Date", ascending=False), use_container_width=True)
        if st.button("🗑️ Clear All Data"):
            if os.path.exists(DATA_FILE):
                os.remove(DATA_FILE)
            st.session_state.df = pd.DataFrame(columns=["Date", "Item", "Cost"])
            st.rerun()
else:
    st.info("No expenses recorded yet. Use the tabs above to start!")

# --- FOOTER ---
st.write("---")
st.caption("📲 **Pro Tip:** Open this site on your phone and tap 'Add to Home Screen' to use it like a real app!")
