
import numpy as np
import pandas as pd

URL = "https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/others/earthquakes-9b3d.csv"
df = pd.read_csv(URL)  
print(f"Loaded {df.shape[0]} earthquakes x {df.shape[1]} columns")

print("\nPART 1: Empty cells")
print("\nPART 2: Depth")
depth = df["depth"].values
print("\nPART 3: Trend")
per_year = df.groupby("year").size()
years, counts = per_year.index.values, per_year.values
peak_year = per_year.idxmax()
print(f"Busiest year: {peak_year} with {per_year.max()} quakes")

print("\nPART 4: Headlines")
strongest = df.loc[df["mag"].idxmax()]  