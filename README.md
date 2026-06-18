#  Retail Inventory Demand Forecasting System

A data-driven inventory management system built with Python and Pandas that merges multi-source retail data, analyzes department-level sales patterns, and generates automated reorder recommendations using statistical safety stock calculations.

---

##  Project Overview

This project simulates a real-world retail supply chain use case: given historical sales, store metadata, and external feature data (temperature, fuel price, markdowns, CPI, unemployment), it computes optimal safety stock levels and flags departments that need restocking — before they run out.

**Core problem solved:** Retail stores often overstock or understock due to lack of demand visibility. This system provides a quantitative, department-level reorder signal based on historical weekly sales and demand variability.

---

##  Dataset

The project uses a Walmart-style retail dataset comprising three CSV files:

| File | Description |
|---|---|
| `train.csv` | Weekly sales data per store and department |
| `features.csv` | External features: temperature, fuel price, markdowns (1–5), CPI, unemployment, IsHoliday |
| `stores.csv` | Store metadata: type (A/B/C) and store size |

**Final merged DataFrame columns include:** Store, Dept, Date, Weekly_Sales, IsHoliday, Temperature, Fuel_Price, MarkDown1–5, CPI, Unemployment, Type, Size

---

##  Tech Stack

- **Python 3.x**
- **Pandas** — data loading, merging, aggregation
- **NumPy** — statistical calculations (z-scores, standard deviation)
- **Jupyter Notebook / VS Code** — development environment

---

##  Data Pipeline

```
train.csv ──┐
             ├──► pd.merge (on Store, Date) ──► pd.merge (on Store) ──► Final_df
features.csv─┘                                      ▲
stores.csv ─────────────────────────────────────────┘
```

Key steps:
- Left join `train` + `features` on `['Store', 'Date']`
- Left join result + `stores` on `['Store']`
- Drop nulls, validate shape, inspect dtypes
- Filter `Type` column to retain only valid store types (`['A', 'B', 'C']`)

---

##  Analysis Performed

### 1. Department-Level Sales Ranking
Aggregates total `Weekly_Sales` per department, sorts descending to identify top-performing departments.

```python
salesByCity = Final_df.groupby('Dept')['Weekly_Sales'].sum().sort_values(ascending=False)
```

### 2. Safety Stock Calculation
Uses statistical demand variability to compute a safety buffer per department:

```
Safety Stock = Z × σ(demand)
```

Where:
- **Z** = 1.65 (default 95% service level confidence)
- **σ** = standard deviation of weekly sales for that department
- User-configurable Z values: `[1.28, 1.65, 1.96, 2.33]` for 90/95/97.5/99% confidence

### 3. Reorder Point Logic
For each store-department pair, the system computes:

```
Reorder Point = avg_demand + safety_stock
```

An alert is triggered when `current_stock ≤ reorder_point`.

---

##  Core Function: `inventory_logic`

```python
def inventory_logic(store_id, dept_id):
    dept_data = Final_df[(Final_df['Store'] == store_id) & (Final_df['Dept'] == dept_id)]

    avg_demand    = dept_data['Weekly_Sales'].mean()
    std_demand    = dept_data['Weekly_Sales'].std()
    old_demand    = dept_data['Weekly_Sales'].iloc[-1]
    safety_stock  = 2 * std_demand          # ~2σ buffer
    reorder_point = avg_demand + safety_stock

    return {
        'avg_demand':    round(avg_demand, 2),
        'Safety_Stock':  round(safety_stock, 2),
        'Reorder_Point': round(reorder_point, 2)
    }
```

**Sample Output:**
```
Testing Logic for Store 5, Dept 30:
{'AvgWeeklySales': 470.17, 'Safety_Stock': 903.98, 'Reorder_Point': 1374.15}
```

---

##  How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/retail-inventory-forecasting.git
cd retail-inventory-forecasting
```

### 2. Install Dependencies
```bash
pip install pandas numpy jupyter
```

### 3. Add the Dataset
Place the following files in the project root (or a `data/` folder):
- `train.csv`
- `features.csv`
- `stores.csv`

> Dataset available on [Kaggle – Walmart Store Sales Forecasting](https://www.kaggle.com/competitions/walmart-recruiting-store-sales-forecasting)

### 4. Run the Notebook
```bash
jupyter notebook inventory_analysis.ipynb
```

---

##  Project Structure

```
retail-inventory-forecasting/
│
├── data/
│   ├── train.csv
│   ├── features.csv
│   └── stores.csv
│
├── Untitles1.ipynb   # Main analysis notebook
├── README.md
└── app.py
```

---

##  Key Results

- Identified top revenue-generating departments across all stores
- Computed safety stock and reorder points for every store-department pair
- Demonstrated alert logic: flags departments where stock likely needs replenishment
- Configurable confidence levels (90% to 99%) to tune stock conservatism

---

##  Future Improvements

- Integrate time-series forecasting (ARIMA, Prophet, or LSTM) for forward-looking demand prediction
- Add holiday-adjusted demand spikes using the `IsHoliday` flag
- Build a Streamlit dashboard for real-time reorder monitoring
- Export reorder alerts to a CSV report or email notification system

---

##  Author

**Aman**  
[LinkedIn](#) · [GitHub](#)
