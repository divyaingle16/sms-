from flask import Flask, request
import joblib

app = Flask(__name__)

# Load trained ML model
model = joblib.load("models/spam_model.pkl")


# ---------------- SCAM INTENT ----------------

def detect_intent(sms):

    sms = sms.lower()

    if "otp" in sms or "one time password" in sms:
        return "OTP Scam"

    if "bank" in sms or "account" in sms:
        return "Bank Scam"

    if "job" in sms or "salary" in sms or "work from home" in sms:
        return "Job Scam"

    if "loan" in sms or "credit" in sms:
        return "Loan Scam"

    if "delivery" in sms or "parcel" in sms or "courier" in sms:
        return "Delivery Scam"

    if "upi" in sms or "payment" in sms:
        return "UPI / Payment Scam"

    return "Unknown Scam"


# ---------------- RISK ANALYSIS ----------------

def analyze_scam(sms):

    sms = sms.lower()

    score = 0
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

            score += 15

            reasons.append(
                "Urgent or threatening language detected."
            )

            break

    if "otp" in sms:

        score += 25

        reasons.append(
            "OTP-related content detected."
        )

    if (
        "http" in sms
        or "www." in sms
        or "click" in sms
        or "link" in sms
    ):

        score += 25

        reasons.append(
            "Suspicious link or click request detected."
        )

    if (
        "payment" in sms
        or "money" in sms
        or "fee" in sms
        or "prize" in sms
    ):

        score += 15

        reasons.append(
            "Money or payment-related content detected."
        )

    score = min(score, 100)

    if score >= 70:

        risk = "HIGH"

    elif score >= 40:

        risk = "MEDIUM"

    else:

        risk = "LOW"

    return score, risk, reasons


# ---------------- HOME PAGE ----------------

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        sms = request.form.get("sms", "").strip()

        if sms:

            # ML Prediction
            prediction = model.predict([sms])[0]

            # Intent
            intent = detect_intent(sms)

            # Risk
            score, risk, reasons = analyze_scam(sms)

            # Safety Advice
            if risk == "HIGH":

                advice = (
                    "Do not click links. "
                    "Do not share OTP, password or banking details. "
                    "Contact the official organization directly."
                )

            elif risk == "MEDIUM":

                advice = (
                    "Be careful. "
                    "Do not click suspicious links "
                    "or share OTP and personal information."
                )

            else:

                advice = (
                    "Stay cautious. "
                    "Verify the sender before taking any action."
                )

            # Reasons HTML
            reasons_html = ""

            for reason in reasons:

                reasons_html += (
                    "<li>" + reason + "</li>"
                )

            # Result
            result = """
            <div class="result">

                <h2>🔎 Analysis Result</h2>

                <div class="result-grid">

                    <div class="result-card">
                        <small>AI Prediction</small>
                        <strong>""" + str(prediction) + """</strong>
                    </div>

                    <div class="result-card">
                        <small>Scam Intent</small>
                        <strong>""" + intent + """</strong>
                    </div>

                    <div class="result-card">
                        <small>Risk Score</small>
                        <strong>""" + str(score) + """ / 100</strong>
                    </div>

                    <div class="result-card">
                        <small>Risk Level</small>
                        <strong class="risk-""" + risk.lower() + """">
                            """ + risk + """
                        </strong>
                    </div>

                </div>

                <div class="risk-background">

                    <div
                        class="risk-progress"
                        style="width: """ + str(score) + """%;">
                    </div>

                </div>

                <div class="reason-box">

                    <h3>⚠️ Why is this suspicious?</h3>

                    <ul>
                        """ + reasons_html + """
                    </ul>

                </div>

                <div class="advice-box">

                    <h3>🛡️ Safety Advice</h3>

                    <p>""" + advice + """</p>

                </div>

            </div>
            """


    # ---------------- HTML PAGE ----------------

    page = """

<!DOCTYPE html>

<html>

<head>

    <meta charset="UTF-8">

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>ScamShield AI</title>


    <style>


        * {
            box-sizing: border-box;
        }


        body {

            margin: 0;

            font-family:
                Arial,
                Helvetica,
                sans-serif;

            min-height: 100vh;

            background:
                radial-gradient(
                    circle at top left,
                    #dbeafe,
                    transparent 35%
                ),
                linear-gradient(
                    135deg,
                    #f8fafc,
                    #e0f2fe
                );

            color: #0f172a;

        }


        .container {

            width: 90%;

            max-width: 950px;

            margin: auto;

            padding: 45px 0;

        }


        .header {

            text-align: center;

            margin-bottom: 30px;

        }


        .shield {

            width: 80px;

            height: 80px;

            margin: auto;

            display: flex;

            align-items: center;

            justify-content: center;

            border-radius: 24px;

            background:
                linear-gradient(
                    135deg,
                    #2563eb,
                    #4f46e5
                );

            color: white;

            font-size: 42px;

            box-shadow:
                0 12px 30px
                rgba(37, 99, 235, 0.30);

        }


        h1 {

            font-size: 42px;

            margin:
                18px 0 8px;

            color: #172554;

        }


        .subtitle {

            color: #64748b;

            font-size: 17px;

        }


        .badge {

            display: inline-block;

            margin-top: 12px;

            padding:
                8px 16px;

            border-radius: 30px;

            background: #dbeafe;

            color: #1d4ed8;

            font-size: 13px;

            font-weight: bold;

        }


        .card {

            background: white;

            padding: 35px;

            border-radius: 24px;

            box-shadow:
                0 20px 45px
                rgba(15, 23, 42, 0.10);

        }


        label {

            display: block;

            margin-bottom: 12px;

            font-weight: bold;

            color: #334155;

        }


        textarea {

            width: 100%;

            height: 170px;

            padding: 18px;

            border:
                2px solid #e2e8f0;

            border-radius: 15px;

            font-size: 16px;

            resize: vertical;

            outline: none;

        }


        textarea:focus {

            border-color: #2563eb;

            box-shadow:
                0 0 0 4px #dbeafe;

        }


        button {

            width: 100%;

            margin-top: 18px;

            padding: 16px;

            border: none;

            border-radius: 14px;

            background:
                linear-gradient(
                    135deg,
                    #2563eb,
                    #4f46e5
                );

            color: white;

            font-size: 17px;

            font-weight: bold;

            cursor: pointer;

            box-shadow:
                0 8px 20px
                rgba(37, 99, 235, 0.25);

        }


        button:hover {

            transform: translateY(-2px);

        }


        .result {

            margin-top: 30px;

            background: white;

            padding: 30px;

            border-radius: 24px;

            box-shadow:
                0 20px 45px
                rgba(15, 23, 42, 0.10);

        }


        .result h2 {

            margin-top: 0;

            color: #1e3a8a;

        }


        .result-grid {

            display: grid;

            grid-template-columns:
                repeat(4, 1fr);

            gap: 15px;

        }


        .result-card {

            padding: 18px;

            background: #f8fafc;

            border:
                1px solid #e2e8f0;

            border-radius: 14px;

        }


        .result-card small {

            display: block;

            color: #64748b;

            margin-bottom: 8px;

        }


        .result-card strong {

            font-size: 18px;

        }


        .risk-high {

            color: #dc2626;

        }


        .risk-medium {

            color: #ea580c;

        }


        .risk-low {

            color: #16a34a;

        }


        .risk-background {

            height: 12px;

            margin:
                25px 0;

            background: #e2e8f0;

            border-radius: 20px;

            overflow: hidden;

        }


        .risk-progress {

            height: 100%;

            background:
                linear-gradient(
                    90deg,
                    #22c55e,
                    #f59e0b,
                    #ef4444
                );

            border-radius: 20px;

        }


        .reason-box {

            margin-top: 20px;

            padding: 20px;

            background: #fff7ed;

            border-left:
                5px solid #f97316;

            border-radius: 12px;

        }


        .reason-box h3 {

            margin-top: 0;

            color: #c2410c;

        }


        .reason-box li {

            margin:
                8px 0;

        }


        .advice-box {

            margin-top: 20px;

            padding: 20px;

            background: #fee2e2;

            border-left:
                5px solid #dc2626;

            border-radius: 12px;

        }


        .advice-box h3 {

            margin-top: 0;

            color: #b91c1c;

        }


        .advice-box p {

            color: #991b1b;

            line-height: 1.6;

        }


        .footer {

            text-align: center;

            margin-top: 25px;

            color: #64748b;

            font-size: 13px;

        }


        @media (max-width: 700px) {

            .result-grid {

                grid-template-columns:
                    1fr 1fr;

            }

            h1 {

                font-size: 32px;

            }

        }


        @media (max-width: 450px) {

            .result-grid {

                grid-template-columns: 1fr;

            }

            .card,
            .result {

                padding: 20px;

            }

        }


    </style>

</head>


<body>


<div class="container">


    <div class="header">

        <div class="shield">
            🛡️
        </div>

        <h1>
            ScamShield AI
        </h1>

        <p class="subtitle">
            AI-Powered SMS Scam Detection & Risk Analysis
        </p>

        <div class="badge">
            MACHINE LEARNING • RISK ANALYSIS • SAFETY
        </div>

    </div>


    <div class="card">

        <form method="POST">

            <label>
                📩 Enter SMS Message
            </label>

            <textarea
                name="sms"
                placeholder="Paste suspicious SMS here..."
                required></textarea>

            <button type="submit">
                🔍 Analyze SMS
            </button>

        </form>

    </div>


    _RESULT_


    <div class="footer">

        ScamShield AI • Final Year Project

    </div>


</div>


</body>

</html>

"""


    # Insert result into page

    page = page.replace(
        "_RESULT_",
        result
    )

    return page


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    app.run(
        debug=True,
        port=5001
    )