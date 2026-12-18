
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "mensaje": "Hola, mundo!",
        "aplicacion": "Python Web GHCR",
        "estado": "Funcionando correctamente"
    })

@app.route("/health")
def health():
    return jsonify({"status": "OK"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
