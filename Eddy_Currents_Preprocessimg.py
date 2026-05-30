import json
import numpy as np
import pandas as pd

# Opein the JSON file and load the data

with open("aluminum.json", "r") as f:
    data = json.load(f)

# Print the data to verify it has been loaded correctly

print(data)

# printing the datatype of the data

print(type(data))

# Printing the keys of the data

print(data.keys())

# List of the Keys

lst_k = list(data.keys())
list_of_kk = list(data[lst_k[0]].keys())
list_of_kkk = list(data[lst_k[0]][list_of_kk[1]].keys())

list_of_kkk_mat = list_of_kkk[1]
list_of_kkk_thick = list_of_kkk[2]
list_of_kkk_loc = list_of_kkk[4]


list_of_data = []
list_of_labels = []

for key in lst_k:
    list_of_data.append(data[key][list_of_kk[0]])
    list_of_labels.append([int(data[key][list_of_kk[1]][list_of_kkk_mat]), int(data[key][list_of_kk[1]][list_of_kkk_thick]), data[key][list_of_kk[1]][list_of_kkk_loc]])


print(list_of_data)

df_x = pd.DataFrame(list_of_data)
df_y = pd.DataFrame(list_of_labels)
df = pd.concat([df_x,df_y], axis=1)

print(df.head())
print(df.info())

df_x.to_csv("df_x.csv", index=False, header=None)
df_y.to_csv("df_y.csv", index=False, header=None)
df.to_csv("df.csv", index=False, header=None)
