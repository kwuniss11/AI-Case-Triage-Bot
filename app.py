import streamlit as st
import pandas as pd
from textblob import TextBlob
import os

st.set_page_config(page_title="AI Case Triage Bot", page_icon="🚀", layout="wide")

st.title("🚀 AI Case Triage Dashboard")
st.markdown("### Oracle NetSuite Escalation Management Optimization")
st.write("This tool uses NLP to scan customer messages and metadata to prioritize the most urgent escalations.")

# --- SIDEBAR: Strategy & Filters ---
st.sidebar.header("🛠️ Strategy Controls")

# 1. File Upload (Optional)
uploaded_file = st.sidebar.file_uploader("Upload your own Case CSV", type="csv")

# --- LOGIC: Load Data ---
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

# Decide which data to use
if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("Using uploaded data!")
else:
    # Fallback to the local cases.csv for a "Demo Mode"
    if os.path.exists('cases.csv'):
        df = load_data('cases.csv')
        st.sidebar.info("💡 Showing Demo Data. Upload a CSV to test your own.")
    else:
        st.error("No data found. Please upload a 'cases.csv' file.")
        st.stop()

# --- LOGIC: NLP Sentiment Analysis ---
def get_sentiment_boost(text):
    """Calculates sentiment polarity and returns a weighted priority boost."""
    polarity = TextBlob(str(text)).sentiment.polarity
    if polarity < 0:
        # Scale: max frustration (-1.0) gives +20 points
        return round(abs(polarity) * 20, 2)
    return 0.0

# Apply the logic to the dataframe
df['AI_Sentiment_Boost'] = df['Customer_Message'].apply(get_sentiment_boost)
df['Priority_Score'] = (df['Aging days'] * 2) + (df['LMD'] * 5) + df['AI_Sentiment_Boost']

# --- SIDEBAR: Dynamic Filters ---
st.sidebar.subheader("Segment Analysis")
all_types = df['Customer_Type'].unique().tolist()
selected_types = st.sidebar.multiselect("Filter by Customer Segment", all_types, default=all_types)

# Filter the dataframe based on selection
filtered_df = df[df['Customer_Type'].isin(selected_types)].copy()

# --- MAIN DASHBOARD VIEW ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔥 High Priority Escalation Queue")
    # Sort by Priority Score
    sorted_df = filtered_df.sort_values(by='Priority_Score', ascending=False)
    
    # Stylized Dataframe
    st.dataframe(
        sorted_df[['Case_ID', 'Customer_Type', 'Priority_Score', 'AI_Sentiment_Boost', 'Customer_Message']],
        use_container_width=True,
        hide_index=True
    )

with col2:
    st.subheader("📊 Priority Distribution")
    st.bar_chart(sorted_df.set_index('Case_ID')['Priority_Score'])

# --- PRODUCT INSIGHTS ---
st.divider()
st.subheader("🧠 AI PM Insights")
st.write("""
This dashboard demonstrates a **Hybrid Prioritization Model**:
1. **Rule-Based:** Uses standard metadata like 'Aging days' (Time since open) and 'LMD' (Last Modified).
2. **NLP-Based:** Uses TextBlob to identify 'negative sentiment polarity' in customer messages.
3. **Strategic Segmentation:** Allows managers to isolate Enterprise vs. SMB risks.
""")
