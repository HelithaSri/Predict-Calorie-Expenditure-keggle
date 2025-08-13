import joblib
import numpy as np
import pandas as pd
from flask import Flask, request, render_template

# Create Flask app
app = Flask(__name__)

# Load the model
model = joblib.load("models/best_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        try:
            sex = 0 if request.form['sex'] == 'male' else 1
            age = float(request.form['age'])
            height = float(request.form['height'])
            weight = float(request.form['weight'])
            duration = float(request.form['duration'])
            heart_rate = float(request.form['heart_rate'])
            body_temp = float(request.form['body_temp'])

            features = np.array([[sex, age, height, weight, duration, heart_rate, body_temp]])
            prediction = model.predict(features)[0]
            # print('Raw value: '+prediction)
            prediction = round(prediction, 2)
        except Exception as e:
            prediction = f"Error in input: {e}"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
