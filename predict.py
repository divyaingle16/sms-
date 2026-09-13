import joblib

model = joblib.load("models/spam_model.pkl")

sms = input("Enter SMS: ")

prediction = model.predict([sms])[0]

print("Prediction:", prediction)