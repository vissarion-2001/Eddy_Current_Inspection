from sklearn.preprocessing import OneHotEncoder

enc = OneHotEncoder()
enc.fit([["female"],
         ["male"],
         ["me"]])

y = enc.transform([["male"],["male"]]).toarray()
print(y)