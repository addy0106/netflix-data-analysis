import pandas as pd

df = pd.read_csv("netflix_titles.csv")

print("Before Cleaning:")
print(df.isnull().sum())

# Fill missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')

# Remove rows with missing date_added
df = df.dropna(subset=['date_added'])

print("\nAfter Cleaning:")
print(df.isnull().sum())

print("\nDataset Shape:")
print(df.shape)