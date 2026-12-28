# Workforce Demand Forecasting

Forecast headcount from attrition and hiring plans and quantify monthly workforce gaps.

Synthetic learning project built to practise the target role skills. No employer or customer data is used.

## Architecture

```mermaid
flowchart LR
  A[Synthetic input] --> B[Validation and scoring]
  B --> C[Decision or KPI output]
  C --> D[Human review and monitoring]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Metrics and monitoring

Unit tests cover the core calculation, edge cases and routing rules. In production I would log input completeness, decision rates, alert precision, runtime and drift, with human approval for high impact cases.
