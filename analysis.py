import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_excel("dataset.xlsx.xlsx")
print(df.head())
print(df.info())
print(df.describe())

print("Mean values:")
print(df.mean(numeric_only=True))
print("Median values:")
print(df.median(numeric_only=True))
print("Count values:")
print(df.count())

print("Missing values:")
print(df.isnull().sum())


df.hist(figsize=(10,8))
plt.show()

sns.boxplot(data=df)
plt.show()


print("Mean:")
print(df.mean(numeric_only=True))

print("Median:")
print(df.median(numeric_only=True))

print("Count:")
print(df.count())