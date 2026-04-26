from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "API funcionando 🚀"

@app.route("/pedido", methods=["POST"])
def pedido():
    data = request.json

    uid = data.get("uid")
    producto = data.get("producto")

    return jsonify({
        "ok": True,
        "uid": uid,
        "producto": producto,
        "nickname": "Jugador_" + uid[-4:]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)