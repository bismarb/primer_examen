from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de estudiantes
estudiantes = [
    {"id": 1, "nombre": "Ana Flores", "carrera": "Auditoría"},
    {"id": 2, "nombre": "Luis Tico", "carrera": "Sistemas"},
    {"id": 3, "nombre": "Marta Pinto", "carrera": "Derecho"}
]

# Ruta GET: devuelve todos los estudiantes
@app.route("/estudiantes", methods=["GET"])
def obtener_estudiantes():
    return jsonify(estudiantes)

# Ruta GET: devuelve un estudiante por ID
@app.route("/estudiantes/<int:id>", methods=["GET"])
def obtener_estudiante(id):
    estudiante = next((e for e in estudiantes if e["id"] == id), None)
    if estudiante:
        return jsonify(estudiante)
    return jsonify({"error": "Estudiante no encontrado"}), 404

# Ruta POST: agrega un nuevo estudiante
@app.route("/estudiantes", methods=["POST"])
def agregar_estudiante():
    nuevo = request.get_json()
    if not nuevo or "nombre" not in nuevo or "carrera" not in nuevo:
        return jsonify({"error": "Datos incompletos"}), 400
    nuevo_id = max(e["id"] for e in estudiantes) + 1 if estudiantes else 1
    nuevo_estudiante = {
        "id": nuevo_id,
        "nombre": nuevo["nombre"],
        "carrera": nuevo["carrera"]
    }
    estudiantes.append(nuevo_estudiante)
    return jsonify({"mensaje": "Estudiante agregado correctamente"}), 201

# Ruta DELETE: elimina un estudiante por ID
@app.route("/estudiantes/<int:id>", methods=["DELETE"])
def eliminar_estudiante(id):
    global estudiantes
    estudiante = next((e for e in estudiantes if e["id"] == id), None)
    if estudiante:
        estudiantes = [e for e in estudiantes if e["id"] != id]
        return jsonify({"mensaje": "Estudiante eliminado correctamente"})
    return jsonify({"error": "Estudiante no encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)