import requests
import pandas as pd
from pathlib import Path

url = "https://disease.sh/v3/covid-19/countries"

response = requests.get(url)
data = response.json()

df = pd.json_normalize(data)

columns = ["country", "continent", "cases", "deaths",
           "recovered", "tests", "population", "active"]

df = df[columns]
df = df.dropna(subset=["cases", "continent"])

folder = Path("DATA")
folder.mkdir(exist_ok=True)

df.to_csv(folder / "raw.csv", index=False)

print(df.head())
print("Data saved successfully!")