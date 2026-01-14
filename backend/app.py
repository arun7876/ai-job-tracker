from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.resume_analyzer import analyze_resume

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    jd = request.form.get("job_description")
    resume_file = request.files.get("resume")

    try:
        result = analyze_resume(jd, resume_file)
        return jsonify(result)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(debug=True)
