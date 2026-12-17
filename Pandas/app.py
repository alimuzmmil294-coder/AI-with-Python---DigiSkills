import pandas as pd

myData = {
    "name": ["Muzammil Ali", "Ali Raza", "Ali Khan"],
    "age": [20, 21, 22],
    "city": ["Karachi", "Lahore", "Islamabad"],
    "programme": ["AI", "Data Science", "Python"],
}
dataFrame = pd.DataFrame(myData)
# print(dataFrame)
cData = pd.read_csv("cricketData.csv")
# print(cData)
# print(cData.info())
# print(cData.shape)
# print(cData.dtypes)
# print(cData.head())
# print(cData.describe())


students = {
    "name": [
        "Muzammil Ali",
        "Ali Raza",
        "Ahmed Khan",
        "Usman Malik",
        "Hassan Ahmed",
        "Bilal Hussain",
        "Hamza Shah",
        "Zain Abbas",
        "Saad Ahmed",
        "Abdullah Khan",
    ],
    "age": [20, 21, 22, 19, 23, 20, 21, 22, 19, 24],
    "city": [
        "Peshawar",
        "Lahore",
        "Karachi",
        "Islamabad",
        "Quetta",
        "Peshawar",
        "Multan",
        "Lahore",
        "Karachi",
        "Islamabad",
    ],
    "programme": [
        "Artificial Intelligence",
        "Data Science",
        "Python",
        "Machine Learning",
        "Web Development",
        "Artificial Intelligence",
        "Data Science",
        "Python",
        "Machine Learning",
        "Web Development",
    ],
    "marks": [85, 92, 78, 88, 95, 81, 89, 76, 91, 84],
    "grade": ["A", "A+", "B", "A", "A+", "B", "A", "B", "A+", "A"],
    "is_passed": [True, True, True, True, True, False, True, True, True, True],
}
pdDict = pd.DataFrame(students)

subset_iloc = pdDict.iloc[1:4, 0:4]
highMarks = pdDict[pdDict["is_passed"] == False]
# print("\n High marks achiver are: \n", highMarks)

result = pdDict.loc[
    ((pdDict["age"] > 20) & (pdDict["age"] < 25)) & (pdDict["marks"] < 90),
    ["marks"],
]

change = pdDict.loc[pdDict["age"] < 30, "marks"] = 100
# print(change)
# print(pdDict)

# print(result)
# print(pdDict)
# print(pdDict.loc[0:9, ["name", "age"]])
# print(subset_iloc)

salesData = pd.read_csv("sales_dataset_10000.csv")
# pd.set_option("display.max_rows", None)
filteredData = salesData[
    (salesData["Total_Sales"] > 0) & (salesData["Total_Sales"] < 1000)
]

subset = filteredData[["First_Name", "Last_Name", "Age", "Total_Sales"]]

subset.to_excel("subsetExcel.xlsx", sheet_name="subsetExcel")
subset.to_json("subsetJson.json", orient="records", date_format="iso")
# print(salesData)
print(subset)


# print(len(filteredData))
