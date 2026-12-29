import os
import socket
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="DevOps Demo App")

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


def format_banner(version: str, host: str) -> str:
    return f"Версия {version} | Сървър: {host}"


@app.get("/", response_class=HTMLResponse)
def home():
    hostname = socket.gethostname()
    banner = format_banner(APP_VERSION, hostname)
    return f"""
    <!DOCTYPE html>
    <html lang="bg">
    <head>
        <meta charset="UTF-8">
        <title>DevOps App v{APP_VERSION}</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 80px;
                background: #f4f6f8;
            }}
            .card {{
                background: white;
                padding: 40px;
                border-radius: 12px;
                display: inline-block;
                box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            }}
            h1 {{ color: #2563eb; }}
            p {{ font-size: 18px; color: #334155; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Приложението работи отлично!</h1>
            <p><strong>{banner}</strong></p>
        </div>
    </body>
    </html>
    """


@app.get("/api/info")
def info():
    return {
        "status": "ok",
        "version": APP_VERSION,
        "host": socket.gethostname(),
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
