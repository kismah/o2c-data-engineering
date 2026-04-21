# 📦 O2C Data Engineering Project (SAP SD Simulation)

## 🔍 Overview

This project simulates an end-to-end Order-to-Cash (O2C) cycle based on SAP SD concepts using a modern data stack.

## 🔄 Pipeline

1. Order Creation (VBAK)
2. Delivery Processing (LIKP)
3. Billing (VBRK)
4. Payment Tracking (BSEG)

## 🛠 Tech Stack

* Python (Pandas, NumPy)
* SQL (optional)
* Matplotlib

## 📊 Analytics

* Revenue trend analysis
* Delivery delay tracking
* Payment delay analysis
* Top customers by revenue

## ▶️ How to Run

```bash
python src/data_generation.py
python src/o2c_pipeline.py
python src/transformations.py
python src/analytics.py
```

## 📁 Output

* CSV datasets in `/data`
* Charts in `/outputs/charts`

## 🎯 Use Case

Industry-style simulation of SAP SD Order-to-Cash pipeline for analytics engineering.
