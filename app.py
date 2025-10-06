import streamlit as st
import pandas as pd
import pickle

# Load pickle file
with open("tips.pkl", "rb") as f:
    tips = pickle.load(f)

# App title
st.title("Tips Dataset Explorer")

# Show raw data
if st.checkbox("Show Raw Data"):
    st.write(tips)

# Select day to view average bill and tip
st.subheader("Average Total Bill and Tip by Day")
selected_day = st.selectbox("Choose a day", tips["day"].unique())
day_data = tips[tips["day"] == selected_day]
st.write(day_data[["total_bill", "tip"]].mean())

# Tip percentage by smoker status
st.subheader("Average Tip Percentage by Smoker Status")
tips["tip_pct"] = tips["tip"] / tips["total_bill"] * 100
avg_tip_pct = tips.groupby("smoker")["tip_pct"].mean()
st.bar_chart(avg_tip_pct)

# Correlation matrix
st.subheader("Correlation Matrix")
st.write(tips[["total_bill", "tip", "size"]].corr())

# Plot total bill distribution by time
st.subheader("Total Bill Distribution by Time")
import seaborn as sns
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
sns.boxplot(x="time", y="total_bill", data=tips, ax=ax)
st.pyplot(fig)