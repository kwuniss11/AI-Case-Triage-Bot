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
- **AI/NLP:** 
  - **Sentiment Polarity:** TextBlob (Detects customer frustration)
  - **Keyword Analysis:** Scans for 'urgent', 'delayed', 'error', etc.
- **Hybrid Scoring Formula:** 
  `Priority = (Aging Days * 2) + (LMD * 5) + (Sentiment Boost) + (Keyword Boost)`

## 📉 Dashboard Features
- **KPI Metrics:** Total cases, high-priority counts, and average priority scores at a glance.
- **Dynamic Filtering:** Filter by Customer Type (Enterprise vs. SMB).
- **Interactive Visuals:** Bar charts for priority distribution.
- **Exportable Reports:** Download the prioritized queue as a CSV for offline action.

## 📈 Impact Analysis
By integrating Sentiment Analysis, we move from **Reactive** support (waiting for a case to get old) to **Proactive** support (acting when a customer is first frustrated).

## 🚀 How to Run
1. Clone the repo.
2. Install requirements: `pip install streamlit pandas textblob`
3. Run the app: `streamlit run app.py`
4. Upload `cases.csv` to see the AI in action.

## 📊 Evaluation Strategy
To ensure the triage bot provides reliable and actionable insights, we employ a multi-layered evaluation approach:

1. **Baseline Comparison:** We compare the AI-prioritized rankings against historical manual triage data to measure "Ranking Displacement" (how much the AI moves high-risk cases to the top).
2. **Sentiment Accuracy Audit:** Periodic manual review of cases with high "Sentiment Boost" to verify that the NLP logic correctly identifies frustration and urgency vs. neutral technical descriptions.
3. **Threshold Tuning:** Continuous adjustment of the weights for Aging vs. Sentiment based on feedback from Escalation Managers to find the "Sweet Spot" for prioritization.
4. **Business Impact (MTTA):** Measuring the *Mean Time to Action* for top-scored cases before and after the implementation of the bot.

