from flask import Flask, render_template, request
import pickle
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# ======================
# Load model & columns
# ======================
model = pickle.load(open("model.pkl", "rb"))
model_columns = pickle.load(open("model_columns.pkl", "rb"))

# ======================
# Dynamic graph function
# ======================
def generate_dynamic_plot(user_exp, user_salary):
    df = pd.read_csv("Salary Data.csv")

    plt.figure(figsize=(7, 5))

    # Dataset points
    plt.scatter(
        df['Years of Experience'],
        df['Salary'],
        alpha=0.35,
        label="Dataset"
    )

    # User experience line
    plt.axvline(
        x=user_exp,
        color='orange',
        linestyle='--',
        linewidth=2,
        label="Your Experience"
    )

    # User prediction point
    plt.scatter(
        user_exp,
        user_salary,
        color='red',
        s=150,
        label="Predicted Salary"
    )

    plt.xlabel("Years of Experience")
    plt.ylabel("Salary")
    plt.title("Dynamic Salary Prediction")
    plt.legend()
    plt.tight_layout()

    # Save graph in static folder
    plt.savefig("static/dynamic_prediction.png")
    plt.close()

# ======================
# Routes
# ======================
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():

    # If user opens /predict directly
    if request.method == 'GET':
        return "Prediction endpoint is working. Please submit the form."

    # POST request (prediction)
    age = int(request.form['age'])
    experience = float(request.form['experience'])
    gender = request.form['gender']
    education = request.form['education']
    job = request.form['job']

    # Prepare input data
    input_data = dict.fromkeys(model_columns, 0)
    input_data['Age'] = age
    input_data['Years of Experience'] = experience

    if gender == 'Male' and 'Gender_Male' in input_data:
        input_data['Gender_Male'] = 1

    if education != 'Bachelor':
        col = f'Education Level_{education}'
        if col in input_data:
            input_data[col] = 1

    if job != 'Software Engineer':
        col = f'Job Title_{job}'
        if col in input_data:
            input_data[col] = 1

    df_input = pd.DataFrame([input_data])

    prediction = round(model.predict(df_input)[0], 2)

    # Generate graph
    generate_dynamic_plot(experience, prediction)

    return render_template(
        'index.html',
        result=prediction,
        show_graph=True
    )

# ======================
# Run App (Render Ready)
# ======================
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
