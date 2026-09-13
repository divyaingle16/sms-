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


sms = input("Enter SMS: ")

intent = detect_intent(sms)

print("Scam Intent:", intent)