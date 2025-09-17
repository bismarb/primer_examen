from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return "<h1>Bienvenido al sistema de estudiantes</h1>"

@app.route("/curso")
def curso():
    datos = {
        "curso": "EMERGENTES 2",
        "semestre": "7 SEMESTRE",
        "estudiantes": "BISMAR"
    }
    return jsonify(datos)

if __name__ == "__main__":
    app.run(debug=True)