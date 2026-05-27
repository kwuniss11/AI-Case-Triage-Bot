import streamlit as st
import pandas as pd
from textblob import TextBlob

st.set_page_config(page_title="Case Triage Bot", page_icon="🚀")

st.title("🚀 Case Triage Dashboard")
st.write("Oracle NetSuite Escalation Management")

# 1. File Upload
uploaded_file = st.file_uploader("Upload your daily Case CSV", type="csv")

# 2. Logic Layer: Real NLP Sentiment Analysis
def get_sentiment_boost(text):
    """Calculates sentiment polarity and returns a weighted priority boost."""
    # TextBlob returns a polarity from -1.0 (angry) to +1.0 (happy)
    polarity = TextBlob(str(text)).sentiment.polarity
    
    # We only care about negative sentiment (frustrated customers)
    if polarity < 0:
        # We turn the negative polarity into a positive point boost
        # e.g., -0.5 polarity becomes a 10 point boost (0.5 * 20)
        return round(abs(polarity) * 20, 2)
    return 0.0

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # 3. Sidebar: Product Strategy (Customer Segmentation)
    st.sidebar.header("Strategy Filters")
    all_types = df['Customer_Type'].unique().tolist()
    selected_types = st.sidebar.multiselect("Filter by Customer Segment", all_types, default=all_types)

    # Filter the dataframe
    filtered_df = df[df['Customer_Type'].isin(selected_types)].copy()

    # 4. Apply Hybrid Scoring
    filtered_df['AI_Sentiment_Boost'] = filtered_df['Customer_Message'].apply(get_sentiment_boost)
    
    # Rule-based (Aging/LMD) + AI-based (Sentiment)
    filtered_df['Priority_Score'] = (filtered_df['Aging days'] * 2) + (filtered_df['LMD'] * 5) + filtered_df['AI_Sentiment_Boost']

    # 5. Display Dashboard
    st.subheader("High Priority Escalations (NLP Enabled)")
    st.dataframe(filtered_df.sort_values(by='Priority_Score', ascending=False), use_container_width=True)

    # 6. Visualizing (The "PM View")
    st.subheader("Priority Distribution")
    st.bar_chart(filtered_df[['Case_ID', 'Priority_Score']].set_index('Case_ID'))
else:
    st.info("Please upload a CSV file to get started. Tip: Ensure your CSV has 'Customer_Type', 'Case_ID', 'LMD', 'Aging days', and 'Customer_Message' columns.")
