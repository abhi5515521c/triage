from flask import Flask, render_template, request, jsonify, send_file
import csv, io, sys, os

sys.path.insert(0, os.path.dirname(__file__))
from triage_agent import triage

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/triage", methods=["POST"])
def run_triage():
    data = request.json
    issue   = data.get("issue", "")
    subject = data.get("subject", "")
    company = data.get("company", "None")
    
    result  = triage(issue, subject, company)
    result.update({"issue": issue, "subject": subject, "company": company})
    return jsonify(result)

@app.route("/batch", methods=["POST"])
def batch_triage():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    f = request.files["file"]
    content = f.read().decode("utf-8")
    reader = csv.DictReader(io.StringIO(content))
    
    results = []
    for row in reader:
        issue   = row.get("Issue") or row.get("issue") or ""
        subject = row.get("Subject") or row.get("subject") or ""
        company = row.get("Company") or row.get("company") or ""
        
        res = triage(issue, subject, company)
        results.append({
            "issue": issue, 
            "subject": subject, 
            "company": company,
            "response": res["response"], 
            "product_area": res["product_area"],
            "status": res["status"], 
            "request_type": res["request_type"],
            "justification": res["justification"],
            "confidence": res.get("confidence", 0)
        })
        
    return jsonify(results)

@app.route("/download", methods=["POST"])
def download_csv():
    rows = request.json
    output = io.StringIO()
    fields = ["issue", "subject", "company", "response", "product_area", "status", "request_type", "justification", "confidence"]
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    
    mem = io.BytesIO(output.getvalue().encode("utf-8"))
    mem.seek(0)
    return send_file(mem, mimetype="text/csv", as_attachment=True, download_name="nexus_triage_results.csv")

if __name__ == "__main__":
    app.run(debug=False, port=5000)
