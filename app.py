import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# =====================
# Load Data
# =====================
@st.cache_data
def load_data(nrows=5000):
    df = pd.read_csv("data/metadata.csv", nrows=nrows)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

# =====================
# Layout
# =====================
st.title("COVID-19 Research Metadata Explorer")
st.markdown("""
This app lets you explore the **CORD-19 metadata dataset**.  
Use the controls in the sidebar to filter and visualize the data.
""")

# =====================
# Sidebar Widgets
# =====================
st.sidebar.header("Filters")

# Year filter
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.sidebar.slider("Select Year Range:", min_year, max_year, (min_year, max_year))

# Journal filter
journal_options = df['journal'].dropna().unique().tolist()
journal_choice = st.sidebar.selectbox("Filter by Journal:", ["All"] + journal_options)

# Filter data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
if journal_choice != "All":
    filtered_df = filtered_df[filtered_df['journal'] == journal_choice]

# =====================
# Show Data Sample
# =====================
st.subheader("📊 Data Sample")
st.dataframe(filtered_df.head(10))

# =====================
# Visualization 1: Publications Over Time
# =====================
st.subheader("📈 Publications Over Time")
papers_over_time = filtered_df.groupby('publish_time').size()

fig1, ax1 = plt.subplots(figsize=(12, 5))
papers_over_time.plot(kind='line', lw=2, color='teal', ax=ax1)
ax1.set_xlabel("Date")
ax1.set_ylabel("Number of Papers")
ax1.set_title("Publications Over Time")
st.pyplot(fig1)

# =====================
# Visualization 2: Top Journals
# =====================
st.subheader("🏛 Top Publishing Journals")
top_journals = filtered_df['journal'].value_counts().head(10)

fig2, ax2 = plt.subplots(figsize=(10, 6))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis", ax=ax2)
ax2.set_xlabel("Number of Papers")
ax2.set_ylabel("Journal")
ax2.set_title("Top 10 Journals")
st.pyplot(fig2)

# =====================
# Visualization 3: Word Cloud
# =====================
st.subheader("☁️ Word Cloud of Paper Titles")
titles = " ".join(filtered_df['title'].dropna().astype(str))
if titles.strip():
    wordcloud = WordCloud(width=1200, height=600, background_color="white", colormap="plasma").generate(titles)
    fig3, ax3 = plt.subplots(figsize=(12, 6))
    ax3.imshow(wordcloud, interpolation="bilinear")
    ax3.axis("off")
    st.pyplot(fig3)
else:
    st.warning("No titles available for the selected filters.")
