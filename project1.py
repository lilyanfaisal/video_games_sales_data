import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Video Game Data Analysis", layout="wide")

# 1. THE QUESTION
st.title("What is the relationship between video game prices and their commercial success?")
st.caption("By Lilyan · Dataset: Video Game Sales")


# 2. LOAD THE DATA
@st.cache_data
def load_data():
    return pd.read_csv("video_game_sales.csv")
df = load_data()
with st.expander("Peek at the raw data"):
    st.dataframe(df.head(20))
    st.write("Missing values:", df.isna().sum())
    

# 3. CLEAN IT
# TODO: dropna (missing values) / fillna (replacing missing values with another one) / str.strip (extra spaces)/ to_datetime (converting full date)/ drop_duplicates (repeated stuff)
clean = df.copy()
clean = clean.dropna(subset=["units_sold_thousands", "critic_score"])
clean = clean[clean["units_sold_thousands"] >= 0]
clean["platform"] = clean["platform"].str.strip().str.upper()
st.header("What I cleaned")
st.write("I cleaned missing sales and critic scores, negative sales, and inconsistent capitalization and extra spaces in platform names.")
st.write("To clean the messy data, I used dropna() to remove missing values, filtered out negative sales, and str.strip() and str.upper() to standardize platform names.")


# 4. CHARTS 
st.header("What the data shows")
col1, col2 = st.columns(2)
with col1:
    st.subheader("Chart 1: Video Game Prices vs. Sales")
    st.scatter_chart(clean, x="price_usd", y="units_sold_thousands")
with col2:
    st.subheader("Chart 2: Average Sales by Game Price")
    st.bar_chart(clean.groupby("price_usd")["units_sold_thousands"].mean())

# Chart 3 and Chart 4
col3, col4 = st.columns(2)
with col3:
    st.subheader("Chart 3: Average Sales by Platform")
    st.bar_chart(clean.groupby("platform")["units_sold_thousands"].mean())
with col4:
    st.subheader("Chart 4: Critic Scores vs. Sales")
    st.scatter_chart(clean, x="critic_score", y="units_sold_thousands")

# Chart 5 and Chart 6
col5, col6 = st.columns(2)
with col5:
    st.subheader("Chart 5: Average Sales Over the Years")
    st.line_chart(clean.groupby("release_year")["units_sold_thousands"].mean())
with col6:
    st.subheader("Chart 6: Distribution of Games by Genre")

    genre_counts = clean["genre"].value_counts()

    st.plotly_chart(
        px.pie(
            names=genre_counts.index,
            values=genre_counts.values
        ),
        use_container_width=True
    )
    
    







