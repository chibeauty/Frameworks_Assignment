import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

sns.set_style('whitegrid')

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of CORD-19 metadata (metadata.csv)")

@st.cache_data
def load_data():
    # load the sampled cleaned parquet produced by the notebook
    return pd.read_parquet('clean_metadata_sample.parquet')

try:
    df = load_data()
except Exception as e:
    st.error(f"Could not load cleaned data: {e}. Run the notebook to create 'clean_metadata.parquet'.")
    st.stop()

years = sorted(df['year'].dropna().unique())
min_year, max_year = int(min(years)), int(max(years))

year_range = st.slider('Select year range', min_year, max_year, (min_year, max_year))

mask = df['year'].between(year_range[0], year_range[1])
filtered = df[mask]

st.subheader('Publications by year')
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
year_counts.plot(kind='bar', ax=ax)
ax.set_xlabel('Year')
ax.set_ylabel('Count')
st.pyplot(fig)

st.subheader('Top Journals')
top_j = filtered['journal'].value_counts().head(15)
fig, ax = plt.subplots(figsize=(8,5))
ax = top_j.plot(kind='barh')
ax.invert_yaxis()
st.pyplot(fig)

st.subheader('Title Word Cloud')
text = ' '.join(filtered['title'].dropna().astype(str).tolist())
if text.strip():
    wc = WordCloud(width=800, height=300, background_color='white').generate(text)
    fig, ax = plt.subplots(figsize=(10,4))
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)
else:
    st.write('No titles available for selected range')

st.subheader('Sample of data')
st.dataframe(filtered[['cord_uid','title','year','journal']].head(50))
