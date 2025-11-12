import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from urllib.request import urlopen
import json
from copy import deepcopy



df = pd.read_csv(r"C:\Users\User\Downloads\share-of-individuals-using-the-internet.csv")

#'Year' numeric
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

# Sort dataset
df_sorted = df.sort_values(by=['Year', 'Entity'])

# Streamlit page layout
st.title("Global Internet Usage Dashboard")
st.write("Explore Internet usage across countries over the years.")

# Checkbox to show/hide raw data
if st.checkbox("Show raw data"):
    st.dataframe(df_sorted)

# Year slider

years = sorted(df_sorted['Year'].dropna().unique())
selected_year = st.slider("Select Year", int(years[0]), int(years[-1]), 2020)
df_year = df_sorted[df_sorted['Year'] == selected_year]

#Choropleth map for selected year
st.subheader(f"Internet Usage Around the Globe in {selected_year}")
fig_year = px.choropleth(
    df_year,
    locations="Code",
    color="Individuals using the Internet (% of population)",
    hover_name="Entity",
    color_continuous_scale=px.colors.sequential.Plasma,
)
fig_year.update_layout(
    title_font_size=20,
    geo=dict(showframe=False, showcoastlines=True)
)
st.plotly_chart(fig_year)

# Animated choropleth for all years
st.subheader("Animated Internet Usage Over Time")
fig_anim = px.choropleth(
    df_sorted,
    locations="Code",
    color="Individuals using the Internet (% of population)",
    hover_name="Entity",
    animation_frame="Year",
    color_continuous_scale=px.colors.sequential.Plasma,
)
fig_anim.update_layout(
    title_font_size=20,
    geo=dict(showframe=False, showcoastlines=True),
)
st.plotly_chart(fig_anim)
