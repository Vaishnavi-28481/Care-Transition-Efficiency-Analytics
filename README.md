# Care Transition Efficiency & Placement Outcome Analytics

## Project Overview
This project analyzes the efficiency of the Unaccompanied Alien Children (UAC) care pipeline. The objective is to evaluate how effectively children move from CBP custody to HHS care and ultimately to sponsor placement.

## Objectives
- Measure Transfer Efficiency Ratio
- Evaluate Discharge Effectiveness
- Identify backlog accumulation
- Detect operational bottlenecks
- Analyze placement outcome trends

## Dataset
Columns:
- Date
- Apprehended
- CBP_Custody
- Transferred
- HHS_Care
- Discharged

## KPIs
- Transfer Efficiency
- Discharge Effectiveness
- Pipeline Throughput
- Backlog
- Net Accumulation

## Technologies Used
- Python
- Pandas
- Matplotlib
- Plotly
- Streamlit

## Dashboard Features
- Date Range Filter
- KPI Cards
- Transfer Efficiency Trend
- Discharge Effectiveness Trend
- Backlog Analysis
- Net Accumulation Analysis
- Bottleneck Detection

## Project Structure
```text
um_care_p1/
│
├── images/
│
├── app.py
├── main.py
├── README.md
├── requirements.txt
├── Care Transition Efficiency Report.pdf
│
├── data/
│   └── care_pipeline_final.csv
    └── HHS_Unaccompanied_Alien_Children_Program.csv
```
## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Key Findings
- Average Transfer Efficiency: 69.1%
- Average Discharge Effectiveness: 2.37%
- Maximum backlog observed on 20-Dec-2023
- Highest discharge count observed on 31-Aug-2023

## Author
Vaishnavi Metkar

## Acknowledgement

This project was completed as part of the Unified Mentor Data Analytics Program.