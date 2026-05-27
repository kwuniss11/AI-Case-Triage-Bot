# 🚀 AI Case Triage Bot: Hybrid Escalation Management

## 📌 Project Overview
A Streamlit-powered dashboard that automates the prioritization of Oracle NetSuite customer escalations. This tool combines **Rule-Based Logic** (Aging & Metadata) with **NLP-Driven Sentiment Analysis** to ensure high-risk cases are identified and actioned instantly.

## 🛠️ The "Why" (Business Case)
Manual triage in high-volume support environments is slow and prone to human error. Customer frustration is often hidden in "unstructured text" that traditional filters miss. This bot solves that by:
- Reducing manual review time by identifying urgent sentiment.
- Prioritizing high-value "Enterprise" accounts dynamically.
- Providing a visual heat-map of escalation priority.

## 🧠 Tech Stack & Logic
- **Frontend:** Streamlit (Python)
- **Data Processing:** Pandas
- **AI/NLP:** TextBlob (Sentiment Polarity Scoring)
- **Hybrid Scoring Formula:** 
  `Priority = (Aging Days * 2) + (LMD * 5) + (Sentiment Polarity Boost)`

## 📈 Impact Analysis
By integrating Sentiment Analysis, we move from **Reactive** support (waiting for a case to get old) to **Proactive** support (acting when a customer is first frustrated).

## 🚀 How to Run
1. Clone the repo.
2. Install requirements: `pip install streamlit pandas textblob`
3. Run the app: `streamlit run app.py`
4. Upload `cases.csv` to see the AI in action.
