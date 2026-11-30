from flask import Flask, jsonify

app = Flask(_name_)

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

if _name_ == "_main_":
    import os
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
