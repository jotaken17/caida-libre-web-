import os
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Clave sencilla para que solo tu compañero pueda enviar datos.
# Cámbiala por una tuya, o defínela como variable de entorno en Render.
CLAVE = os.environ.get("CLAVE", "cambia-esta-clave")

mediciones = []  # se guardan en memoria


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/medicion", methods=["POST"])
def recibir():
    if request.headers.get("X-Clave") != CLAVE:
        return jsonify({"error": "clave incorrecta"}), 401
    datos = request.get_json(silent=True)
    if not datos or not all(k in datos for k in ("tiempo", "velocidad", "gravedad")):
        return jsonify({"error": "datos incompletos"}), 400
    mediciones.append({
        "n": len(mediciones) + 1,
        "tiempo": float(datos["tiempo"]),
        "velocidad": float(datos["velocidad"]),
        "gravedad": float(datos["gravedad"]),
    })
    return jsonify({"ok": True})


@app.route("/api/mediciones")
def listar():
    return jsonify(mediciones)


@app.route("/api/borrar", methods=["POST"])
def borrar():
    if request.headers.get("X-Clave") != CLAVE:
        return jsonify({"error": "clave incorrecta"}), 401
    mediciones.clear()
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)