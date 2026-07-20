from flask import Flask, jsonify, request
import threading
import time

app = Flask(__name__)

# -------------------------
# DATOS SIMULADOS
# -------------------------
ganado_db = [
    {"id": 1, "nombre": "Vaca 1", "peso": 400, "vacuna": "A"},
    {"id": 2, "nombre": "Vaca 2", "peso": 380, "vacuna": "B"}
]

# -------------------------
# CACHE (cache-aside)
# -------------------------
cache = None
cache_time = 0

def obtener_ganado():
    global cache, cache_time

    # cache válido por 60 segundos
    if cache and (time.time() - cache_time < 60):
        print("Usando cache")
        return cache

    print("Consultando base de datos")
    datos = ganado_db  # simulación BD

    cache = datos
    cache_time = time.time()

    return datos

# -------------------------
# N+1 SOLUCIONADO (EAGER)
# -------------------------
def obtener_ganado_completo():
    # Simulación de eager loading (todo en una consulta)
    return ganado_db

# -------------------------
# TAREA ASINCRONA
# -------------------------
def generar_reporte():
    time.sleep(3)
    print("Reporte generado correctamente")

@app.route("/reporte")
def reporte():
    threading.Thread(target=generar_reporte).start()
    return jsonify({"mensaje": "Reporte en proceso"})

# -------------------------
# AUTENTICACIÓN SIMPLE
# -------------------------
TOKEN = "12345"

def verificar_token(req):
    token = req.headers.get("Authorization")
    return token == TOKEN

# -------------------------
# ENDPOINTS
# -------------------------
@app.route("/ganado", methods=["GET"])
def get_ganado():
    if not verificar_token(request):
        return jsonify({"error": "No autorizado"}), 401

    datos = obtener_ganado()
    return jsonify(datos)

@app.route("/ganado-completo", methods=["GET"])
def get_ganado_completo():
    return jsonify(obtener_ganado_completo())

# -------------------------
# INICIO
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)