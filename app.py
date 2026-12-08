import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hola_mundo():
  hostname = socket.gethostname()
  return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Práctica Final DevOps CI/CD</title>
        <style>
            body {{
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #0f172a, #1d4ed8);
                color: #f8fafc;
            }}
            .card {{
                background: rgba(15, 23, 42, 0.88);
                border: 1px solid rgba(148, 163, 184, 0.3);
                border-radius: 14px;
                padding: 36px;
                max-width: 480px;
                text-align: center;
                box-shadow: 0 18px 36px rgba(0, 0, 0, 0.35);
            }}
            .host {{
                margin-top: 16px;
                font-size: 0.9rem;
                color: #93c5fd;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>¡Hola Mundo desde DevOps CI/CD!</h1>
            <p>Pipeline automatizado con GitHub Actions, Docker Hub y Render.</p>
            <div class="host">Host / Contenedor: {hostname}</div>
        </div>
    </body>
    </html>
    """, 200


@app.route("/health")
def health():
  return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)