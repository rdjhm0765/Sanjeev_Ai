from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "SanjeevAI MVP Base Running",
        "status": "under active development"
    })

@app.route("/health")
def health():
    return jsonify({"system": "ok"})

if __name__ == "__main__":
    app.run(debug=True)
