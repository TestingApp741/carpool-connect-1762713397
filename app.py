from flask import Flask, send_from_directory, jsonify
import os
import sys
import random
from pathlib import Path

app = Flask(__name__)

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

@app.route('/')
def index():
    return send_from_directory(Path(__file__).resolve().parent, 'index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok"})

def get_port():
    port = os.getenv('PREVIEW_SERVER_PORT') or os.getenv('PORT')
    if port is None:
        return random.randint(1024, 65535)
    return int(port)

if __name__ == "__main__":
    host = '0.0.0.0'
    port = get_port()
    app.run(host=host, port=port, debug=False)