def analyze_scam(sms):
    sms = sms.lower()

    risk_score = 0
    reasons = []

    # Urgent words
    urgent_words = ["urgent", "immediately", "blocked", "suspended", "expire"]

    for word in urgent_words:
        if word in sms:
            risk_score += 15
            reasons.append("Urgent or threatening language detected.")
            break

    # OTP
    if "otp" in sms:
        risk_score += 25
        reasons.append("Message asks for or mentions OTP.")

    # Link
    if "http" in sms or "www." in sms or "click" in sms or "link" in sms:
        risk_score += 25
        reasons.append("Suspicious link/click request detected.")

    # Money
    if "payment" in sms or "money" in sms or "fee" in sms or "prize" in sms:
        risk_score += 15
        reasons.append("Money or payment-related content detected.")

    # Limit score
    risk_score = min(risk_score, 100)

    if risk_score >= 70:
        risk = "HIGH"
    elif risk_score >= 40:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return risk_score, risk, reasons


sms = input("Enter SMS: ")

score, risk, reasons = analyze_scam(sms)

print("\nRisk Score:", score, "/100")
print("Risk Level:", risk)

print("\nReasons:")
for reason in reasons:
    print("-", reason)
    if risk == "HIGH":
    advice = "Do not click links. Do not share OTP, password, or banking details. Contact the official organization directly."

elif risk == "MEDIUM":
    advice = "Be careful. Do not click suspicious links or share OTP and personal information."

else:
    advice = "Still be cautious. Verify the sender before taking any action."

print("\nSafety Advice:", advice)