from flask import Flask, request, render_template
import csv
import os

app = Flask(__name__)

# 📂 Esto asegura que el archivo se guarde junto a app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
archivo = os.path.join(BASE_DIR, "datos.csv")

# Crear archivo con encabezados si no existe
if not os.path.exists(archivo):
    with open(archivo, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["fecha", "vueltas", "valor", "ayudante"])

@app.route('/')
def formulario():
    return render_template("form.html")

@app.route('/guardar', methods=['POST'])
def guardar():
    fecha = request.form.get('fecha')
    vueltas = request.form.get('vueltas')
    valor = request.form.get('valor')
    ayudante = request.form.get('ayudante')

    print("📂 Guardando en:", archivo)
    print("📊 Datos:", fecha, vueltas, valor, ayudante)

    with open(archivo, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([fecha, vueltas, valor, ayudante])

    print("💾 Guardado correctamente")

    return "Datos guardados correctamente ✅"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)