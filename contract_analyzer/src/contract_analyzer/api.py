# src/contract_analyzer/api.py

from flask import Flask, request, jsonify
from .crew import ContractAnalyzer

app = Flask(__name__)


@app.route("/analyze", methods=["POST"])
def analyze():
    # Get JSON body from the request
    data = request.get_json(force=True) or {}

    # Extract contract text and invoice JSON (if any)
    document = data.get("document", "")
    invoice = data.get("invoice")

    if not document:
        return jsonify({"error": "Missing 'document' in request body"}), 400

    # Build and run the CrewAI pipeline
    analyzer = ContractAnalyzer()
    crew = analyzer.crew()

    try:
        result = crew.kickoff(inputs={"document": document, "invoice": invoice})
        # Return the full result (includes executive_summary and infographic_plan)
        return jsonify({"result": result}), 200
    except Exception as e:
        # Log the error for yourself
        app.logger.exception("Error while running crew")
        # Send a readable error to n8n
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)