from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_cors import CORS
import pandas as pd
from datetime import datetime
import os
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)
app.secret_key = "health_secret_key"
CORS(app)

# ================= FILES =================
DATA_FILE = "health_data.csv"
USERS_FILE = "users.csv"

if not os.path.exists(DATA_FILE):
    pd.DataFrame(columns=["name", "heart_rate", "temperature", "prediction", "date"]) \
        .to_csv(DATA_FILE, index=False)

if not os.path.exists(USERS_FILE):
    pd.DataFrame(columns=["username", "password"]).to_csv(USERS_FILE, index=False)

# ================= PAGES =================
@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/signup-page")
def signup_page():
    return render_template("signup.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html")
@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/history-page")
def history_page():
    return render_template("history.html")

@app.route("/analytics")
def analytics():
    return render_template("analytics.html")

@app.route("/doctor")
def doctor():
    return render_template("doctor.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/help")
def help_page():
    return render_template("help.html")


# ================= SIGNUP =================
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json

    username = data["username"].strip()
    password = data["password"].strip()

    df = pd.read_csv(USERS_FILE, dtype=str)

    if username in df["username"].values:
        return jsonify({"message": "User already exists"}), 400

    df.loc[len(df)] = [username, password]
    df.to_csv(USERS_FILE, index=False)

    return jsonify({"message": "Signup successful"}), 200

# ================= LOGIN =================
@app.route("/login", methods=["POST"])
def login():
    data = request.json

    username = data["username"].strip()
    password = data["password"].strip()

    df = pd.read_csv(USERS_FILE, dtype=str)

    df["username"] = df["username"].str.strip()
    df["password"] = df["password"].str.strip()

    user = df[
        (df["username"] == username) &
        (df["password"] == password)
    ]

    if user.empty:
        return jsonify({"message": "Invalid credentials"}), 401

    session["user"] = username
    return jsonify({"message": "Login successful"}), 200

# ================= PREDICT =================
@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 403

    data = request.json
    name = session["user"]
    heart_rate = float(data["heart_rate"])
    temperature = float(data["temperature"])

    X = [[70, 36.5], [90, 38.5], [75, 36.8], [100, 39.0]]
    y = [0, 1, 0, 1]

    model = LogisticRegression()
    model.fit(X, y)

    pred = model.predict([[heart_rate, temperature]])
    result = "HIGH RISK" if pred[0] == 1 else "NORMAL"

    df = pd.read_csv(DATA_FILE)
    df.loc[len(df)] = [name, heart_rate, temperature, result, datetime.now()]
    df.to_csv(DATA_FILE, index=False)

    return jsonify({"prediction": result})

# ================= HISTORY =================
@app.route("/history")
def history():
    if "user" not in session:
        return jsonify([])

    df = pd.read_csv(DATA_FILE)
    user_df = df[df["name"] == session["user"]]
    return jsonify(user_df.to_dict(orient="records"))

# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)

