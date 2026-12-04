from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # libera o front-end (HTML/JS) para chamar a API

@app.route("/")
def home():
    return jsonify({"message": "API TaskFlow funcionando!"})

if __name__ == "__main__":
    app.run(debug=True)