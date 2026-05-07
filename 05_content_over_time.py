import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix_titles.csv")

# Remove missing date_added values
df = df.dropna(subset=["date_added"])

# Convert date_added to datetime
df["date_added"] = pd.to_datetime(df["date_added"].str.strip())

# Extract year added
df["year_added"] = df["date_added"].dt.year

# Count titles added per year
content_by_year = df["year_added"].value_counts().sort_index()

plt.figure(figsize=(10,6))

sns.lineplot(
    x=content_by_year.index,
    y=content_by_year.values,
    marker="o"
)

plt.title("Netflix Content Added Over Time")
plt.xlabel("Year Added")
plt.ylabel("Number of Titles Added")

plt.tight_layout()

plt.savefig("content_added_over_time.png", dpi=300)

plt.show()