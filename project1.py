import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Video Game Data Analysis", layout="wide")

# 1. THE QUESTION
st.markdown(
    "<h1 style='color:#87CEEB;'>What is the relationship between video game prices and their commercial success?</h1>",
    unsafe_allow_html=True
)
st.caption("By Lilyan · Dataset: Video Game Sales")

image_col1, image_col2, image_col3 = st.columns(3)

with image_col2:
    st.image("cat.webp", width=380)

st.divider()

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

st.header("What Got Fixed")
st.write("I cleaned missing sales and critic scores, negative sales, and inconsistent capitalization and extra spaces in platform names.")
st.write("To clean the messy data, I used dropna() to remove missing values, filtered out negative sales, and str.strip() and str.upper() to standardize platform names.")

st.divider()

st.header("🎮 Gaming Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Games Analyzed", len(clean))
st.divider()
with col2:
    st.metric("Average Price", f"${clean['price_usd'].mean():.2f}")

with col3:
    st.metric(
        "Highest Sales",
        f"{clean['units_sold_thousands'].max():,.1f}K"
    )

with col4:
    st.metric("Genres", clean["genre"].nunique())


# 4. CHARTS 
st.markdown( "<h2 style='color:#87CEEB;'>What Does the Data Show</h2>",
    unsafe_allow_html=True
)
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
  
st.divider()
st.header("🎮 Video games spotlight")
st.write("Choose a game to explore its details.")

selected_game = st.selectbox(
    "Select a video game:",
    clean["title"].unique()
)

game = clean[clean["title"] == selected_game].iloc[0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Genre", game["genre"])
    st.metric("Platform", game["platform"])

with col2:
    st.metric("Price", f"${game['price_usd']:.2f}")
    st.metric("Units Sold", f"{game['units_sold_thousands']:,.1f}K")

with col3:
    st.metric("Critic Score", game["critic_score"])
    st.metric("Release Year", int(game["release_year"]))  
    
st.divider()

# 5. THE ANSWER
st.header("The Answer")

st.write(
    "Video game prices do not appear to have a consistent relationship "
    "with commercial success. More expensive games are not necessarily "
    "more successful than cheaper ones, as success may depend on other factors."
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Games priced at $59.99", "244K", "Highest average sales")

with col2:
    st.metric("Games priced at $69.99", "158K", "Lower average sales")

st.caption(
    "This shows why game developers and publishers should consider "
    "other factors when setting prices."
)

st.divider()

st.header("💬 Your Opinion")

opinion = st.radio(
    "Do you agree with this analysis? or you have a different perspective?",
    ["I agree", "I disagree", "I'm not sure"],
    horizontal=True
)

feedback = st.text_area(
    "Share your thoughts:",
    placeholder="What do you think affects video game sales?"
)

if st.button("Submit Feedback"):
    st.success("Thank you for sharing your opinion!")