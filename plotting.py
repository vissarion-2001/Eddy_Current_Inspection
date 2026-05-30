import json
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df_x = pd.read_csv("df_x.csv", header=None)
df_y = pd.read_csv("df_y.csv", header=None)
df = pd.read_csv("df.csv", header=None)

print(df_x.head())
print(df_y.head())
print(df.head())

print(df_x.info())
print(df_y.info())
print(df.info())

fig1, ax1 = plt.subplots(figsize=(10, 5))
for i in range(1, 2):
    ax1.plot(np.arange(0, df_x.shape[1]), df_x.iloc[i, :].values)  # Plot the first column of the DataFrame

ax1.legend([f"Thick {df_y.iloc[i, 0]} - Lift-off {df_y.iloc[i, 1]} - Loc {df_y.iloc[i, 2]}" for i in range(40, 60)], loc="upper right", fontsize="small")
ax1.set_title("Amplitude vs Sampling Points")
ax1.set_xlabel("Sampling Point")
ax1.set_ylabel("Amplitude")
ax1.spines["top"].set_linewidth(10)
ax1.spines["right"].set_linewidth(10)
ax1.spines["bottom"].set_linewidth(10)
ax1.spines["left"].set_linewidth(10)
plt.show()
