import pandas as pd

data = pd.read_csv("C:\\Users\\Galej\\Desktop\\JetLearn work\\datascience\\CLASSWORK5\\LESSON 2 Pandas\\titanic.csv")


print(data.columns)
print(data.shape)
print(data.info())

print(data[data["Age"] > 25])

print(data[(data["Age"] > 25) & (data["Sex"] == "female")])