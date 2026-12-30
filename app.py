import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    msg = os.getenv("MESSAGE", "Hello")
    return f"<h1>{msg}- Raj</h1><p>Served by pod {os.getenv('HOSTNAME')}</p>"
