from flask import Flask, request, jsonify

app = Flask(__name__)

blocked = ["test123"]

@app.route('/check')
def check():
    device = request.args.get('device')
    if device in blocked:
        return jsonify({"status": "blocked"})
    return jsonify({"status": "allowed"})

@app.route('/')
def home():
    return "Server is ON"

app.run(host='0.0.0.0', port=5000)
