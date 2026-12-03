import streamlit as st
import pandas as pd
import altair as alt

df = pd.read_csv('foods_protein_fat.csv')
df.columns = ['Food', 'Food group', 'Protein (g)', 'Fat (g)']

st.title("Not All Protein Is the Same")
st.write("By Aanya Krishnan, Mahitha Pamulapati, and Maya Murthy")

st.write("Protein is everywhere right now. It's printed in big letters on snack bars, cereal boxes, and yogurt cups, and lots of people try to eat more of it. But a food's protein number doesn't tell the whole story. Foods with the same amount of protein can come with very different amounts of fat. To see how much this varies, we used lab measurements from the U.S. Department of Agriculture (USDA) for 411 common foods, from chicken and beans to nuts and cheese. Every number in this article is in grams per 100 grams of food, so you can compare foods fairly, no matter the serving size.")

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

st.write("In the chart above, each dot is one food. The farther right a dot is, the more protein the food has, and the higher up it is, the more fat it has. Hover over any dot to see the food's name, or use the menu to look at one food group at a time. Try picking Nut and Seed Products, then Beef Products. Nuts and seeds rise to the top of the chart: 15 of the 19 have at least 40 grams of fat. Beef has similar or even more protein, but most of it stays low, with a typical beef, pork, or poultry food having about 22 grams of protein and only about 6 grams of fat. Then try Legumes and Legume Products (beans, lentils, and peas): almost 9 out of 10 have less than 5 grams of fat. The exceptions are peanuts and peanut butter, which are actually legumes but behave more like nuts.")

st.header("Which Food Groups Have the Most Protein?")

avg = df.groupby('Food group')['Protein (g)'].mean().reset_index()

chart2 = alt.Chart(avg).mark_bar().encode(
    x=alt.X('Protein (g):Q', title='Average protein (grams per 100 g)'),
    y=alt.Y('Food group:N', sort='-x', title='Food group'),
    tooltip=['Food group', 'Protein (g)']
).properties(height=500)

st.altair_chart(chart2, width='stretch')

st.write("This chart shows the average amount of protein in each food group. Pork, beef, and poultry are at the top with about 22 grams, but legumes are not far behind at about 21 grams. That means beans and lentils can give you almost as much protein as meat, usually with much less fat. Nuts and seeds come in at about 17 grams, but as the first chart showed, that protein comes with a lot of fat. At the bottom, fruits, vegetables, and drinks have very little protein. One thing to keep in mind: some groups only include a few foods in this dataset (for example, there is only one food in Fats and Oils), so their averages are less reliable than groups with many foods, like vegetables, which has 90.")

st.header("The 10 Highest-Protein Foods")

top10 = df.sort_values('Protein (g)', ascending=False).head(10)

chart3 = alt.Chart(top10).mark_bar().encode(
    x=alt.X('Protein (g):Q', title='Protein (grams per 100 g)'),
    y=alt.Y('Food:N', sort='-x', title='Food'),
    color=alt.Color('Fat (g):Q', scale=alt.Scale(scheme='oranges')),
    tooltip=['Food', 'Protein (g)', 'Fat (g)']
)

st.altair_chart(chart3, width='stretch')

st.write("Finally, here are the 10 foods with the most protein. The length of each bar shows protein, and the color shows fat: the darker the bar, the more fat. Dried egg white is the clear winner, at almost 80 grams of protein with less than 1 gram of fat. Dried egg yolk comes from the same egg but tells the opposite story, with 34 grams of protein and over 55 grams of fat. Cooked chicken breast is the only fresh meat in the top 10, with 32 grams of protein and only about 3 grams of fat. The big lesson from all three charts is simple: when you check a food label for protein, check the fat too. The healthiest choice depends on what comes along with the protein.")

st.header("Data Sources")
st.write("U.S. Department of Agriculture, Agricultural Research Service. FoodData Central: Foundation Foods (April 2026 release). https://fdc.nal.usda.gov/download-datasets")
st.write("FoodData Central data are in the public domain (CC0 1.0). You can download the same data yourself at the link above.")
