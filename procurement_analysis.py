"""
Project 1: UAE Procurement Spend & Vendor SLA Analytics
Python Data Engine for Automated 3-Way Match Audit & Vendor Risk Analytics
Author: Kirti Bhandari
"""

import pandas as pd
import numpy as np

def run_procurement_audit(csv_path):
    print("="*70)
    print("  UAE EXECUTIVE PROCUREMENT AUDIT & VENDOR SLA PERFORMANCE ENGINE")
    print("="*70)
    
    # 1. Load Data
    df = pd.read_csv(csv_path)
    print(f"\n[+] Successfully ingested {len(df)} contract transaction records.")
    
    # 2. Spend & Price Leakage Audit
    df['Price_Variance_AED'] = df['Actual_Spend_AED'] - df['Contract_Value_AED']
    total_budget = df['Contract_Value_AED'].sum()
    total_spend = df['Actual_Spend_AED'].sum()
    net_leakage = df['Price_Variance_AED'].sum()
    
    overrun_contracts = df[df['Price_Variance_AED'] > 0]
    
    print("\n--- 1. SPEND & PRICE LEAKAGE SUMMARY ---")
    print(f"Total Approved Contract Value (AED): {total_budget:,.2f}")
    print(f"Total Actual Billed Spend (AED)     : {total_spend:,.2f}")
    print(f"Net Price Overcharge / Leakage (AED): {net_leakage:,.2f}")
    print(f"Contracts with Budget Overruns      : {len(overrun_contracts)} of {len(df)} ({len(overrun_contracts)/len(df):.1%})")
    
    # 3. Delivery SLA & Defect Loss Analysis
    df['Delivery_Delay_Days'] = df['Actual_Delivery_Days'] - df['Target_Delivery_Days']
    avg_sla = df['SLA_Compliance_Score_Pct'].mean()
    avg_defect_rate = df['Defect_Loss_Rate_Pct'].mean()
    sla_breaches = df[df['SLA_Compliance_Score_Pct'] < 85.0]
    
    # Calculate estimated defect claims in AED
    df['Defect_Claim_AED'] = df['Actual_Spend_AED'] * (df['Defect_Loss_Rate_Pct'] / 100.0)
    total_defect_claim = df['Defect_Claim_AED'].sum()
    
    print("\n--- 2. VENDOR SLA & DEFECT PERFORMANCE ---")
    print(f"Average Portfolio SLA Compliance    : {avg_sla:.2f}%")
    print(f"Average Defect Rate                 : {avg_defect_rate:.2f}%")
    print(f"Total SLA Defect Claims (AED)       : {total_defect_claim:,.2f}")
    print(f"Critical SLA Breaches (<85% Score)  : {len(sla_breaches)} contracts")
    
    # 4. Regional Breakdown
    print("\n--- 3. REGIONAL SPEND & RISK BREAKDOWN ---")
    regional = df.groupby('Region_UAE').agg(
        Contracts=('Contract_ID', 'count'),
        Total_Value_AED=('Contract_Value_AED', 'sum'),
        Actual_Spend_AED=('Actual_Spend_AED', 'sum'),
        Net_Variance_AED=('Price_Variance_AED', 'sum'),
        Avg_SLA=('SLA_Compliance_Score_Pct', 'mean'),
        High_Risk_Vendors=('Vendor_Risk_Level', lambda x: (x == 'High Risk').sum())
    ).reset_index()
    
    print(regional.to_string(index=False))
    
    # 5. Category Breakdown
    print("\n--- 4. PROCUREMENT CATEGORY AUDIT ---")
    category_summary = df.groupby('Procurement_Category').agg(
        Contracts=('Contract_ID', 'count'),
        Total_Spend_AED=('Actual_Spend_AED', 'sum'),
        Price_Variance_AED=('Price_Variance_AED', 'sum'),
        Avg_SLA=('SLA_Compliance_Score_Pct', 'mean')
    ).reset_index()
    
    print(category_summary.to_string(index=False))
    
    # 6. Actionable Audit Flags
    high_risk_list = df[(df['Vendor_Risk_Level'] == 'High Risk') | (df['SLA_Compliance_Score_Pct'] < 85.0)]
    print(f"\n[!] ALERT: Identified {len(high_risk_list)} High-Risk / SLA-Breaching Contracts requiring immediate escalation.")
    
    return df, regional, category_summary

if __name__ == "__main__":
    run_procurement_audit('/workspace/artifacts/procurement_spend_vendor_sla_data.csv')
