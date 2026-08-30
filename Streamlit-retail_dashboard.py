import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import random

st.set_page_config(page_title="Retail Dashboard", layout="wide")

st.title("📊 Retail Analytics Dashboard")
st.write("✅ If you can see this, Streamlit is working!")

# Generate simple data
data = pd.DataFrame({
    'date': pd.date_range(start='2024-01-01', periods=100),
    'sales': [random.randint(100, 500) for _ in range(100)],
    'category': ['Electronics' if i % 3 == 0 else 'Clothing' if i % 3 == 1 else 'Home' for i in range(100)]
})

# Simple chart
fig = px.line(data, x='date', y='sales', title='Sales Trend')
st.plotly_chart(fig, use_container_width=True)

# Simple metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"{data['sales'].sum():,}")
col2.metric("Average", f"{data['sales'].mean():.0f}")
col3.metric("Max", f"{data['sales'].max():,}")

st.success("✅ Dashboard is working! Now we can add more features.")
