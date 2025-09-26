import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv('/home/serah/PY-ASSIGN/wk-7/assign/students/Students Social Media Addiction.csv')

#Load the dataset
df.head()
df.info()
df.describe()
df.isnull().sum()
print(df.groupby(['Gender', 'Age'])['Avg_Daily_Usage_Hours'].sum())
print(df.groupby(['Gender', 'Age'])['Avg_Daily_Usage_Hours'].mean())
print(df.tail())
print(df.groupby(['Most_Used_Platform'])['Avg_Daily_Usage_Hours'].sum())
      
platform_hours = df.groupby(['Most_Used_Platform'])['Addicted_Score'].sum()
platform_hours.plot(kind='bar',color= 'blue', edgecolor='black')

plt.xlabel('Most_Used_Platform')
plt.ylabel('Addicted_Score')
plt.title('Most Used Platform vs Addiction Score')
plt.show()

mental= df.groupby(['Most_Used_Platform'])['Mental_Health_Score'].mean()
mental.plot(kind='pie',startangle=90 )
plt.title('Effect of Most Used Platform on Mental Health')
plt.show()

addment = df.groupby(['Addicted_Score'])['Mental_Health_Score'].sum()
print(addment)
addment.plot()
plt.xlabel('Addiction Score')
plt.ylabel('Mental score')
plt.title('Addiction Score vs Mental Health Score')
plt.show()

plt.hist(df['Avg_Daily_Usage_Hours'], bins=10 , color='skyblue' , edgecolor='black')
plt.ylabel('Avg Daily Usage Hours')
plt.title('Avg hours spent on social media')
plt.show()




