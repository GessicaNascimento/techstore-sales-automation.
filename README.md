# TechStore Sales Pipeline & Automated Reporting
> Automated ETL and Data Visualization Pipeline for Multi-Category E-Commerce Analysis.

## 1. Project Overview & Business Context
This project implements an end-to-end data pipeline designed to automate monthly sales auditing for "TechStore", an e-commerce retailer. In production environments, operational data is often fragmented or exported in flat formats. The core objective of this system is to ingest raw transactional logs, process key financial metrics, isolate performance anomalies, and generate structured, stakeholder-ready corporate reports.

### Business Requirements Addressed:
* **Automated Aggregation:** Comprehensive sales performance tracking segmented by product categories.
* **Inventory Anomalies:** Precise isolation of top-performing items (revenue drivers) and underperforming stock (capital lockup).
* **Data Visualization:** High-fidelity graphical components mapped to cognitive design principles to streamline executive decision-making.
* **Prescriptive Insights:** Algorithmic recommendation generation based on operational metrics.

---

## 2. System Architecture & Tech Stack
The system is architected as a decoupled ETL (Extract, Transform, Load) pipeline using Python 3, ensuring strict separation of concerns and data integrity.

### Core Technologies:
* **Engine:** Python 3.11+
* **Data Manipulation:** `pandas` (Vectorized matrix operations and data wrangling)
* **Visualization:** `matplotlib` (Statistical data presentation and quality graphics)
* **Storage Interface:** `openpyxl` (Structured multi-sheet spreadsheet writing)

---

## 3. Data Engineering & Mathematical Methodology
The pipeline processes transactional records by leveraging vectorized operations in `pandas`, which avoids native Python loops and ensures optimized memory usage (`O(N)` time complexity for linear scans).

### 3.1 Data Transformation & Grouping Logic
The core analytical backend transforms raw transaction logs into aggregated business insights using a memory-efficient split-apply-combine strategy via `.groupby()`:
* **Split:** The dataset is partitioned into distinct memory segments based on the `Category` key.
* **Apply:** Vectorized aggregation functions (`sum` for volume, `mean` for unit cost) are computed concurrently across matrix rows.
* **Combine:** The reduced multidimensional arrays are re-assembled into an indexed summary dataframe.

### 3.2 Mitigation of Cognitive Load in Data Visualization
A key architectural upgrade from the legacy academic version was the elimination of **Pie Charts** for multi-class distribution comparison. 

**The Cognitive Problem:** The human visual cortex suffers from high cognitive friction when trying to discern minor angular variations (e.g., distinguishing between a 16.5% and a 16.8% slice). This introduces ambiguity and impedes rapid executive decision-making.

**The Engineering Solution:** Implemented a sorted **Vertical Bar Chart** with clear data labels and crisp geometric contrasts. This transforms slice area estimation into a straightforward linear height comparison, leveraging pre-attentive visual attributes for instant evaluation.

---

## 4. Algorithmic Recommendations & Executive Insights
The pipeline contains an automated prescriptive layer that evaluates the resulting matrices and prints operational diagnostics dynamically to the console terminal based on inventory velocities:

* **High Demand Alert (`Total_Vendido` == Max):** Automatically tags categories requiring preventive stock expansion to mitigate supply chain stockouts.
* **Underperformance Alert (`Total_Vendido` == Min):** Identifies categories suffering from capital lockup, signaling the need for immediate marketing intervention or pricing audits.

---

## 5. Execution Guide & Deployment
To replicate the environment and execute the pipeline locally, follow the structural commands below:

### Setup & Installation
```bash
# 1. Initialize and activate the virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install production dependencies
pip install -r requirements.txt

# 3. Execute the ETL pipeline
python3 src/main.py
