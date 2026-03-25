# Spark data modeling demo

Mid-level **Apache Spark / PySpark** tutorial: build a **multi-fact star schema** from CSV sources, with partitioning, broadcast joins, window functions, and data quality checks.

## Goals

- Dimensional model: dimensions + **fact_sales** and **fact_returns**
- **Partitioned** fact writes (e.g. by `order_date`)
- **Broadcast joins** for small dimensions (products, customers)
- **Window** analytics (running totals, rankings per customer/product)
- **Data quality**: null keys, dedupe, logged drop counts
- **Configuration**: paths and options via YAML (or dataclass)

## Project layout

```
spark-data-modeling-demo-2/
├── config.yaml                 # raw_path, mart_path, partitions
├── src/
│   ├── config.py               # load config
│   ├── ingest.py               # read all 4 CSVs
│   ├── transform/
│   │   ├── sales.py            # dimension transforms + fact_sales
│   │   ├── returns.py          # fact_returns (join orders, products)
│   │   └── dim_date.py         # dim_date from date range
│   ├── quality.py              # null checks, stats logging
│   └── model.py                # partitioned writes, broadcast joins
└── README.md
```

## Topics

| Topic | Usage |
|--------|--------|
| **Broadcast join** | Small products/customers tables broadcast to reduce shuffle |
| **Windowing** | Running totals or rankings per customer or product |
| **Partitioning** | `partitionBy("order_date")` (or similar) when writing facts |
| **Data quality** | Drop/dedupe null keys; log dropped row counts |
| **Config** | Centralize paths and options (YAML + loader) |
| **dim_date** | Calendar dimension from `order_date` (year, month, week, etc.) |

## Prerequisites

- Python 3.10+
- Apache Spark with **PySpark** (local or cluster)

## Quick start

*(Add install steps and entrypoint command once `requirements.txt` and main driver are in place.)*
