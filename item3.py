import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)
# Crear base de datos
conexion = sqlite3.connect("usuarios.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
    usuario TEXT,
    password TEXT
)
""")

usuarios = [
    ("Bastian Leiva", hashlib.sha256("bastian123".encode()).hexdigest()),
    ("Benjamin Sanchez", hashlib.sha256("benjamin123".encode()).hexdigest()),
    ("Jammes Duran", hashlib.sha256("jammes123".encode()).hexdigest()),
    ("Gabriel Contreras", hashlib.sha256("gabriel123".encode()).hexdigest())
]

cursor.execute("DELETE FROM usuarios")

for usuario in usuarios:
    cursor.execute("INSERT INTO usuarios VALUES (?,?)", usuario)

conexion.commit()
conexion.close()

@app.route("/", methods=["GET","POST"])
def login():

    mensaje = ""

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = hashlib.sha256(request.form["password"].encode()).hexdigest()

        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM usuarios WHERE usuario=? AND password=?",
            (usuario, password)
        )

        resultado = cursor.fetchone()

        if resultado:
            mensaje = "Usuario válido"
        else:
            mensaje = "Usuario o contraseña incorrecta"

        conexion.close()

    return f"""
    <h2>Login</h2>

    <form method='post'>

    Usuario:
    <input name='usuario'><br><br>

    Contraseña:
    <input type='password' name='password'><br><br>

    <input type='submit' value='Ingresar'>

    </form>

    <h3>{mensaje}</h3>

    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7500)
