import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.pyplot import figure

path = "putty.csv"
data = pd.read_csv(path, skiprows=1,names=["time","distance"])
print(data.describe())
plt,figure(figsize=(10,5))
plt.plot(data["time"],data["distance"])
plt.title("conar")
plt.xlabel("time(c)")
plt.xlabel("rastounie(cm)")
plt.grid(True)
plt.show()