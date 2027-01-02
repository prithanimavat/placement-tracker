import os

from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

load_dotenv()

app = Flask(__name__)

# Tell SQLAlchemy to use the psycopg driver
url = os.environ["DATABASE_URL"].replace("postgresql://", "postgresql+psycopg://", 1)
app.config["SQLALCHEMY_DATABASE_URI"] = url
# Reconnect if the database has gone to sleep
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}

db = SQLAlchemy(app)

@app.get("/")
def home():
    return "<h1>Placement Tracker</h1><p>My app is live!</p>"

@app.get("/api/health")
def health():
    return jsonify(status="ok")

@app.get("/api/db-check")
def db_check():
    db.session.execute(text("SELECT 1"))
    return jsonify(database="connected")

if __name__ == "__main__":
    app.run(debug=True)