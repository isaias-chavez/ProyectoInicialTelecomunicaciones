from flask import Flask, jsonify, render_template, request, abort
import threading
import json
import serial
import time
from datetime import datetime
import os

app = Flask(__name__)
datos_guardados = []

API_TOKEN = "pru3b4"  # Cambia esto por un token seguro para la práctica

def leer_arduino():
    PUERTO = "COM3"      # Cambia esto según tu sistema (ejemplo: "COM4", "/dev/ttyACM0", etc.)
    BAUDIOS = 9600
    try:
        arduino = serial.Serial(PUERTO, BAUDIOS, timeout=2)
    except serial.SerialException as e:
        print(f"Error abriendo el puerto serial: {e}")
        return
    time.sleep(2)  # Espera a que el Arduino inicie

    global datos_guardados

    while True:
        try:
            if arduino.in_waiting > 0:
                linea = arduino.readline().decode('utf-8').strip()
                try:
                    dato = json.loads(linea)
                    dato['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    datos_guardados.append(dato)

                    # Guarda todos los datos en un archivo JSON
                    with open("data.json", "w") as f:
                        json.dump(datos_guardados, f, indent=4)

                    print(f"Recibido y guardado: {dato}")
                except json.JSONDecodeError:
                    print(f"No es un JSON válido: {linea}")
        except Exception as e:
            print(f"Error leyendo datos del Arduino: {e}")
        time.sleep(0.1)

@app.route("/datos", methods=["GET"])
def obtener_datos():
    # Seguridad: Verifica el token en la cabecera o query param
    token = request.headers.get("X-API-Token") or request.args.get("token")
    if token != API_TOKEN:
        abort(403)  # Acceso prohibido

    if os.path.exists("data.json"):
        try:
            with open("data.json") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []
    else:
        data = []
    return jsonify(data)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    hilo = threading.Thread(target=leer_arduino, daemon=True)
    hilo.start()
    app.run(host="::", port=5000, debug=True)
