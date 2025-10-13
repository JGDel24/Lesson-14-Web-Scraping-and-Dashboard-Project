import streamlit as st
import pandas as pd
import os

CSV_FILE = "data/mlb_world_series.csv"

# --- Load CSV ---
if not os.path.exists(CSV_FILE):
    st.error(f"CSV file not found: {CSV_FILE}")
    st.stop()

df = pd.read_csv(CSV_FILE)

# Convert Year and Wins to numeric (handle "x" in 2025 row)
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["NL_Wins"] = pd.to_numeric(df["NL_Wins"], errors="coerce")
df["AL_Wins"] = pd.to_numeric(df["AL_Wins"], errors="coerce")

# Sidebar filters
st.sidebar.header("Filter Options")
years = df["Year"].dropna().astype(int).unique()
selected_years = st.sidebar.multiselect("Select Year(s):", options=years, default=years)

df_filtered = df[df["Year"].isin(selected_years)]

st.title("MLB World Series Dashboard")
st.markdown("Explore MLB World Series results over the years.")

# --- Display Table ---
st.subheader("Raw Data")
st.dataframe(df_filtered)

# --- Bar Chart: Average Wins by League ---
st.subheader("Average Wins by League")
y_axis = st.selectbox("Y-axis:", ["NL_Wins", "AL_Wins"])

if y_axis in df_filtered.columns:
    plot_df = df_filtered.dropna(subset=[y_axis])
    if not plot_df.empty:
        plot_df = plot_df.groupby("Year", as_index=False)[y_axis].mean()
        st.bar_chart(data=plot_df, x="Year", y=y_axis)
    else:
        st.warning("No numeric data available for the selected filter")
else:
    st.warning("Selected column not found")

# --- Line Chart: Wins Over Time ---
st.subheader("Wins Over Time")
league_col = st.selectbox("League to Plot:", ["NL_Wins", "AL_Wins"])
if league_col in df_filtered.columns:
    line_df = df_filtered.dropna(subset=[league_col])
    st.line_chart(data=line_df.set_index("Year")[league_col])
else:
    st.warning("Selected league column not found")
