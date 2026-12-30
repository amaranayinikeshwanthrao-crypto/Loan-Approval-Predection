const loanForm = document.getElementById("loanForm");

const predictButton =
    document.getElementById("predictButton");

const loading =
    document.getElementById("loading");

const result =
    document.getElementById("result");

const resultTitle =
    document.getElementById("resultTitle");

const resultMessage =
    document.getElementById("resultMessage");

const probability =
    document.getElementById("probability");


// ============================================
// BACKEND API URL
// ============================================

const API_URL =
    "http://127.0.0.1:5000/api/predict";


// ============================================
// FORM SUBMISSION
// ============================================

loanForm.addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();


        // Hide previous result

        result.classList.add("hidden");

        result.classList.remove(
            "approved",
            "rejected"
        );


        // Show loading

        loading.classList.remove(
            "hidden"
        );


        predictButton.disabled = true;

        predictButton.textContent =
            "Predicting...";


        // ====================================
        // GET USER INPUT
        // ====================================

        const data = {

            Gender:
                document.getElementById(
                    "gender"
                ).value,

            Married:
                document.getElementById(
                    "married"
                ).value,

            Dependents:
                document.getElementById(
                    "dependents"
                ).value,

            Education:
                document.getElementById(
                    "education"
                ).value,

            Self_Employed:
                document.getElementById(
                    "selfEmployed"
                ).value,

            ApplicantIncome:
                Number(
                    document.getElementById(
                        "applicantIncome"
                    ).value
                ),

            CoapplicantIncome:
                Number(
                    document.getElementById(
                        "coapplicantIncome"
                    ).value
                ),

            LoanAmount:
                Number(
                    document.getElementById(
                        "loanAmount"
                    ).value
                ),

            Loan_Amount_Term:
                Number(
                    document.getElementById(
                        "loanTerm"
                    ).value
                ),

            Credit_History:
                Number(
                    document.getElementById(
                        "creditHistory"
                    ).value
                ),

            Property_Area:
                document.getElementById(
                    "propertyArea"
                ).value
        };


        try {

            // =================================
            // SEND DATA TO FLASK
            // =================================

            const response = await fetch(
                API_URL,
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body:
                        JSON.stringify(data)
                }
            );


            // Convert response to JSON

            const resultData =
                await response.json();


            // Check server response

            if (!response.ok) {

                throw new Error(
                    resultData.message ||
                    "Server error"
                );
            }


            // =================================
            // DISPLAY RESULT
            // =================================

            if (resultData.success) {

                result.classList.remove(
                    "hidden"
                );


                if (
                    resultData.prediction
                    === "Approved"
                ) {

                    result.classList.add(
                        "approved"
                    );

                    resultTitle.textContent =
                        "✅ Loan Approved";

                    resultMessage.textContent =
                        "The machine learning model predicts that the loan is likely to be approved.";

                } else {

                    result.classList.add(
                        "rejected"
                    );

                    resultTitle.textContent =
                        "❌ Loan Rejected";

                    resultMessage.textContent =
                        "The machine learning model predicts that the loan is likely to be rejected.";
                }


                // Display probability

                if (
                    resultData.approval_probability
                    !== null
                ) {

                    probability.textContent =
                        `Approval Probability: ${resultData.approval_probability}%`;

                } else {

                    probability.textContent =
                        "";
                }


            } else {

                throw new Error(
                    resultData.message ||
                    "Prediction failed"
                );
            }


        } catch (error) {

            console.error(
                "Error:",
                error
            );


            result.classList.remove(
                "hidden"
            );

            result.classList.add(
                "rejected"
            );


            resultTitle.textContent =
                "⚠️ Error";

            resultMessage.textContent =
                error.message ||
                "Unable to connect to backend.";

            probability.textContent =
                "Please make sure the Flask server is running.";

        }


        // =================================
        // RESET BUTTON
        // =================================

        loading.classList.add(
            "hidden"
        );

        predictButton.disabled = false;

        predictButton.textContent =
            "Predict Loan Approval";

    }
);