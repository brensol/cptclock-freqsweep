#!/usr/bin/env bash
# Lanzador rápido de la aplicación.
# Uso: ./run.sh
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

if [ ! -d "venv" ]; then
    echo "Creando entorno virtual (venv)..."
    python3 -m venv venv
fi

source venv/bin/activate
pip install -r requirements.txt
python3 main.py
