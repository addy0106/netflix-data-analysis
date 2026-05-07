import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix_titles.csv")

# Remove missing ratings
df = df.dropna(subset=["rating"])

# Top ratings
top_ratings = df["rating"].value_counts().head(10)

plt.figure(figsize=(10,6))

sns.barplot(
    x=top_ratings.index,
    y=top_ratings.values
)

plt.title("Top Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("ratings_distribution.png", dpi=300)

plt.show()