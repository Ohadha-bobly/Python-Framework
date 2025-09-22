import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

# App title
st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers (sample metadata)")

# Data sample
if st.checkbox("Show raw data sample"):
    st.write(df.head())

# Year filter
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.write(f"Showing papers from {year_range[0]} to {year_range[1]}")

# Visualization 1: Publications per year
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
st.pyplot(fig)

# Visualization 2: Top journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
ax.set_xlabel("Number of Publications")
ax.set_ylabel("Journal")
st.pyplot(fig)

# Visualization 3: Sources
st.subheader("Publications by Source")
source_counts = filtered_df['source_x'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=source_counts.values, y=source_counts.index, ax=ax)
ax.set_xlabel("Number of Publications")
ax.set_ylabel("Source")
st.pyplot(fig)
