import nfl_data_py as nfl
import pandas as pd

years = [2022, 2023, 2024]
pbp = nfl.import_pbp_data(years)

# sanity checks
print("Shape:", pbp.shape)
print(pbp["posteam"].value_counts().head())

# save to CSV
pbp.to_csv("all_nfl_pbp_2022_2024.csv", index=False)
