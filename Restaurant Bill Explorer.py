import seaborn as sns
import matplotlib.pylot as plt
import pandas as pd

df = pd.read_csv('tips dataset - Sheet1.csv')
df = df.dropna()
print(df.head())
print(df.info())

sns.barplot(x='day', y='total bill', hue='sex', data=df)
plt.title('Average Total Bill Per Day By Grader')
plt.xlabel('Day')
plt.ylabel('Average Bill ($)')
plt.show()

sns.countplot(x='day', hue='sex', data=df)
plt.title('Number Of Diners Per Day By Gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

sns.boxplot(x='day', y='total bill', data=df)
plt.title('Spread Of Total bill Per Day')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

sns.stripplot(x='day', hue='sex', data=df)
plt.title('Every Bill Amount Per Day (Strip Plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

sns.swarmplot(x='day', hue='sex', data=df)
plt.title('Every Bill Amount Per Day (Swarm Plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

sns.jointplot(x='total_bill', y='tip', data=df)
plt.suptitle('Total Bill vs Tip', y=1.02)
plt.show()

sns.pairplot(df[['total_bill', 'tip', 'size']])
plt.suptitle('Pair Plot - Bill, Tip and Party Size', y=1.02)
plt.show()

sns.pointplot(x='day', y='total_bill', hue='sex', data=df)
plt.title('Average Bill per Day By Gender')
plt.xlabel('Day')
plt.ylabel('Average Bill ($)')
plt.show()

sns.Implot(x='total_bill', y='tip', data=df)
plt.title('Total Bill vs Tip - Trend Line')
plt.show()
