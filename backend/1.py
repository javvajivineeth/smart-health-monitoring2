from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import firebase_admin
from firebase_admin import credentials, firestore

app = Flask(__name__)
CORS(app)

# ---------- FIREBASE INIT ----------
cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# ---------- TEST ROUTE ----------
@app.route("/test-db")
def test_db():
    db.collection("test").add({"status": "connected"})
    return "Firebase connected successfully"

# ---------- HOME ----------
@app.route("/")
def home():
    return "Backend is running"

# ---------- RUN SERVER (LAST LINE ONLY) ----------
if __name__ == "__main__":
    app.run(debug=True)
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json

    users_ref = db.collection("users")
    existing = users_ref.where("username", "==", data["username"]).stream()

    for _ in existing:
        return jsonify({"message": "User already exists"}), 400

    users_ref.add({
        "username": data["username"],
        "password": data["password"]  # (plain for project demo)
    })

    return jsonify({"message": "Signup successful"})
@app.route("/login", methods=["POST"])
def login():
    data = request.json

    users_ref = db.collection("users")
    query = users_ref.where("username", "==", data["username"]) \
                     .where("password", "==", data["password"]) \
                     .stream()

    for _ in query:
        return jsonify({"message": "Login successful"})

    return jsonify({"message": "Invalid credentials"}), 401
@app.route("/add-data", methods=["POST"])
def add_data():
    data = request.json

    db.collection("health_data").add({
        "name": data["name"],
        "heart_rate": data["heart_rate"],
        "bp": data["bp"],
        "temperature": data["temperature"],
        "timestamp": datetime.now()
    })

    return jsonify({"message": "Health data saved to cloud"})


