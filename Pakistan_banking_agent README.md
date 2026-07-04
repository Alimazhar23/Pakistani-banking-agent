# 🏦 Pakistani Banking Financial Insights Agent

> An AI-powered agent that answers natural language questions about Pakistan's banking sector using real State Bank of Pakistan (SBP) data stored in Google BigQuery.

**Google × Kaggle 5-Day AI Agents Intensive 2026 | Agents for Business Track**
**Submitted by:** Ali Mazhar | [Kaggle](https://www.kaggle.com/alimazhar23) | [LinkedIn](https://linkedin.com/in/ali-mazhar70)

---

## 🎯 Problem Statement

Pakistan's State Bank publishes vast amounts of banking sector data, but it exists in raw, complex formats — hundreds of spreadsheets and tables. This creates real friction:

- **Bank analysts** must manually dig through Excel files to extract trends
- **Investors and researchers** need SQL knowledge just to answer basic questions
- **Decision-makers** lose valuable time getting simple insights

**Example:** Finding "which bank group has the highest NPLs over the last 5 years" requires downloading multiple SBP reports, cleaning data, and writing complex queries — a process that takes hours.

---

## 💡 Solution

The **Pakistani Banking Financial Insights Agent** lets anyone ask questions in plain English and receive accurate, data-backed answers in seconds:

- *"What is the latest deposit trend for scheduled banks?"*
- *"Which bank group has the highest non-performing loans?"*
- *"Compare profitability between local private and public sector banks"*

The agent automatically generates SQL queries, runs them against real SBP data in BigQuery, and returns clear natural language insights.

---

## 🏗️ Architecture

```
User (Natural Language Question)
           ↓
   pak_banking_agent
   (Google ADK 2.3 · Gemini 2.0 Flash)
           ↓
   run_bigquery_query (Agent Tool)
           ↓
   Google BigQuery
   Project: sql-project-499120
   Dataset: pakistan_banking
           ↓
   ┌─────────────────────────────────────┐
   │ banks_group_key_variables           │
   │ total_deposits_scheduled_banks      │
   │ fsi_islamic_banking                 │
   └─────────────────────────────────────┘
           ↓
   Natural Language Answer → User
```

---

## 📊 Data Sources

All data sourced from **State Bank of Pakistan (SBP) EasyData** — [easydata.sbp.org.pk](https://easydata.sbp.org.pk)

| Table | Description | Frequency | Period |
|-------|-------------|-----------|--------|
| `banks_group_key_variables` | Deposits, Assets, NPLs, Profit by bank group | Quarterly | 2020–2025 |
| `total_deposits_scheduled_banks` | Total deposits of all scheduled banks | Monthly | 2020–2025 |
| `fsi_islamic_banking` | Financial Soundness Indicators of Islamic Banking | Quarterly | 2020–2025 |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| Google ADK 2.3 | Agent framework |
| Gemini 2.0 Flash | LLM backbone |
| Google BigQuery | Data warehouse |
| Antigravity IDE | Development & testing |
| Agents CLI | Agent skills |
| Python 3.11+ | Core language |
| google-cloud-bigquery | BigQuery Python client |

---

## 🚀 Key Concepts Demonstrated

- ✅ **Agent / ADK** — Built using Google Agent Development Kit 2.3
- ✅ **Agent Skills (Agents CLI)** — Integrated via google-agents-cli
- ✅ **Antigravity IDE** — Used for development, testing, and demo

---

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.11+
- Google Cloud account with BigQuery access
- Google AI Studio API key (Gemini)
- `uv` package manager

### 1. Clone the repository
```bash
git clone https://github.com/alimazhar23/pakistani-banking-agent
cd pakistani-banking-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables
```bash
export GOOGLE_API_KEY=your_gemini_api_key
export GOOGLE_CLOUD_PROJECT=sql-project-499120
```

### 4. Set up BigQuery
- Create a Google Cloud project
- Enable BigQuery API
- Create dataset: `pakistan_banking`
- Upload the 3 CSV files from SBP EasyData to BigQuery tables

### 5. Run the agent
```bash
python agent.py
```

Or run via Antigravity IDE — open the project folder and use the built-in agent runner.

---

## 💬 Example Queries

```
"What is the latest deposit trend for scheduled banks?"
→ Agent queries total_deposits_scheduled_banks and returns monthly trend

"Which bank group has the highest non-performing loans?"
→ Agent queries banks_group_key_variables, filters NPL series, returns comparison

"Compare profitability between local private and public sector banks"
→ Agent runs profit after tax query grouped by bank type

"How have Islamic banking soundness indicators changed since 2020?"
→ Agent queries fsi_islamic_banking and returns trend analysis
```

---

## 📁 Project Structure

```
pakistani-banking-agent/
├── agent.py              # Main agent code
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── architecture.html     # Architecture diagram
```

---

## ⚠️ Security Note

No API keys or passwords are included in this repository. All credentials are managed via environment variables.

---

## 📈 Business Value

This agent directly addresses the **"cost or revenue on the line"** criteria:

- Reduces analyst research time from **hours to seconds**
- Makes SBP banking data accessible to **non-technical stakeholders**
- Enables faster, data-driven financial decision making
- Applicable to banks, regulators, investors, and financial journalists

---

## 🙏 Acknowledgements

- **State Bank of Pakistan** for publicly available banking data via EasyData
- **Google & Kaggle** for the AI Agents Intensive course and platform
- **Google ADK team** for the Agent Development Kit

---

*Submitted for Google × Kaggle 5-Day AI Agents Intensive 2026 — Agents for Business Track*
