from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# 🔥 MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Praveen2004",   # 👈 change this
    database="testdb"
)

cursor = db.cursor()

# 🟢 Home route (test)
@app.route('/')
def home():
    return "Backend Running ✅"

# 🟢 Register
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data['name']
    email = data['email']
    password = data['password']

    query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, email, password))
    db.commit()

    return jsonify({"message": "User Registered"})

# 🟢 Login
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data['email']
    password = data['password']

    query = "SELECT * FROM users WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))
    user = cursor.fetchone()

    if user:
        return jsonify({"message": "Login Success"})
    else:
        return jsonify({"message": "Invalid Credentials"})

if __name__ == '__main__':
    app.run(debug=True)