from flask import Flask, request, jsonify
from flask_cors import CORS

import pandas as pd
import joblib
import os


# ============================================
# CREATE FLASK APP
# ============================================

app = Flask(__name__)

CORS(app)


# ============================================
# LOAD MACHINE LEARNING MODEL
# ============================================

MODEL_PATH = os.path.join(
    "model",
    "loan_model.pkl"
)


if not os.path.exists(MODEL_PATH):

    raise FileNotFoundError(
        "Model not found. "
        "Please run train_model.py first."
    )


model = joblib.load(
    MODEL_PATH
)


# ============================================
# HOME ROUTE
# ============================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Loan Approval Prediction API is running",
        "status": "success"
    })


# ============================================
# HEALTH CHECK
# ============================================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy",
        "message": "Backend is working"
    })


# ============================================
# LOAN PREDICTION
# ============================================

@app.route(
    "/api/predict",
    methods=["POST"]
)
def predict():

    try:

        # Get JSON from frontend
        data = request.get_json()


        # Check data
        if not data:

            return jsonify({
                "success": False,
                "message": "No data received"
            }), 400


        # Required fields
        required_fields = [
            "Gender",
            "Married",
            "Dependents",
            "Education",
            "Self_Employed",
            "ApplicantIncome",
            "CoapplicantIncome",
            "LoanAmount",
            "Loan_Amount_Term",
            "Credit_History",
            "Property_Area"
        ]


        # Check missing fields
        missing_fields = [
            field
            for field in required_fields
            if field not in data
        ]


        if missing_fields:

            return jsonify({
                "success": False,
                "message": "Missing fields",
                "fields": missing_fields
            }), 400


        # ====================================
        # CREATE INPUT DATAFRAME
        # ====================================

        input_data = pd.DataFrame([
            {
                "Gender":
                    data["Gender"],

                "Married":
                    data["Married"],

                "Dependents":
                    data["Dependents"],

                "Education":
                    data["Education"],

                "Self_Employed":
                    data["Self_Employed"],

                "ApplicantIncome":
                    float(
                        data["ApplicantIncome"]
                    ),

                "CoapplicantIncome":
                    float(
                        data["CoapplicantIncome"]
                    ),

                "LoanAmount":
                    float(
                        data["LoanAmount"]
                    ),

                "Loan_Amount_Term":
                    int(
                        data["Loan_Amount_Term"]
                    ),

                "Credit_History":
                    int(
                        data["Credit_History"]
                    ),

                "Property_Area":
                    data["Property_Area"]
            }
        ])


        # ====================================
        # MAKE PREDICTION
        # ====================================

        prediction = model.predict(
            input_data
        )


        prediction_value = int(
            prediction[0]
        )


        # ====================================
        # APPROVAL PROBABILITY
        # ====================================

        probability = None


        if hasattr(
            model,
            "predict_proba"
        ):

            probabilities = (
                model.predict_proba(
                    input_data
                )
            )

            probability = float(
                probabilities[0][1] * 100
            )


        # ====================================
        # RESULT
        # ====================================

        if prediction_value == 1:

            result = "Approved"

        else:

            result = "Rejected"


        # ====================================
        # SEND RESPONSE
        # ====================================

        return jsonify({

            "success": True,

            "prediction": result,

            "prediction_code":
                prediction_value,

            "approval_probability":
                round(
                    probability,
                    2
                )
                if probability is not None
                else None
        })


    except Exception as error:

        print(
            "Prediction error:",
            error
        )

        return jsonify({

            "success": False,

            "message":
                "Prediction failed",

            "error":
                str(error)

        }), 500


# ============================================
# START SERVER
# ============================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )