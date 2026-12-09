import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('Spreadsheet Proj.csv')
df = df.dropna()

print("First 5 rows")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()
print("Species:", df['species'].unique())
print("Islands:", df['island'].unique())

sns.histplot(data=df, x='body_mass_g', bins=20, color='steelblue')
plt.title('Distribution Of Penguin Body Mass')
plt.xlabel('Body Mass (grams)')
plt.ylabel('Count')
plt.show()

sns.kdeplot(data=df, x='flipper_length_mm', hue='species', fill=True)
plt.title('Flipper length shape by Species (RIDE)')
plt.xlabel('Flipper length (mm)')
plt.show()

sns.histplot(data=df, x='flipper_length_mm', kde=True, color='coral')
plt.title('Flipper Length - Histogram with KDE Curve')
plt.xlabel('Flipper length (mm)')
plt.ylabel('Count')
plt.show()

sns.scatterplot(data=df, x='flipper_length_mm', y='body_mass_g', hue='species')
plt.title('Flipper Length vs Body Mass By Species')
plt.xlabel('Flipper Length (mm)')
plt.ylabel('Body mass (gram)')
plt.show()

corr = df.corr(numeric_only=True)
print("Correlation table:")
print(corr)
print()

sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap - Penguin Measurements')
plt.show()
