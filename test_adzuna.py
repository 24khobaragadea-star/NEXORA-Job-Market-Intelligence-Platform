
import os
import requests
from dotenv import load_dotenv
import json

# Read our API credentials from the .env file
load_dotenv()

app_id = os.getenv("ADZUNA_APP_ID")
app_key = os.getenv("ADZUNA_APP_KEY")

# Check whether credentials are available
if not app_id or not app_key:
    print("API credentials not found. Check your .env file.")
    exit()

# Adzuna API address for India
url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

# Information we want to send to Adzuna
params = {
    "app_id": app_id,
    "app_key": app_key,
    "what": "Data Analyst",
    "results_per_page": 5,
    "content-type": "application/json"
}

# Send the request
response = requests.get(url, params=params, timeout=30)

# Check whether the request was successful
response.raise_for_status()

# Convert the response into Python data
data = response.json()
# Save the original job data
with open("data/raw/adzuna_jobs.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)

print("Job data saved successfully!")

# Display the results
print("\nTotal matching jobs:", data.get("count", 0))

for job in data.get("results", []):
    print("\n--------------------------")
    print("Job:", job.get("title"))
    print("Company:", job.get("company", {}).get("display_name"))
    print("Location:", job.get("location", {}).get("display_name"))
    print("Salary:", job.get("salary_min"), "-", job.get("salary_max"))
    print("Description:", job.get("description"))
