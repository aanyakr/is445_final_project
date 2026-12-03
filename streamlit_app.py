import streamlit as st
import pandas as pd
import altair as alt

df = pd.read_csv('foods_protein_fat.csv')
df.columns = ['Food', 'Food group', 'Protein (g)', 'Fat (g)']

st.title("Not All Protein Is the Same")
st.write("By Aanya Krishnan")

st.write("Paragraph 1 goes here.")

st.header("Protein vs. Fat in 411 Foods")

groups = ['All'] + sorted(df['Food group'].unique())
choice = st.selectbox("Pick a food group:", groups)

if choice == 'All':
    data = df
else:
    data = df[df['Food group'] == choice]

chart1 = alt.Chart(data).mark_circle(size=80).encode(
    x=alt.X('Protein (g):Q', title='Protein (grams per 100 g of food)'),
    y=alt.Y('Fat (g):Q', title='Fat (grams per 100 g of food)'),
    color=alt.Color('Food group:N', scale=alt.Scale(scheme='tableau20')),
    tooltip=['Food', 'Food group', 'Protein (g)', 'Fat (g)']
).properties(height=500)

st.altair_chart(chart1, width='stretch')

st.write("Paragraph 2 goes here.")

st.header("Which Food Groups Have the Most Protein?")

avg = df.groupby('Food group')['Protein (g)'].mean().reset_index()

chart2 = alt.Chart(avg).mark_bar().encode(
    x=alt.X('Protein (g):Q', title='Average protein (grams per 100 g)'),
    y=alt.Y('Food group:N', sort='-x', title='Food group'),
    tooltip=['Food group', 'Protein (g)']
).properties(height=500)

st.altair_chart(chart2, width='stretch')

st.write("Paragraph 3 goes here.")

st.header("The 10 Highest-Protein Foods")

top10 = df.sort_values('Protein (g)', ascending=False).head(10)

chart3 = alt.Chart(top10).mark_bar().encode(
    x=alt.X('Protein (g):Q', title='Protein (grams per 100 g)'),
    y=alt.Y('Food:N', sort='-x', title='Food'),
    color=alt.Color('Fat (g):Q', scale=alt.Scale(scheme='oranges')),
    tooltip=['Food', 'Protein (g)', 'Fat (g)']
)

st.altair_chart(chart3, width='stretch')

st.write("Paragraph 4 goes here.")

st.header("Data Sources")
st.write("U.S. Department of Agriculture, Agricultural Research Service. FoodData Central: Foundation Foods (April 2026 release). https://fdc.nal.usda.gov/download-datasets")
