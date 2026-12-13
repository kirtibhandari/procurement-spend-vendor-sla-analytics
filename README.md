# UAE Procurement Spend &amp; Vendor SLA Performance Analytics Engine

## Executive Summary
This enterprise data project models a public-sector procurement intelligence environment across the United Arab Emirates (**Dubai, Abu Dhabi, Sharjah, Ras Al Khaimah, and Fujairah**). It analyzes **150 vendor contracts** representing **AED 365.4M** in approved budget allocations across logistics, cold chain distribution, warehousing, equipment maintenance, and packaging.

Using an automated 3-way matching logic and vendor SLA scoring engine, this model identifies **AED 3.1M in pricing overcharge leakages** and flags **AED 14.7M in potential SLA defect claims** across 49 high-risk vendor contracts.

---

## Strategic Business Impact &amp; Key Metrics

* **Total Approved Contract Value:** AED 365,368,000
* **Total Actual Billed Spend:** AED 368,464,800
* **Net Price Overcharge / Leakage:** **AED 3,096,800** (58.7% of contracts experienced budget overruns)
* **Average Portfolio SLA Compliance:** 87.06% (Benchmark Target: 95.0%)
* **Total Estimated SLA Defect Claims:** **AED 14,693,136**
* **Critical Vendor SLA Breaches:** 49 contracts flagged (&lt;85.0% score) requiring immediate commercial escalation.

---

## Technical Architecture &amp; Tools Used

* **Excel / OpenPyXL:** 3-Sheet Financial Model with dynamic `SUMIF`, `COUNTIFS`, `AVERAGEIF` formulas, 3-way match reconciliation tables, and executive KPI cards.
* **Python (Pandas &amp; NumPy):** Automated spend audit engine (`procurement_analysis.py`) performing data ingestion, leakage aggregation, and regional risk classification.
* **SQL (Analytics Queries):** Multi-table queries written for PostgreSQL/Snowflake data warehouse deployment.

---

## Repository Structure

├── procurement\_spend\_vendor\_sla\_data.csv # Raw 150-contract dataset ├── UAE\_Procurement\_Spend\_SLA\_Model.xlsx # Executive 3-Sheet Excel Model ├── procurement\_analysis.py # Automated Python Audit Engine └── README.md # Project documentation &amp; business impact

---

## How to Run the Analysis 
\`\`\`bash 
* Ingest raw contract data and run the automated spend &amp; SLA audit: python3 procurement\_analysis.py
