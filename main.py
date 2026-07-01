import pandas as pd
import os
import requests

from urllib.parse import urlparse
from datetime import datetime
from tkinter import Tk
from tkinter.filedialog import askopenfilename

Tk().withdraw()

csv_file = askopenfilename(
    title="Select CSV File",
    filetypes=[("CSV Files", "*.csv")]
)

if not csv_file:
    print("No file selected.")
    exit()

df = pd.read_csv(csv_file)


def generate_email(website):
    if website == "Not Available":
        return "Not Available"

    try:
        if not str(website).startswith(("http://", "https://")):
            website = "https://" + str(website)

        domain = urlparse(website).netloc
        domain = domain.replace("www.", "")

        return f"info@{domain}"

    except:
        return "Not Available"
def check_website(url):
    try:
        if url == "Not Available":
            return "Missing"

        url = str(url)

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            return "Active"
        else:
            return f"Status {response.status_code}"

    except:
        return "Invalid"
    
def calculate_lead_score(row):
    score = 0

    if row["Website"] != "Not Available":
        score += 40

    if row["LinkedIn"] != "Not Available":
        score += 30

    if row["CEO"] != "Not Available":
        score += 30

    return score
# Load CSV
df = pd.read_csv("data/companies.csv")

# Select required columns
leads = df[
    [
        "company",
        "website",
        "LinkedIn link",
        "city",
        "country",
        "industry",
        "CEO"
    ]
].copy()

leads.rename(columns={
    "company": "Company Name",
    "website": "Website",
    "LinkedIn link": "LinkedIn",
    "city": "City",
    "country": "Country",
    "industry": "Industry",
    "CEO": "CEO"
}, inplace=True)
leads["Location"] = leads["City"] + ", " + leads["Country"]
leads["Email Source"] = "Generated"

# Handle missing values
leads = leads.fillna("Not Available")

# Generate email
leads["Contact Email"] = leads["Website"].apply(generate_email)

print("Checking websites...")

sample_size = min(50, len(leads))

leads.loc[:sample_size-1, "Website Status"] = (
    leads.loc[:sample_size-1, "Website"]
    .apply(check_website)
)

leads["Website Status"] = leads["Website Status"].fillna("Not Checked")
leads["Lead Score"] = leads.apply(
    calculate_lead_score,
    axis=1
)

# Remove duplicates
before = len(leads)

leads = leads.drop_duplicates(
    subset=["Company Name", "Website"]
)

after = len(leads)
duplicates_removed = before - after

# Create output folder
os.makedirs("output", exist_ok=True)

leads["Processed Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
leads["Lead Source"] = "Company Dataset"

column_order = [
    "Company Name",
    "Website",
    "LinkedIn",
    "City",
    "Country",
    "Location",
    "Industry",
    "CEO",
    "Contact Email",
    "Email Source",
    "Website Status",
    "Lead Score",
    "Processed Date",
    "Lead Source"
]

leads = leads[column_order]

excel_file = "output/leads.xlsx"

if os.path.exists(excel_file):
    try:
        os.remove(excel_file)
    except PermissionError:
        print("Please close leads.xlsx and run again.")
        exit()
# Export Excel
leads.to_excel(
    "output/leads.xlsx",
    index=False
)

from datetime import datetime

active = (leads["Website Status"] == "Active").sum()
invalid = (leads["Website Status"] == "Invalid").sum()
not_checked = (leads["Website Status"] == "Not Checked").sum()

average_score = round(leads["Lead Score"].mean(), 2)

with open("output/report.txt", "w", encoding="utf-8") as report:
    report.write("LeadGen Pro Summary Report\n")
    report.write("=" * 50 + "\n\n")

    report.write(
        f"Execution Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    )

    report.write("DATASET INFORMATION\n")
    report.write("-" * 50 + "\n")
    report.write(f"Total Records Processed : {after}\n")
    report.write(f"Duplicate Records Removed : {duplicates_removed}\n\n")

    report.write("DATA CLEANING\n")
    report.write("-" * 50 + "\n")
    report.write("Missing Values Replaced With : Not Available\n")
    report.write("Duplicate Check Completed : Yes\n\n")

    report.write("WEBSITE VALIDATION\n")
    report.write("-" * 50 + "\n")
    report.write(f"Active Websites : {active}\n")
    report.write(f"Invalid Websites : {invalid}\n")
    report.write(f"Not Checked : {not_checked}\n\n")

    report.write("LEAD ANALYSIS\n")
    report.write("-" * 50 + "\n")
    report.write(f"Average Lead Score : {average_score}\n\n")

    report.write("OUTPUT FILES\n")
    report.write("-" * 50 + "\n")
    report.write("1. leads.xlsx\n")
    report.write("2. report.txt\n\n")

    report.write("STATUS : SUCCESS\n")


print(f"Records Before: {before}")
print(f"Records After: {after}")
print(f"Duplicates Removed: {duplicates_removed}")
print("\nExcel file created successfully!")