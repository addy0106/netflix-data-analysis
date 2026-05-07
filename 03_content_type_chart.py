import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix_titles.csv")

sns.countplot(data=df, x="type")

plt.title("Netflix Content Type Distribution")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.tight_layout()

plt.savefig("content_type_distribution.png", dpi=300)
plt.show()