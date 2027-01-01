
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

#straemlit creates the interactive dashboard 
#plotyly.express creates interactive charts 
#pathlib locates files and folders 

# Load the dataset
folder = Path(__file__).resolve().parent.parent / "project datasets"
#path converst teh location into a path object and .resolve obtains its absoulte path 
df = pd.read_json(folder / "features_countries.json")

st.set_page_config(page_title="World Countries Dashboard", layout="wide")

st.title("World Countries Dashboard")

# Region filter
st.sidebar.header("Filters")

regions = ["All Regions"] + sorted(df["region"].unique().tolist())

region = st.sidebar.selectbox("Select a region", regions)

if region == "All Regions":
    filtered = df.copy()
else:
    filtered = df[df["region"] == region]


# Filterable country table
st.header("Country Explorer")

search = st.text_input("Search for a country")

table = filtered[filtered["names_common"].str.contains(
    search, case=False, regex=False)]

st.dataframe(table[[
    "names_common", "region", "population",
    "area_kilometers", "population_density",
    "language_count", "border_count"
]])


# Chart 1: Top 10 countries by population
st.header("Top 10 Countries by Population")

top_10 = filtered.nlargest(10, "population")

fig1 = px.bar(
    top_10,
    x="names_common",
    y="population",
    color="region"
)

st.plotly_chart(fig1)


# Chart 2: Relationship between area and population
st.header("Area vs Population")

positive = filtered[
    (filtered["population"] > 0) &
    (filtered["area_kilometers"] > 0)
]

fig2 = px.scatter(
    positive,
    x="area_kilometers",
    y="population",
    color="region",
    hover_name="names_common",
    log_x=True,
    log_y=True
)

st.plotly_chart(fig2)


# Chart 3: Average fertility rate by region
st.header("Average Fertility Rate by Region (2024)")

fertility = filtered[filtered["TFR_2024_missing"] == False]

average = fertility.groupby("region")["TFR_2024"].mean().reset_index()

fig3 = px.bar(
    average,
    x="region",
    y="TFR_2024",
    color="region"
)

st.plotly_chart(fig3)


# Model results
st.header("Model Results")

predictions = pd.read_csv(folder / "predictions.csv")
metrics = pd.read_csv(folder / "metrics.csv")

# Display model evaluation metrics
st.subheader("Model Evaluation")
st.dataframe(metrics.round(3))

# Compare actual and predicted fertility rates
st.subheader("Actual vs Predicted Fertility Rate")
st.caption("Results for all test countries, regardless of the region filter.")

fig4 = px.scatter(
    predictions,
    x="actual_TFR_2024",
    y=["Dummy (baseline)", "Linear Regression"],
    hover_name="names_common",
    labels={
        "actual_TFR_2024": "Actual Fertility Rate",
        "value": "Predicted Fertility Rate",
        "variable": "Model"
    }
)

# Add a line representing perfect predictions
low = predictions["actual_TFR_2024"].min()
high = predictions["actual_TFR_2024"].max()

fig4.add_scatter(
    x=[low, high],
    y=[low, high],
    mode="lines",
    name="Perfect Prediction",
    line=dict(dash="dash")
)

st.plotly_chart(fig4)

#the command to run it (py -3.13 -m streamlit run app.py)

