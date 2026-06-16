# Cleo AI — Demand Forecasting Agent

**IronHack Final Project** | Olawuyi Adetunji Abiodun

An AI-powered demand forecasting system that analyses retail inventory data and generates weekly purchase orders. Built around a Claude-backed agent that interprets sales trends and produces actionable reorder recommendations.

---

## Project structure

```text
.
├── .env.example                          # API key template — copy to .env and fill in
├── .gitignore
├── environment.yml                       # Conda environment spec (repo root)
├── server.js                             # Node/Express server at repo root (alternative entry point)
├── strategic_plan.md                     # Business strategy and roadmap
├── roi_risk_assessment.md                # ROI projections and risk register
├── use_case_definition.md                # Problem statement and use-case scoping
│
├── compliance/
│   ├── eu_ai_act_compliance.md           # EU AI Act risk classification & controls
│   └── gdpr_documentation.md            # GDPR data-processing assessment
│
├── mvp/                                  # Main deliverable — AI forecasting agent
│   ├── cleo_demand_forecasting_agent.ipynb  # Full pipeline: synthetic data → forecast → PO
│   ├── demand_forecasting_poc.html       # Browser-based POC interface (Claude API via proxy)
│   ├── server.py                         # Python/Flask server — proxies /api/analyse → Anthropic
│   ├── server.js                         # Node/Express server — alternative to server.py
│   ├── reshape_kaggle_to_poc.py          # Converts Kaggle retail dataset to POC CSV format
│   ├── requirements.txt                  # Python dependencies (pip)
│   ├── package.json                      # Node dependencies (Express)
│   └── README.md                         # This file
│
├── outputs/                              # Auto-generated on each notebook run
│   ├── 01_eda.png                        # Exploratory data analysis — seasonal patterns
│   ├── 02_forecast_grid.png              # Forecast vs actuals per category
│   ├── 03_dashboard.png                  # Weekly inventory health dashboard
│   └── PO_STORE-01_<date>.csv           # Purchase order draft ready for buyer review
│
└── poc/
    ├── kaggle_poc_data.csv               # POC input data (output of reshape_kaggle_to_poc.py)
    └── poc_documentation.md              # POC design notes and findings
```

> **Note:** All retail sales data is **synthetically generated** inside the notebook using configurable parameters (stores, SKUs, categories, date range). No external dataset download is required.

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

Open `mvp/cleo_demand_forecasting_agent.ipynb`. The notebook:

1. Generates synthetic POS data (3 stores, 40 SKUs, 2 years) — no external file needed
2. Trains per-SKU Ridge regression forecasting models
3. Classifies inventory health (~⅓ stockout risk, ~⅓ overstock, ~⅓ clean)
4. Calls the Claude agent to produce a weekly buyer brief
5. Writes results to `outputs/PO_STORE-01_<date>.csv` and three dashboard PNGs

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
