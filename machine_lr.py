from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
import numpy as np
import pandas as pd
import tensorflow as tf

# Importing the dataset

df_x = pd.read_csv("df_x.csv", header=None)
df_y = pd.read_csv("df_y.csv", header=None)
df = pd.read_csv("df.csv", header=None)

l_c = []
for i in range(len(df_y)):
    l_c.append(str(df_y.iloc[i,0])+ "-" + str(df_y.iloc[i,1])+"-"+df_y.iloc[i,2])

df_y["full"] = l_c

print(df_y.head())

X = df_x.iloc[:, :].values
y = df_y.iloc[:, -1].values.reshape(-1,1)

# Prining the Shapes of the initial Datasets

print(X.shape)
print(y.shape)

# One Hot Encoding of the Labels of the Problem and goes beyond this Analysis of the Project

enc = OneHotEncoder()
yt = enc.fit_transform(y)

# Transformed object to array

yt = yt.toarray()

print(yt.shape) # yt.shape[1] are the total categories of the analysis project

# Train Test of the Model

xtrain, xtest, ytrain, ytest = train_test_split(X, yt, test_size=0.2)

# Standarization of Data

sc = StandardScaler()

xtrain_sc = sc.fit_transform(xtrain)
xtest_sc = sc.transform(xtest)

# Neural Network Construction 

model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(yt.shape[1])]
)

# Compiling of the Model 

model.compile (
    optimizer='adam',
    loss=tf.keras.losses.CategoricalCrossentropy(from_logits=True),
    metrics=['accuracy']
)

# Training the Model

model.fit(xtrain_sc, ytrain, epochs=100, validation_data=(xtest_sc, ytest))






