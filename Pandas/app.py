"""Practice DataFrame creation, filtering, and exporting tabular data."""

import pandas as pd

myData = {
    "name": ["Muzammil Ali", "Ali Raza", "Ali Khan"],
    "age": [20, 21, 22],
    "city": ["Karachi", "Lahore", "Islamabad"],
    "programme": ["AI", "Data Science", "Python"],
}
data_frame = pd.DataFrame(myData)
# ``cricketData.csv`` demonstrates loading a file relative to the working
# directory. Run this script from the project root, where the file is located.
cricket_data = pd.read_csv("Pandas/cricketData.csv")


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
students_df = pd.DataFrame(students)

subset_iloc = students_df.iloc[1:4, 0:4]
not_passed = students_df[students_df["is_passed"] == False]

result = students_df.loc[
    ((students_df["age"] > 20) & (students_df["age"] < 25))
    & (students_df["marks"] < 90),
    ["marks"],
]

students_df.loc[students_df["age"] < 30, "marks"] = 100

sales_data = pd.read_csv("Pandas/sales_dataset_10000.csv")
filtered_data = sales_data[
    (sales_data["Total_Sales"] > 0) & (sales_data["Total_Sales"] < 1000)
]

subset = filtered_data[["First_Name", "Last_Name", "Age", "Total_Sales"]]

subset.to_excel("Pandas/subsetExcel.xlsx", sheet_name="subsetExcel", index=False)
subset.to_json("Pandas/subsetJson.json", orient="records", date_format="iso")
# Exporting to Excel/JSON makes the transformed subset easy to inspect later.
print(subset)
