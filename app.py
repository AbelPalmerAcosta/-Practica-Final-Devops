import datetime
import os
import platform
import socket
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hola_mundo():
  hostname = socket.gethostname()
  py_version = platform.python_version()
  deploy_time = datetime.datetime.now(datetime.timezone.utc).strftime(
      "%Y-%m-%d %H:%M UTC"
  )

  return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>DevOps CI/CD · Producción</title>
        <style>
            :root {{
                --bg: #070b14;
                --panel: rgba(15, 23, 42, 0.72);
                --border: rgba(148, 163, 184, 0.16);
                --accent: #38bdf8;
                --accent-2: #818cf8;
                --success: #10b981;
                --text: #f1f5f9;
                --muted: #94a3b8;
            }}
            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }}
            body {{
                min-height: 100vh;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                background-color: var(--bg);
                background-image:
                    radial-gradient(circle at 15% 20%, rgba(56, 189, 248, 0.14), transparent 35%),
                    radial-gradient(circle at 85% 80%, rgba(129, 140, 248, 0.14), transparent 35%),
                    linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
                background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px;
                color: var(--text);
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 24px;
            }}
            .dashboard {{
                width: 100%;
                max-width: 720px;
                background: var(--panel);
                backdrop-filter: blur(16px);
                border: 1px solid var(--border);
                border-radius: 20px;
                padding: 36px;
                box-shadow: 0 25px 60px rgba(0, 0, 0, 0.55);
            }}
            .top-bar {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 12px;
                margin-bottom: 28px;
                padding-bottom: 18px;
                border-bottom: 1px solid var(--border);
            }}
            .status-pill {{
                display: inline-flex;
                align-items: center;
                gap: 8px;
                background: rgba(16, 185, 129, 0.12);
                border: 1px solid rgba(16, 185, 129, 0.35);
                color: #34d399;
                padding: 6px 14px;
                border-radius: 999px;
                font-size: 0.82rem;
                font-weight: 600;
            }}
            .pulse {{
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: var(--success);
                box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
                animation: pulse 2s infinite;
            }}
            @keyframes pulse {{
                0% {{ box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }}
                70% {{ box-shadow: 0 0 0 8px rgba(16, 185, 129, 0); }}
                100% {{ box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }}
            }}
            .env-tag {{
                font-size: 0.8rem;
                color: var(--muted);
                font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
            }}
            h1 {{
                font-size: 2rem;
                font-weight: 700;
                letter-spacing: -0.02em;
                background: linear-gradient(90deg, #ffffff, #38bdf8, #818cf8);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 10px;
            }}
            .subtitle {{
                color: var(--muted);
                font-size: 1rem;
                line-height: 1.6;
                margin-bottom: 28px;
            }}
            .pipeline {{
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 10px;
                margin-bottom: 28px;
            }}
            .stage {{
                background: rgba(30, 41, 59, 0.65);
                border: 1px solid var(--border);
                border-radius: 12px;
                padding: 12px 10px;
                text-align: center;
                font-size: 0.82rem;
            }}
            .stage strong {{
                display: block;
                color: var(--accent);
                margin-bottom: 4px;
                font-size: 0.75rem;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 14px;
                margin-bottom: 24px;
            }}
            .metric {{
                background: rgba(15, 23, 42, 0.85);
                border: 1px solid var(--border);
                border-radius: 12px;
                padding: 16px;
            }}
            .metric-label {{
                font-size: 0.78rem;
                color: var(--muted);
                text-transform: uppercase;
                letter-spacing: 0.04em;
                margin-bottom: 6px;
            }}
            .metric-value {{
                font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
                font-size: 0.9rem;
                color: var(--text);
                word-break: break-all;
            }}
            .footer {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 10px;
                padding-top: 16px;
                border-top: 1px solid var(--border);
                font-size: 0.82rem;
                color: var(--muted);
            }}
            .footer a {{
                color: var(--accent);
                text-decoration: none;
            }}
            .footer a:hover {{
                text-decoration: underline;
            }}
            @media (max-width: 580px) {{
                .pipeline {{ grid-template-columns: repeat(2, 1fr); }}
                h1 {{ font-size: 1.6rem; }}
            }}
        </style>
    </head>
    <body>
        <main class="dashboard">
            <div class="top-bar">
                <div class="status-pill">
                    <span class="pulse"></span>
                    SISTEMA OPERATIVO · EN LÍNEA
                </div>
                <span class="env-tag">ENV: PRODUCTION</span>
            </div>

            <h1>¡Hola Mundo desde DevOps CI/CD!</h1>
            <p class="subtitle">
                Aplicación contenerizada y desplegada automáticamente mediante flujo continuo de integración, pruebas y entrega.
            </p>

            <div class="pipeline">
                <div class="stage"><strong>1. Test</strong>Pytest OK</div>
                <div class="stage"><strong>2. Build</strong>Docker Image</div>
                <div class="stage"><strong>3. Registry</strong>Docker Hub</div>
                <div class="stage"><strong>4. Deploy</strong>Render Cloud</div>
            </div>

            <div class="grid">
                <div class="metric">
                    <div class="metric-label">Instancia / Contenedor</div>
                    <div class="metric-value">{hostname}</div>
                </div>
                <div class="metric">
                    <div class="metric-label">Runtime</div>
                    <div class="metric-value">Python {py_version} · Flask</div>
                </div>
                <div class="metric">
                    <div class="metric-label">Última carga</div>
                    <div class="metric-value">{deploy_time}</div>
                </div>
            </div>

            <div class="footer">
                <span>Práctica Final · Ciclo Completo DevOps</span>
                <a href="/health" target="_blank">Verificar /health →</a>
            </div>
        </main>
    </body>
    </html>
    """, 200


@app.route("/health")
def health():
  return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)