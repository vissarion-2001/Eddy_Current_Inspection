import json
import numpy as np

# Opein the JSON file and load the data

with open("aluminum.json", "r") as f:
    data = json.load(f)

# Print the data to verify it has been loaded correctly

# print(data)

# printing the datatype of the data

# print(type(data))

# Printing the keys of the data

# print(data.keys())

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
    list_of_labels.append([data[key][list_of_kk[1]][list_of_kkk_mat], data[key][list_of_kk[1]][list_of_kkk_thick], data[key][list_of_kk[1]][list_of_kkk_loc]])

# Converting the Data to Numpy Arrays

X = np.array(list_of_data)
y = np.array(list_of_labels)

# Printing Shapes of the Analysis of the Projects

print("Shape of X:", X.shape)
print("Shape of y:", y.shape)

# Saving the Models

np.save("X.npy", X)
np.save("y.npy", y)