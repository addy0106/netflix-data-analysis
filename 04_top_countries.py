import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix_titles.csv")

# Remove missing countries
df = df.dropna(subset=["country"])

# Split countries and explode into rows
df["country"] = df["country"].str.split(", ")
df = df.explode("country")

# Top 10 countries
top_countries = df["country"].value_counts().head(10)

# Plot
plt.figure(figsize=(10,6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig("top_countries.png", dpi=300)

plt.show()