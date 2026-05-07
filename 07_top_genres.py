import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix_titles.csv")

# Split genres
df["listed_in"] = df["listed_in"].str.split(", ")

# Convert lists into rows
df = df.explode("listed_in")

# Top genres
top_genres = df["listed_in"].value_counts().head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()

plt.savefig("top_genres.png", dpi=300)

plt.show()