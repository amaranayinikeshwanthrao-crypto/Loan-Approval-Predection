import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score


# ============================================
# 1. LOAD DATASET
# ============================================

DATA_PATH = "data/loan_data.csv"

df = pd.read_csv(DATA_PATH)

print("\nDataset loaded successfully!")

print("Shape:", df.shape)


# ============================================
# 2. SEPARATE FEATURES AND TARGET
# ============================================

X = df.drop(
    "Loan_Status",
    axis=1
)

y = df["Loan_Status"].map({
    "Y": 1,
    "N": 0
})


# ============================================
# 3. COLUMN TYPES
# ============================================

categorical_columns = [
    "Gender",
    "Married",
    "Dependents",
    "Education",
    "Self_Employed",
    "Property_Area"
]


numerical_columns = [
    "ApplicantIncome",
    "CoapplicantIncome",
    "LoanAmount",
    "Loan_Amount_Term",
    "Credit_History"
]


# ============================================
# 4. PREPROCESSING
# ============================================

numerical_pipeline = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(
                strategy="median"
            )
        )
    ]
)


categorical_pipeline = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(
                strategy="most_frequent"
            )
        ),
        (
            "encoder",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )
    ]
)


preprocessor = ColumnTransformer(
    transformers=[
        (
            "numerical",
            numerical_pipeline,
            numerical_columns
        ),
        (
            "categorical",
            categorical_pipeline,
            categorical_columns
        )
    ]
)


# ============================================
# 5. TRAIN / TEST SPLIT
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# ============================================
# 6. MACHINE LEARNING MODELS
# ============================================

models = {

    "Logistic Regression":
        LogisticRegression(
            max_iter=1000
        ),

    "Decision Tree":
        DecisionTreeClassifier(
            max_depth=5,
            random_state=42
        ),

    "Random Forest":
        RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            random_state=42
        )
}


# ============================================
# 7. TRAIN MODELS
# ============================================

best_pipeline = None
best_model_name = None
best_accuracy = 0


print("\n========== MODEL TRAINING ==========")


for name, model in models.items():

    print("\nTraining:", name)

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor
            ),
            (
                "model",
                model
            )
        ]
    )


    # Train model
    pipeline.fit(
        X_train,
        y_train
    )


    # Make predictions
    predictions = pipeline.predict(
        X_test
    )


    # Calculate accuracy
    accuracy = accuracy_score(
        y_test,
        predictions
    )


    print(
        "Accuracy:",
        f"{accuracy * 100:.2f}%"
    )


    # Find best model
    if accuracy > best_accuracy:

        best_accuracy = accuracy

        best_pipeline = pipeline

        best_model_name = name


# ============================================
# 8. SAVE BEST MODEL
# ============================================

os.makedirs(
    "model",
    exist_ok=True
)


model_path = "model/loan_model.pkl"


joblib.dump(
    best_pipeline,
    model_path
)


# ============================================
# 9. FINAL OUTPUT
# ============================================

print("\n================================")
print("Training completed successfully!")
print("================================")

print(
    "Best Model:",
    best_model_name
)

print(
    "Best Accuracy:",
    f"{best_accuracy * 100:.2f}%"
)

print(
    "Model saved at:",
    model_path
)