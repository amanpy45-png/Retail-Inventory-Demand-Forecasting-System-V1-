import streamlit as st
import pandas as pd

# Load data with cache
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_walmart_data.csv")

final_df = load_data()

st.title("📦 Walmart Inventory Optimizer")

# Input fields
store = st.number_input("Store ID", min_value=1, max_value=45)
dept = st.number_input("Dept ID", min_value=1, max_value=99)

# Logic Function
def test_inventory_logic(store_id, dept_id):
    dept_data = final_df[(final_df['Store'] == store_id) & (final_df['Dept'] == dept_id)]
    
    if dept_data.empty:
        return None # Return None agar data nahi mila
    
    avg_demand = dept_data['Weekly_Sales'].mean()
    std_demand = dept_data['Weekly_Sales'].std()
    safety_stock = int(1.65 * std_demand * (1**0.5))
    reorder_point = (avg_demand * 1) + safety_stock
    
    return {
        "Avg_Demand": round(avg_demand, 2),
        "Volatility": round(std_demand, 2),
        "Safety_Stock": round(safety_stock, 2),
        "Reorder_Point": round(reorder_point, 2)
    }

# Button and Output
if st.button("Check Reorder Status"):
    result = test_inventory_logic(store, dept)
    
    if result:
        st.success(f"### Results for Store {store}, Dept {dept}")
        col1, col2 = st.columns(2)
        col1.metric("Avg Demand", result['Avg_Demand'])
        col2.metric("Reorder Point", result['Reorder_Point'])
        st.write(f"**Safety Stock:** {result['Safety_Stock']} units")
    else:
        st.error("No data found for this Store/Dept combination!")