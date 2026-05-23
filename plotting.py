import json
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

X = np.load("X.npy")
y = np.load("y.npy")

dataset = np.hstack([X, y])

# print the shape of the full Dataset
print("Shape of the full dataset:", dataset.shape)

# Constructing a pandas Dataframe

df = pd.DataFrame(dataset)

# printing the dataset

# print(df.head())

# Describe the Dataset
# print(df.info())

def str_to_float(x):
    try:
        return int(x)
    except ValueError:
        return np.nan


for i in range(df.shape[1] - 3):
    df.iloc[:, i] = df.iloc[:, i].apply(str_to_float)

# Plotting Various Time Series

# print(np.arange(0, df.shape[1] - 3))
# print(df.iloc[0, :-3].values)

fig1, ax1 = plt.subplots(figsize=(10, 5))
for i in range(40, 60):
    ax1.plot(np.arange(0, df.shape[1] - 3), df.iloc[i, :-3].values)  # Plot the first column of the DataFrame

ax1.legend([f"Thick {df.iloc[i, -3]} - Lift-off {df.iloc[i, -2]} - Loc {df.iloc[i, -1]}" for i in range(40, 60)], loc="upper right", fontsize="small")
ax1.set_title("")
ax1.set_xlabel("Sampling Point")
ax1.set_ylabel("Amplitude")
ax1.spines["top"].set_linewidth(10)
ax1.spines["right"].set_linewidth(10)
ax1.spines["bottom"].set_linewidth(10)
ax1.spines["left"].set_linewidth(10)
plt.show()
