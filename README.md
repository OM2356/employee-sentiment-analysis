# Employee Sentiment Analysis – Final LLM Assessment

Analyses employee messages with **TextBlob** to label sentiment, score employees monthly, rank them, flag flight risks and model sentiment trends with **linear regression**.

## Project structure
```
├── sentiment_analysis.ipynb   # full pipeline (commented, with EDA + observations)
├── generate_data.py           # creates a synthetic dataset (stand-in data)
├── data/employee_messages.csv # columns: date, from, subject, body
├── outputs/                   # charts and CSV results
├── requirements.txt
└── .env.example
```

## Setup
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # edit if needed
python generate_data.py                               # skip if you use your own dataset
jupyter notebook sentiment_analysis.ipynb             # Run All
```

## Using the assessment dataset
Place the file in `data/` and set in `.env`: `DATA_PATH`, `COL_DATE`, `COL_EMPLOYEE`, `COL_TEXT` to match its column names (csv or xlsx supported). No code changes needed.

## Methodology
1. **Sentiment labeling** – TextBlob polarity: > 0.05 Positive, < -0.05 Negative, else Neutral.
2. **EDA** – distributions, messages per month, sentiment mix by month and by employee, with observations.
3. **Monthly score** – per employee, Positive = +1, Neutral = 0, Negative = −1, summed per month (resets monthly).
4. **Ranking** – per month, top 3 positive and top 3 negative employees (ties broken alphabetically).
5. **Flight risk** – employee with ≥ 6 negative messages inside any rolling 30-day window (configurable via `NEG_THRESHOLD`, `WINDOW_DAYS`).
6. **Linear regression** – monthly score vs. month index per employee and company-wide; slope sign gives Improving / Flat / Declining.

## Outputs
`monthly_scores.csv`, `monthly_rankings.csv`, `flight_risk_employees.csv`, `regression_trends.csv` and PNG charts in `outputs/`.

## Limitations
TextBlob is lexicon-based and misses sarcasm and context. The bundled data is synthetic; results on the real dataset will differ. Flight-risk flags are indicators for follow-up only.
