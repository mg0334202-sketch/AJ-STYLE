import streamlit as st
import pandas as pd
from datetime import datetime

# --- CONFIGURATION ---
st.set_page_config(page_title="Private Expense Tracker", page_icon="🔒")

# --- PRIVATE STORAGE ---
# This stays separate for every person who visits the link
if 'my_private_list' not in st.session_state:
    st.session_state.my_private_list = []

# --- UI HEADER ---
st.title("💰 Personal Expense Diary")
st.info("Your data is private to this session. No other users can see what you type.")

# --- SECTION 1: ADD DATA ---
st.write("---")
with st.container():
    item = st.text_input("What did you buy?", placeholder="e.g. Lunch")
    price = st.number_input("Cost ($)", min_value=0.0, step=0.01)
    
    if st.button("➕ Add to My List", use_container_width=True):
        if item and price > 0:
            new_entry = {
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Item": item,
                "Cost": price
            }
            st.session_state.my_private_list.append(new_entry)
            st.success(f"Added {item}")
        else:
            st.error("Please enter a name and price.")

# --- SECTION 2: YOUR PRIVATE DASHBOARD ---
st.write("---")
st.header("📊 Your Daily Summary")

if st.session_state.my_private_list:
    df = pd.DataFrame(st.session_state.my_private_list)
    
    # Show Totals
    total_spent = df['Cost'].sum()
    st.metric("Total Spent So Far", f"${total_spent:.2f}")

    # Show Table
    st.write("### Your Items")
    st.dataframe(df, use_container_width=True)

    # Simple Chart
    st.bar_chart(df, x="Item", y="Cost")

    # --- SECTION 3: SAVE DATA ---
    st.write("---")
    st.write("⚠️ **Note:** To keep this data forever, download it below before closing the browser.")
    
    # Convert to CSV for download
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download My Expense Report (CSV)",
        data=csv,
        file_name='my_expenses.csv',
        mime='text/csv',
    )
    
    if st.button("🗑️ Clear My List"):
        st.session_state.my_private_list = []
        st.rerun()
else:
    st.write("Your list is empty. Add your first item above!")

# --- FOOTER ---
st.write("---")
st.caption("Privacy Mode: Active. Data is not shared with other users.")
