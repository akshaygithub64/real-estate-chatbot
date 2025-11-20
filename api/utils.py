import pandas as pd
import re
from openai import OpenAI
import os

df = pd.read_excel('data/real_estate_data.xlsx')
df = pd.read_excel('data/real_estate_data.xlsx')
# print("DataFrame loaded. Shape:", df.shape)  # Check if data loads
# print("Columns:", df.columns.tolist())  # Check column names
# print("Unique locations:", df['final location'].unique()[:10])  # Check first 10 unique values in 'final location'

def parse_query(query):
    areas = re.findall(r'\b[A-Z][a-zA-Z\s]+\b', query)
    # print("Query:", query, "Extracted areas:", areas)  # Check what areas are extracted

    areas = extract_areas(query)
    print("Extracted areas:", areas)

    return areas if areas else ['All']

def filter_data(areas):
    # Case 1: User wants all data
    if 'All' in areas:
        filtered_df = df.copy()   # filtered_df defined

    # Case 2: Filter by specific locations
    else:
        filtered_df = df[df["final location"].isin(areas)].copy()   # filtered_df defined

    print("Filtered shape:", filtered_df.shape)

    # Clean data (fix NaN and inf)
    filtered_df = filtered_df.replace([float('inf'), float('-inf')], 0)
    filtered_df = filtered_df.fillna(0)

    return filtered_df

def generate_summary(filtered_df, use_llm=False):
    # Clean unwanted values
    filtered_df = filtered_df.replace([float('inf'), float('-inf')], 0)
    filtered_df = filtered_df.fillna(0)

    # Select only valid (positive) rows
    valid_df = filtered_df[
        (filtered_df['flat - weighted average rate'] > 0) &
        (filtered_df['total sold - igr'] >= 0)
    ]

    # If still empty, fallback
    if valid_df.empty:
        return "No valid data available for this location."

    avg_price = valid_df['flat - weighted average rate'].mean()
    avg_demand = valid_df['total sold - igr'].mean()

    return (
        f"Average price: ₹{avg_price:,.0f} per sq.ft. "
        f"Average demand: {avg_demand:,.0f} units."
    )

def get_chart_data(filtered_df, metric='flat - weighted average rate'):  # Changed 'Price' to 'flat - weighted average rate'
    chart_data = filtered_df.groupby(['year', 'final location'])[metric].mean().reset_index()  # Changed 'Year'/'Area' to 'year'/'final location'
    return chart_data.to_dict('records')

def get_table_data(filtered_df):
    return filtered_df.to_dict('records')

def extract_areas(query):
    # Load unique locations from df
    possible_locations = df['final location'].unique()

    words = query.lower().split()

    # Match any location present inside query
    extracted = []
    for loc in possible_locations:
        if loc.lower() in query.lower():
            extracted.append(loc)

    return extracted
