from flask import Flask, jsonify
import os
 
app = Flask(__name__)
APP_VERSION = os.getenv("APP_VERSION", "dev")
 
@app.get("/")
def home():
    return jsonify(
        message="CI/CD demo application",
        version=APP_VERSION
    )
 
@app.get("/health")
def health():
    return jsonify(status="healthy", version=APP_VERSION), 200
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)