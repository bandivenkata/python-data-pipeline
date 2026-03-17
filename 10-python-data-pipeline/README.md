# 🐍 Python Financial Data Pipeline

A production-quality **ETL + Analytics pipeline** using Python, Pandas, NumPy, and Matplotlib — inspired by data pipeline and visualization work done at Intuit and AT&T.

## 🏗️ Pipeline Flow

```
CSV Input (transactions.csv)
        ↓
DataExtractor   → Load CSV/JSON into Pandas DataFrame
        ↓
DataTransformer → Clean, normalize, validate, enrich
  - Drop duplicates
  - Fill missing values
  - Normalize types (uppercase, date parsing)
  - Filter invalid amounts
  - Add derived columns (year, month, amount_bucket)
        ↓
DataAnalyzer    → NumPy + Pandas statistics
  - Overview (total volume, unique customers)
  - Breakdown by type, category
  - Monthly summary
  - Top customers
  - Percentile stats (p90, p95, p99)
        ↓
DataVisualizer  → Matplotlib charts
  - Monthly trends bar chart
  - Category donut chart
  - Top customers horizontal bar
  - Amount distribution histogram
        ↓
ReportGenerator → CSV + JSON exports
```

## 🚀 Tech Stack
| Layer | Technology |
|-------|-----------|
| Language | Python 3.11 |
| Data | Pandas 2.x, NumPy 1.26 |
| Visualization | Matplotlib 3.8 |
| Testing | Pytest, pytest-cov |

## 📦 Features
- ✅ Full ETL pipeline with clean separation of concerns
- ✅ Pandas cleaning: deduplication, null handling, type normalization
- ✅ NumPy statistical analysis: mean, std, percentiles (p90/p95/p99)
- ✅ Matplotlib charts saved as PNG files
- ✅ CSV + JSON report exports with timestamps
- ✅ Pytest unit tests with fixtures
- ✅ Structured logging throughout

## 🏃 Running Locally
```bash
pip install -r requirements.txt
python main.py

# Run tests
pytest tests/ -v --cov=pipeline
```

## 📁 Output Files
After running, the `output/` folder contains:
- `monthly_trends.png` — Bar chart of monthly volume
- `category_breakdown.png` — Donut chart by category
- `top_customers.png` — Top 10 customers by spend
- `summary_<timestamp>.json` — Full stats report
- `monthly_report_<timestamp>.csv` — Monthly breakdown
- `cleaned_transactions_<timestamp>.csv` — Cleaned data

## 👤 Author
**Venkata Sri Sai Satya Varun Bandi** — Sr. Java Full Stack Developer  
📧 bandivenkata311@gmail.com
