import os
import numpy as np
import pandas as pd

np.random.seed(42)

number_of_rows = 1000

data = {
    "Gender": np.random.choice(
        ["Male", "Female"],
        number_of_rows
    ),

    "Married": np.random.choice(
        ["Yes", "No"],
        number_of_rows
    ),

    "Dependents": np.random.choice(
        ["0", "1", "2", "3+"],
        number_of_rows
    ),

    "Education": np.random.choice(
        ["Graduate", "Not Graduate"],
        number_of_rows
    ),

    "Self_Employed": np.random.choice(
        ["Yes", "No"],
        number_of_rows
    ),

    "ApplicantIncome": np.random.randint(
        1500, 15000, number_of_rows
    ),

    "CoapplicantIncome": np.random.randint(
        0, 8000, number_of_rows
    ),

    "LoanAmount": np.random.randint(
        50, 500, number_of_rows
    ),

    "Loan_Amount_Term": np.random.choice(
        [120, 180, 240, 300, 360, 480],
        number_of_rows
    ),

    "Credit_History": np.random.choice(
        [0, 1],
        number_of_rows,
        p=[0.2, 0.8]
    ),

    "Property_Area": np.random.choice(
        ["Urban", "Semiurban", "Rural"],
        number_of_rows
    )
}

df = pd.DataFrame(data)

loan_status = []

for _, row in df.iterrows():

    score = 0

    if row["Credit_History"] == 1:
        score += 4
    else:
        score -= 3

    total_income = (
        row["ApplicantIncome"]
        + row["CoapplicantIncome"]
    )

    if total_income >= 7000:
        score += 2

    elif total_income >= 4000:
        score += 1

    if row["Education"] == "Graduate":
        score += 1

    if row["Property_Area"] == "Semiurban":
        score += 1

    if row["LoanAmount"] <= 250:
        score += 1

    if score >= 3:
        loan_status.append("Y")
    else:
        loan_status.append("N")

df["Loan_Status"] = loan_status

missing_columns = [
    "Gender",
    "Married",
    "Self_Employed",
    "Credit_History"
]

for column in missing_columns:

    indexes = np.random.choice(
        df.index,
        size=20,
        replace=False
    )

    df.loc[indexes, column] = np.nan

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/loan_data.csv",
    index=False
)

print("================================")
print("Dataset created successfully!")
print("================================")
print("Rows:", len(df))
print("File: data/loan_data.csv")