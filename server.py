
from flask import Flask, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

LOCAL_JSON_URL = os.getenv("LOCAL_JSON_URL") # ← あなたのURL



@app.route("/")
def proxy():
    try:
        r = requests.get(LOCAL_JSON_URL, timeout=5)
        r.raise_for_status()
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # デバッグモードで起動
    app.run(host="0.0.0.0", port=1820, debug=True)
