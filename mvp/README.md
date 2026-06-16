# Cleo AI — Demand Forecasting Agent

**IronHack Final Project** | Olawuyi Adetunji Abiodun

An AI-powered demand forecasting system that analyses retail inventory data and generates weekly purchase orders. Built around a Claude-backed agent that interprets sales trends and produces actionable reorder recommendations.

---

## Project structure

```text
.
├── cleo_demand_forecasting_agent.ipynb   # Main notebook — forecasting pipeline & PO generation
├── demand_forecasting_poc.html           # Browser-based POC interface (Claude API via proxy)
├── server.py                             # Python/Flask server — proxies /api/analyse → Anthropic
├── server.js                             # Node/Express server — alternative to server.py
├── reshape_kaggle_to_poc.py             # Prepares Kaggle retail dataset into POC CSV format
├── data/
│   ├── retail_sales.csv                 # Raw Kaggle retail sales dataset
│   └── retail_sales_cleaned.csv        # Cleaned version used by the notebook
├── outputs/                             # Generated outputs: PO CSVs + dashboard PNGs
├── kaggle_poc_data.csv                  # POC input data (output of reshape_kaggle_to_poc.py)
├── requirements.txt                     # Python dependencies (pip)
├── environment.yml                      # Conda environment spec
└── package.json                         # Node dependencies (Express)
```

---

## Setup

### Option A — Conda (recommended)

```powershell
conda env create -f environment.yml
conda activate cleo_forecasting
```

### Option B — venv + pip

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

### Environment variables

Copy `.env.example` or set the key directly:

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
```

---

## Running the POC

### Python server (recommended)

```powershell
python server.py
```

Open [http://localhost:5000](http://localhost:5000) — serves `demand_forecasting_poc.html` and proxies Claude API calls.

### Node server (alternative)

```powershell
npm install
npm start
```

Open [http://localhost:3001/demand_forecasting_poc.html](http://localhost:3001/demand_forecasting_poc.html).

---

## Running the notebook

```powershell
jupyter lab
```

Open `cleo_demand_forecasting_agent.ipynb`. The notebook:

1. Loads `data/retail_sales_cleaned.csv`
2. Runs feature engineering and forecasting
3. Calls the Claude agent to generate purchase orders
4. Writes results to `outputs/PO_STORE-01_<date>.csv`

If the kernel is not listed after environment creation:

```powershell
python -m ipykernel install --user --name=cleo_forecasting --display-name "Python (cleo_forecasting)"
```

---

## Data preparation

`reshape_kaggle_to_poc.py` converts the raw Kaggle retail dataset into the 7-column format expected by the POC (`SKU, Product, Sales, Stock, ReorderPoint, LeadTimeDays, UnitCost`):

```powershell
python reshape_kaggle_to_poc.py   # writes kaggle_poc_data.csv
```

| Column | Source |
| --- | --- |
| Sales (weekly avg) | Aggregated from transaction quantities |
| UnitCost | Averaged from `price_per_unit` |
| Stock | Estimated — not in Kaggle dataset |
| ReorderPoint | Derived: `(daily_sales × lead_time) × 1.2` |
| LeadTimeDays | Assumed by product category |
