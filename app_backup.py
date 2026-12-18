from flask import Flask, request
import joblib

app = Flask(__name__)

# Load ML Model
model = joblib.load("models/spam_model.pkl")


# -----------------------------
# SCAM INTENT DETECTION
# -----------------------------
def detect_intent(sms, prediction):

    sms = sms.lower()
    prediction = str(prediction).lower()

    if prediction == "ham":
        return "No Scam Intent (Legitimate SMS)"

    elif "otp" in sms or "one time password" in sms:
        return "OTP Scam"

    elif "bank" in sms or "account" in sms:
        return "Bank Scam"

    elif "job" in sms or "salary" in sms or "work from home" in sms:
        return "Job Scam"

    elif "loan" in sms or "credit" in sms:
        return "Loan Scam"

    elif "delivery" in sms or "parcel" in sms or "courier" in sms:
        return "Delivery Scam"

    elif "upi" in sms or "payment" in sms:
        return "UPI/Payment Scam"

    else:
        return "Unknown Scam"


# -----------------------------
# RISK ANALYSIS
# -----------------------------
def analyze_scam(sms):

    sms = sms.lower()

    risk_score = 0
    reasons = []

    urgent_words = [
        "urgent",
        "immediately",
        "blocked",
        "suspended",
        "expire"
    ]

    for word in urgent_words:
        if word in sms:
            risk_score += 15
            reasons.append(
                "Urgent or threatening language detected."
            )
            break

    if "otp" in sms:
        risk_score += 25
        reasons.append(
            "Message mentions OTP."
        )

    if any(word in sms for word in ["http", "www.", "click", "link"]):
        risk_score += 25
        reasons.append(
            "Suspicious link/click request detected."
        )

    if any(word in sms for word in ["payment", "money", "fee", "prize"]):
        risk_score += 15
        reasons.append(
            "Money or payment-related content detected."
        )

    risk_score = min(risk_score, 100)

    if risk_score >= 70:
        risk = "HIGH"

    elif risk_score >= 40:
        risk = "MEDIUM"

    else:
        risk = "LOW"

    return risk_score, risk, reasons


# -----------------------------
# MAIN HOME ROUTE
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        sms = request.form.get("sms", "").strip()

        if not sms:
            result = "<p>Please enter an SMS message.</p>"

        else:

            # ML Prediction
            prediction = model.predict([sms])[0]
            prediction = str(prediction)

            # Scam Intent
            intent = detect_intent(sms, prediction)

            # Risk Analysis
            score, risk, reasons = analyze_scam(sms)

            # Safety Advice
            if risk == "HIGH":

                advice = (
                    "Do not click links or share OTP, passwords, "
                    "or banking details. Verify through official channels."
                )

            elif risk == "MEDIUM":

                advice = (
                    "Be careful. Verify the sender and avoid "
                    "sharing personal information."
                )

            else:

                advice = (
                    "No strong risk indicators detected. "
                    "Still verify the sender before taking action."
                )

            # Detection Reasons
            reasons_html = "<br>".join(
                ["• " + reason for reason in reasons]
            )

            if not reasons_html:
                reasons_html = "No suspicious indicators detected."

            # Result UI
            result = f"""
            <div class="result">

                <h2>🔍 Analysis Result</h2>

                <div class="info">
                    <b>Prediction:</b>
                    <span>{prediction}</span>
                </div>

                <div class="info">
                    <b>Scam Intent:</b>
                    <span>{intent}</span>
                </div>

                <div class="info">
                    <b>Risk Score:</b>
                    <span>{score}/100</span>
                </div>

                <div class="info">
                    <b>Risk Level:</b>
                    <span class="risk-{risk.lower()}">{risk}</span>
                </div>

                <div class="reasons">
                    <h3>⚠️ Detection Reasons</h3>
                    <p>{reasons_html}</p>
                </div>

                <div class="advice">
                    <h3>🛡️ Safety Advice</h3>
                    <p>{advice}</p>
                </div>

            </div>
            """

    return f"""
<!DOCTYPE html>
<html>

<head>

    <title>SMS Scam Detection AI</title>

    <style>

        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            min-height: 100vh;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #e0f2fe, #f8fafc);
            color: #1e293b;
            padding: 40px 20px;
        }}

        .container {{
            max-width: 850px;
            margin: auto;
        }}

        .header {{
            text-align: center;
            margin-bottom: 30px;
        }}

        .logo {{
            font-size: 45px;
        }}

        h1 {{
            margin: 10px 0;
            color: #1e3a8a;
            font-size: 36px;
        }}

        .subtitle {{
            color: #64748b;
            font-size: 17px;
        }}

        .card {{
            background: white;
            padding: 30px;
            border-radius: 18px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.10);
        }}

        label {{
            display: block;
            font-weight: bold;
            margin-bottom: 10px;
            color: #334155;
        }}

        textarea {{
            width: 100%;
            height: 160px;
            padding: 16px;
            border: 2px solid #cbd5e1;
            border-radius: 12px;
            font-size: 16px;
            resize: vertical;
        }}

        textarea:focus {{
            outline: none;
            border-color: #2563eb;
        }}

        button {{
            width: 100%;
            margin-top: 18px;
            padding: 15px;
            border: none;
            border-radius: 12px;
            background: #2563eb;
            color: white;
            font-size: 17px;
            font-weight: bold;
            cursor: pointer;
        }}

        button:hover {{
            background: #1d4ed8;
        }}

        .result {{
            margin-top: 30px;
            background: white;
            padding: 30px;
            border-radius: 18px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.10);
        }}

        .result h2 {{
            color: #1e3a8a;
            margin-top: 0;
        }}

        .info {{
            display: flex;
            justify-content: space-between;
            padding: 14px;
            margin: 8px 0;
            background: #f8fafc;
            border-radius: 10px;
        }}

        .risk-high {{
            color: #dc2626;
            font-weight: bold;
        }}

        .risk-medium {{
            color: #ea580c;
            font-weight: bold;
        }}

        .risk-low {{
            color: #16a34a;
            font-weight: bold;
        }}

        .reasons {{
            margin-top: 20px;
            padding: 18px;
            background: #fff7ed;
            border-left: 5px solid #f97316;
            border-radius: 10px;
        }}

        .reasons h3 {{
            margin-top: 0;
            color: #c2410c;
        }}

        .advice {{
            margin-top: 20px;
            padding: 18px;
            background: #fee2e2;
            border-left: 5px solid #dc2626;
            border-radius: 10px;
        }}

        .advice h3 {{
            margin-top: 0;
            color: #b91c1c;
        }}

        .footer {{
            text-align: center;
            margin-top: 25px;
            color: #64748b;
            font-size: 13px;
        }}

        @media (max-width: 600px) {{

            body {{
                padding: 25px 12px;
            }}

            h1 {{
                font-size: 28px;
            }}

            .card,
            .result {{
                padding: 20px;
            }}

            .info {{
                flex-direction: column;
                gap: 5px;
            }}

        }}

    </style>

</head>

<body>

<div class="container">

    <div class="header">

        <div class="logo">🛡️</div>

        <h1>SMS Scam Detection AI</h1>

        <p class="subtitle">
            AI-powered SMS scam detection and risk analysis
        </p>

    </div>

    <div class="card">

        <form method="POST">

            <label>Enter SMS to Analyze</label>

            <textarea
                name="sms"
                placeholder="Paste SMS here..."
                required></textarea>

            <button type="submit">
                🔍 Analyze SMS
            </button>

        </form>

    </div>

    {result}

    <div class="footer">
        AI-Based SMS Scam Detection System
    </div>

</div>

</body>

</html>
"""


if __name__ == "__main__":
    app.run(debug=True, port=5001)