#!/usr/bin/env python3
# main.py
import sys
import os
import webbrowser

sys.path.insert(0, os.path.dirname(__file__))

from interfaz.server import app
from config import Config

if __name__ == '__main__':
    print("=" * 60)
    print("🎛️ Control de Barrido - Red Pitaya + SR620")
    print("=" * 60)
    print(f"\n🌐 Servidor web iniciado en:")
    print(f"   http://localhost:{Config.WEB_PORT}")
    print(f"   http://127.0.0.1:{Config.WEB_PORT}")
    print(f"\n📱 Para acceder desde otro dispositivo en la misma red:")
    print(f"   http://<IP_DE_TU_PC>:{Config.WEB_PORT}")
    print("\n⚠️  Presiona Ctrl+C para detener el servidor\n")
    
    webbrowser.open(f'http://localhost:{Config.WEB_PORT}')
    
    try:
        app.run(
            host=Config.WEB_HOST,
            port=Config.WEB_PORT,
            debug=False,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n\n🛑 Servidor detenido")