
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Your step3 code, plus one bar chart that uses the chosen year
import streamlit as st
import pandas as pd
st.title("Gapminder Data")
st.write("Gapminder data is a dataset that contains information about countries, including life expectancy, GDP per capita, and population over time.")

df = pd.read_csv("gapminder.csv")
# Your step1 code, plus:
continents = sorted(df["continent"].unique())
choice= st.sidebar.selectbox("Continent",continents)
st.dataframe(df[df["continent"]==choice])
year = sorted(df["year"].unique())
year_chosen = st.sidebar.slider("Choose Year:", min_value=int(min(year)),max_value=int(max(year)), step=5, value=1952)
st.dataframe(df[(df["continent"]==choice) & (df["year"]==year_chosen)])
fig, ax = plt.subplots(figsize = (8, 4))
sns.barplot(data = df[df["year"] == year_chosen], x = "continent", y = "lifeExp", ax = ax)
ax.set_title(f"Average Life Expectancy by Continent in {year_chosen}");ax.set_ylabel("Average Life Expectancy");ax.set_xlabel("Continent")
st.pyplot(fig)
st.subheader("Gdppercapita vs Life Expectancy")
fig3, ax3 = plt.subplots(figsize=(8, 5))
sns.scatterplot(data=df[df["year"] == year_chosen], x="gdpPercap", y="lifeExp",
                hue="continent", alpha=0.7, ax=ax3)
ax3.set_title(f"Gdppercapita vs Life expectancy ({year_chosen})")
ax3.set_xlabel("GDP per person")
ax3.set_ylabel("Life Expectancy (years)")
st.pyplot(fig3)
