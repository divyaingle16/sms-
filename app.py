from flask import Flask, request
import joblib

app = Flask(__name__)

# Load ML model
model = joblib.load("models/spam_model.pkl")


# Scam Intent
def detect_intent(sms):
    sms = sms.lower()

    if "otp" in sms or "one time password" in sms:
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


# Risk Analysis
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
            reasons.append("Urgent or threatening language detected.")
            break

    if "otp" in sms:
        risk_score += 25
        reasons.append("Message asks for or mentions OTP.")

    if "http" in sms or "www." in sms or "click" in sms or "link" in sms:
        risk_score += 25
        reasons.append("Suspicious link/click request detected.")

    if "payment" in sms or "money" in sms or "fee" in sms or "prize" in sms:
        risk_score += 15
        reasons.append("Money or payment-related content detected.")

    risk_score = min(risk_score, 100)

    if risk_score >= 70:
        risk = "HIGH"
    elif risk_score >= 40:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return risk_score, risk, reasons


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        sms = request.form["sms"]

        # ML prediction
        prediction = model.predict([sms])[0]

        # Intent
        intent = detect_intent(sms)

        # Risk
        score, risk, reasons = analyze_scam(sms)

        # Advice
        if risk == "HIGH":
            advice = "Do not click links. Do not share OTP, password, or banking details. Contact the official organization directly."

        elif risk == "MEDIUM":
            advice = "Be careful. Do not click suspicious links or share OTP and personal information."

        else:
            advice = "Still be cautious. Verify the sender before taking any action."

        reasons_html = "<br>".join(
            ["• " + reason for reason in reasons]
        )

        result = f"""
        <hr>

        <h2>🔍 Analysis Result</h2>

        <p><b>Prediction:</b> {prediction}</p>

        <p><b>Scam Intent:</b> {intent}</p>

        <p><b>Risk Score:</b> {score}/100</p>

        <p><b>Risk Level:</b> {risk}</p>

        <p><b>Reasons:</b><br>
        {reasons_html}</p>

        <p><b>Safety Advice:</b><br>
        {advice}</p>
        """

    return f"""
    <html>

    <head>
        <title>SMS Scam Detection</title>
    </head>

    <body>

        <h1>🛡️ SMS Scam Detection</h1>

        <p>AI-powered SMS Scam Detection System</p>

        <form method="POST">

            <textarea
                name="sms"
                rows="8"
                cols="50"
                placeholder="Enter SMS here..."
                required></textarea>

            <br><br>

            <button type="submit">
                🔍 Analyze SMS
            </button>

        </form>

        {result}

    </body>

    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
