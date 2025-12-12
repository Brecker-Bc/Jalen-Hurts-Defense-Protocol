import nfl_data_py as nfl
import pandas as pd

# load 2022–2024 play-by-play
years = [2022, 2023, 2024]
df = nfl.import_pbp_data(years)

# keep Eagles offense only
df = df[df["posteam"] == "PHI"]

# optionally save to CSV
df.to_csv("eagles_pbp_raw.csv", index=False)

print("Loaded Eagles play-by-play:", df.shape)
print(df.head())
