from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from runner import run_python, run_c, run_java

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run_code():
    data = request.json
    language = data.get("language")
    code = data.get("code")

    if not language or not code:
        return jsonify({"error": "Language and code are required"}), 400

    if language == "python":
        stdout, stderr = run_python(code)
    elif language == "c":
        stdout, stderr = run_c(code)
    elif language == "java":
        stdout, stderr = run_java(code)
    else:
        return jsonify({"error": "Unsupported language"}), 400

    return jsonify({
        "output": stdout,
        "error": stderr
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
