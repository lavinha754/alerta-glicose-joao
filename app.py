from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Alerta Glicose do João está ativo!"

@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "sensor": "Libre 2 Plus",
        "monitoramento": "aguardando conexão"
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
