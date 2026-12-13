\# UAE Procurement Spend &amp; Vendor SLA Audit Dashboard 
![Dashboard Preview](dashboard\_preview.png) 

## Executive Summary 
This enterprise procurement audit engine analyzes \*\*AED 362.0M\*\* in actual procurement spend across \*\*150 commercial contracts\*\* in the United Arab Emirates. Designed to address price leakage and vendor non-compliance, the audit identified \*\*+AED 4.02M in net overspend\*\* above approved contract values while tracking key Service Level Agreement (SLA) performance metrics across 5 UAE regions. 

--- 

## Commercial Impact &amp; Key Metrics 
\* \*\*Total Managed Contracts:\*\* 150 Active &amp; Audited Agreements 
\* \*\*Total Approved Contract Value:\*\* AED 357.95M 
\* \*\*Total Actual Spend:\*\* AED 361.98M 
\* \*\*Net Price Leakage (Variance):\*\* +AED 4.02M Overcharge Identified 
\* \*\*Average SLA Compliance Score:\*\* 87.06% 
\* \*\*High-Risk Vendor Contracts:\*\* 30 Agreements (Flagged for Immediate Audit) 

--- 

## Key Dashboard Features 
1\. \*\*Top Executive Banner:\*\* Instant visibility into portfolio spend, contract values, net variance, SLA compliance, and high-risk breach counts. 
2\. \*\*Category Spend Analysis:\*\* Horizontal bar breakdown identifying \*\*Cold Chain Distribution\*\* (\~AED 85M) and \*\*Equipment Maintenance\*\* (\~AED 75M) as primary spend drivers. 
3\. \*\*Regional Spend Distribution:\*\* Geographic allocation ring chart covering Abu Dhabi (22.5%), Sharjah (21.4%), Dubai (20.5%), Ras Al Khaimah (18.2%), and Fujairah (17.4%). 
4\. \*\*Itemized Vendor Audit Table:\*\* Detailed line-by-line breakdown of supplier compliance, contractual budget vs. actual spend, and assigned risk levels. 
5\. \*\*Dynamic Slicers:\*\* Interactive multi-select filters for \*\*UAE Region\*\* and \*\*Vendor Risk Level\*\*. 

--- ## Tech Stack &amp; Methodology 
\* \*\*Business Intelligence:\*\* Google Looker Studio (Dashboarding, Cross-Filtering, Calculated Fields) \* \*\*Data Processing &amp; Analytics:\*\* Python (\`pandas\`, \`numpy\`) 
\* \*\*Data Modeling &amp; Measures:\*\* Excel / DAX (Sum Aggregations, SLA Weighted Averages, Conditional Risk Filters) 
\* \*\*Dataset Structure:\*\* 150 Contract Records across 5 UAE Territories (\`UAE-PROC-2024-001\` to \`150\`) 

--- 

## 📁 Repository Structure

\`\`\`text 
├── dashboard\_preview.png # Dashboard Architecture &amp; Visual Preview 
├── procurement\_spend\_vendor\_sla\_data.csv # Cleaned Procurement Dataset (150 Records) 
├── procurement\_analysis.py # Python Audit &amp; Data Pipeline Script 
└── UAE\_Procurement\_Spend\_SLA\_Model.xlsx # Master Data Model with Formatted Metrics

## How to Replicate

1. Download `procurement_spend_vendor_sla_data.csv`.
2. Open **Google Looker Studio** and connect to the CSV file (or linked Google Sheet).
3. Ensure numeric conversion on `Contract_Value_AED` and `Actual_Spend_AED`.
4. Apply the `Contract_ID Starts with UAE-` row filter to eliminate blank data.
