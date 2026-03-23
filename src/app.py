"""
Aplicacion web Hola Mundo con Flask y MySQL
Practica 7 - Docker Compose
Autor: Carlos Jassiel
"""

from flask import Flask
import mysql.connector
import time

app = Flask(__name__)

# Configuracion de conexion a la base de datos MySQL
DB_CONFIG = {
    "host": "mysql_server",
    "user": "root",
    "password": "mi_password_seguro",
    "database": "hola_mundo_db"
}


def obtener_conexion():
    """
    Establece conexion con la base de datos MySQL.
    Reintenta hasta 5 veces si no logra conectar.
    Returns: objeto de conexion MySQL o None si falla
    """
    intentos = 5
    for i in range(intentos):
        try:
            conexion = mysql.connector.connect(**DB_CONFIG)
            return conexion
        except mysql.connector.Error:
            time.sleep(3)
    return None


@app.route("/")
def pagina_principal():
    """
    Ruta principal que muestra Hola Mundo y el estado de conexion a MySQL.
    Returns: HTML con mensaje de Hola Mundo y estado de la BD
    """
    conexion = obtener_conexion()

    if conexion and conexion.is_connected():
        info_servidor = conexion.get_server_info()
        conexion.close()
        estado = f"✅ Conectado a MySQL version {info_servidor}"
        color_estado = "#2ecc71"
    else:
        estado = "❌ No se pudo conectar a MySQL"
        color_estado = "#e74c3c"

    html = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Practica 7 - Hola Mundo Docker</title>
        <style>
            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
                color: #fff;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }}
            .contenedor {{
                text-align: center;
                background: rgba(255,255,255,0.08);
                padding: 50px;
                border-radius: 16px;
                box-shadow: 0 8px 32px rgba(0,0,0,0.3);
            }}
            h1 {{
                font-size: 2.8em;
                margin-bottom: 10px;
            }}
            .estado {{
                font-size: 1.2em;
                color: {color_estado};
                margin-top: 20px;
                font-weight: bold;
            }}
            .info {{
                margin-top: 30px;
                font-size: 0.9em;
                color: #aaa;
            }}
        </style>
    </head>
    <body>
        <div class="contenedor">
            <h1>🐳 Hola Mundo</h1>
            <p>Aplicacion web con Flask + MySQL usando Docker Compose</p>
            <p class="estado">{estado}</p>
            <div class="info">
                <p>Practica 7 | Carlos Jassiel</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)