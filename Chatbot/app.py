from flask import Flask
from config.database import db
import sys
app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>¡Bienvenido al sistema chifa!</h1><p>La aplicacion esta corriendo.</p>"
def main():
    print("iniciando la aplicacion...")
    #verificar conexion a la base de datos
    try:
        conn = db.get_connection()
        if conn:
            print("Conexion a la base de datos exitosa.")
            db.disconnect()
    except Exception as e:
            print(f"Error al conectar a la base de datos: {e}")
        
    app.run(debug=True, port=5000)
if __name__ == '__main__':
    main()

    