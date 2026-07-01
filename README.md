# LeadGen Pro - Automated Lead Generation System

## Overview

LeadGen Pro is a Python-based lead generation automation tool that processes company datasets and organizes lead information automatically.

The application allows users to select any CSV dataset from their local system, performs data cleaning, generates contact email formats, validates websites, calculates lead scores, and exports the processed data into an Excel file along with a detailed summary report.

---

## Features

### Data Collection
- Load company datasets from CSV files
- Select CSV files using a file picker
- Process datasets containing company information

### Data Extraction
Extracts key lead information such as:
- Company Name
- Website
- LinkedIn Profile
- City
- Country
- Industry
- CEO Information

### Data Cleaning
- Remove duplicate records
- Handle missing values
- Standardize output format

### Lead Enrichment
- Generate professional contact email formats
- Create combined location field
- Add processing metadata

### Website Validation
- Verify website accessibility
- Identify active and invalid websites
- Store validation results

### Lead Scoring
Calculate lead quality scores based on:
- Website availability
- LinkedIn availability
- CEO information availability

### Reporting
Generate:
- Excel lead database
- Processing report
- Website validation summary
- Lead analysis summary

---

## Technologies Used

- Python
- Pandas
- Requests
- OpenPyXL
- Tkinter

---

## Project Structure

```text
LeadGenPro/
│
├── data/
│
├── output/
│   ├── leads.xlsx
│   └── report.txt
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Output Files

### leads.xlsx

Contains:

- Company Name
- Website
- LinkedIn
- City
- Country
- Location
- Industry
- CEO
- Contact Email
- Email Source
- Website Status
- Lead Score
- Processed Date
- Lead Source

### report.txt

Contains:

- Execution Date
- Total Records Processed
- Duplicate Records Removed
- Website Validation Results
- Lead Score Analysis
- Processing Status

---

## Workflow

```text
Select CSV File
        ↓
Load Dataset
        ↓
Clean Data
        ↓
Generate Emails
        ↓
Validate Websites
        ↓
Calculate Lead Scores
        ↓
Export Excel
        ↓
Generate Report
```

---

## How To Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python main.py
```

### Select Dataset

Choose a CSV dataset when prompted.

The application will automatically:

1. Load the dataset
2. Clean the data
3. Generate contact emails
4. Validate websites
5. Calculate lead scores
6. Export results

---

## Sample Use Case

This tool can be used by:

- Business Development Teams
- Sales Teams
- Recruitment Agencies
- Startup Research Teams
- Marketing Teams

to organize and prioritize company leads efficiently.

---

## Author

Sahil
MCA Student
Python Automation Internship Assignment