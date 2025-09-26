import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("📊 CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# --- Load Data Function ---
@st.cache_data
def load_data(nrows=None):
    # Limit rows for performance
    return pd.read_csv("metadata.csv", nrows=nrows)

# --- Load a sample (change nrows if needed) ---
df = load_data(nrows=10000)

# --- Clean publish_time column ---
if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
else:
    df["year"] = None

# --- Show Sample ---
st.subheader("📂 Sample of the Dataset")
st.dataframe(df[["cord_uid", "source_x", "title", "publish_time"]].head(10))

# --- Publications by Year ---
st.subheader("📅 Publications by Year")
pubs_by_year = df["year"].value_counts().sort_index()
pubs_by_year = pubs_by_year[pubs_by_year.index >= 1900]  # filter bad years

fig, ax = plt.subplots(figsize=(10, 5))
sns.barplot(x=pubs_by_year.index, y=pubs_by_year.values, ax=ax, color="skyblue")
ax.set_title("Publications Over Time")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
plt.xticks(rotation=90)
st.pyplot(fig)

# --- Top Journals ---
st.subheader("🏛️ Top Journals")
if "journal" in df.columns:
    top_journals = df["journal"].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax, palette="viridis")
    ax.set_title("Top 10 Journals")
    ax.set_xlabel("Number of Papers")
    ax.set_ylabel("Journal")
    st.pyplot(fig)
else:
    st.write("⚠️ No 'journal' column found in dataset.")

# --- Word Cloud ---
st.subheader("☁️ Word Cloud of Paper Titles")
if "title" in df.columns:
    titles = df["title"].dropna().astype(str).sample(min(5000, len(df)), random_state=42)
    text = " ".join(titles)

    if text.strip():
        wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.imshow(wordcloud, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.write("⚠️ No titles available for word cloud.")
else:
    st.write("⚠️ Column 'title' not found in dataset.")
