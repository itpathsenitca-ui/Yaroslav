
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import figure

path = "denis.csv"
df = pd.read_csv(path, skiprows=2,names=["time","distance"])
df ["distance"]= pd.to_numeric(df["distance"])
print(df.describe())
plt,figure(figsize=(10,5))
plt.plot(df["time"],df["distance"])
plt.title("conar")
plt.xlabel("time(c)")
plt.xlabel("rastounie(cm)")
plt.grid(True)
plt.show()