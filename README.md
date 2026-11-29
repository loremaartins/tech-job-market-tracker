# 💼 Tech Job Market Intelligence Tracker

An interactive data analytics dashboard built with **Python**, **Streamlit**, **Pandas**, and **Plotly** to analyze software engineering hiring trends, remote work distribution, in-demand technologies, and compensation benchmarks.

![Python](https://shields.io)
![Streamlit](https://shields.io)
![Pandas](https://shields.io)
![Plotly](https://shields.io)

## ✨ Key Features

* **Multi-Dimensional Filtering:** Filter job market data dynamically by **Seniority Level**, **Work Model** (Remote, Hybrid, On-Site), and **Primary Tech Stack**.
* **Market KPIs:** Real-time metrics tracking total analyzed positions, average annual compensation, and percentage of remote roles.
* **Interactive Visualizations:**
  * Bar chart ranking the most requested primary tech stacks.
  * Donut chart illustrating work model distribution.
  * Grouped bar chart comparing average salaries across seniority levels and work arrangements.
* **Data Table View:** Expandable dataset inspector for detailed review of filtered job records.

## 📁 Project Structure

```text
tech-job-market-tracker/
├── app.py              # Main Streamlit dashboard application
├── jobs_data.csv       # Structured tech job market dataset
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd tech-job-market-tracker
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## 🛠️ Tech Stack

* **Python** – Core programming language
* **Streamlit** – Interactive web app framework
* **Pandas** – Data cleaning, filtering, and aggregation
* **Plotly Express** – Interactive charts and visual analytics
