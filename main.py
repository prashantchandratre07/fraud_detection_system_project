import pandas as pd

# Load Dataset
df = pd.read_csv("data\creditcard_dataset\creditcard.csv")

#show first rows
print(df.head())

#Dataset shape
print("Rows and column:", df.shape)

# Column names
print(df.columns)