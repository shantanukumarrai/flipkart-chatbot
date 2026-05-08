from flask import Flask, request, jsonify
from flask_cors import CORS
from prometheus_flask_exporter import PrometheusMetrics
from rag_pipeline import get_rag_chain
import os

app = Flask(__name__)
CORS(app)
metrics = PrometheusMetrics(app)

print("🔄 RAG Pipeline load ho rahi hai...")
rag_chain = get_rag_chain()
print("✅ RAG Pipeline ready!")

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Flipkart Chatbot running!"})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "Message required!"}), 400
    user_message = data["message"]
    try:
        response = rag_chain(user_message)
        print("RESPONSE:", response)
        return jsonify({
            "response": response,
            "status": "success"
        })
    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)