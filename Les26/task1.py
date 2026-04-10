import pandas as pd
import matplotlib.pyplot as plt
file_name = 'hands.csv'
df = pd.read_csv(file_name, skiprows=2, names=['time', 'distance'])
df['distance'] = pd.to_numeric(df['distance'])
df.dropna(inplace=True)
print(df.describe())
plt.figure(figsize=(10,5))
plt.plot(df['time'], df['distance'])
plt.title('Измерения сонара')
plt.xlabel('Время (с)')
plt.ylabel('Расстояние (см)')
plt.grid(True)
plt.show()

plt.figure(figsize=(10,4))
plt.hist(df['distance'], bins=100)
plt.title('растояние от времени')
plt.xlabel('время')
plt.ylabel('расстояние')
plt.grid(True, alpha=0.5)
plt.show()