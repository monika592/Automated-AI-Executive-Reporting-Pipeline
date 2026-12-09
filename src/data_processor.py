import pandas as pd
from datetime import timedelta

def fetch_and_clean_data(file_path="data/sales_data.xlsx"):
    # 1. Read data from the Excel file
    df = pd.read_excel(file_path, engine="openpyxl")
    
    # 2. Standardize column names (lowercase, no extra spaces)
    df.columns = df.columns.str.strip().str.lower()
    
    # 3. Data Cleaning & Validation
    df.drop_duplicates(inplace=True)
    df.dropna(subset=['date', 'category', 'revenue', 'orders'], inplace=True)
    
    df['date'] = pd.to_datetime(df['date'])
    df['category'] = df['category'].astype(str).str.strip()
    df['revenue'] = pd.to_numeric(df['revenue'], errors='coerce').fillna(0)
    df['orders'] = pd.to_numeric(df['orders'], errors='coerce').fillna(0).astype(int)
    
    # 4. Split into Current Week (last 7 days in file) vs Previous Week (prior 7 days)
    latest_date = df['date'].max()
    curr_start = latest_date - timedelta(days=6)
    prev_start = latest_date - timedelta(days=13)
    
    curr_week = df[(df['date'] >= curr_start) & (df['date'] <= latest_date)]
    prev_week = df[(df['date'] >= prev_start) & (df['date'] < curr_start)]
    
    # 5. Calculate KPIs
    curr_rev = round(curr_week['revenue'].sum(), 2)
    prev_rev = round(prev_week['revenue'].sum(), 2)
    
    rev_change_pct = round(((curr_rev - prev_rev) / prev_rev) * 100, 1) if prev_rev > 0 else 0.0
    
    metrics = {
        'curr_revenue': curr_rev,
        'prev_revenue': prev_rev,
        'rev_change_pct': rev_change_pct,
        'curr_orders': int(curr_week['orders'].sum()),
        'category_breakdown': curr_week.groupby('category')['revenue'].sum().to_dict(),
        'prev_category_breakdown': prev_week.groupby('category')['revenue'].sum().to_dict()
    }
    
    return curr_week, metrics
