import pandas as pd

myData = {
    "name": ["Muzammil Ali", "Ali Raza", "Ali Khan"],
    "age": [20, 21, 22],
    "city": ["Karachi", "Lahore", "Islamabad"],
    "programme": ["AI", "Data Science", "Python"],
}
dataFrame = pd.DataFrame(myData)
print(dataFrame)
cData = pd.read_csv("cricketData.csv")
# print(cData)
# print(cData.info())
# print(cData.shape)
# print(cData.dtypes)
# print(cData.head())
# print(cData.describe())
