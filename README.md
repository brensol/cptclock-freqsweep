# Control de Barrido — Red Pitaya + SR620

Aplicación web (Flask + Python) para el control y automatización de barridos de
campo/polarización en un experimento de óptica atómica, usando:

- **Red Pitaya** (módulo Lock-in + PID) para el lock de frecuencia.
- **SR620** (frecuencímetro, comunicación serie) como referencia.
- **Fuente ODP** (comunicación VISA/USB) para el control de campo.

La interfaz web permite iniciar/detener barridos, ver el progreso y los datos
en tiempo real, y guarda los resultados como archivos `.npz`.

## Estructura del proyecto

```
├── main.py              # Punto de entrada: levanta el servidor web
├── config.py             # Configuración (puertos, direcciones, parámetros por defecto)
├── control_finn.py       # Control remoto del módulo Lock-in+PID de la Red Pitaya
├── control_serial.py     # Comunicación serie con el SR620
├── PI_freq.py             # Controlador PI para el lock de frecuencia
├── interfaz/
│   ├── server.py          # Rutas y lógica del servidor Flask
│   └── templates/
│       └── index.html     # Interfaz web
├── requirements.txt
├── run.sh                 # Script para crear el entorno e iniciar la app
└── datos*, sistema_nuevo, 2026*/   # Datos de barridos ya realizados (.npz)
```

## Requisitos

- Python 3.9+
- Hardware conectado: Red Pitaya en la red local, SR620 por puerto serie y
  fuente ODP por USB/VISA (ver `config.py`).

## Instalación

```bash
git clone <URL-DE-TU-REPOSITORIO>
cd PAGINA
python3 -m venv venv
source venv/bin/activate      # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

O simplemente correr:

```bash
./run.sh
```

## Configuración

Antes de correr la app, editar `config.py` con los valores correspondientes
a tu setup:

- `PITAYA_URL`: IP/URL de la Red Pitaya en la red local.
- `SR620_PORT`: puerto serie del SR620 (ej. `COM6` en Windows, `/dev/ttyUSB0` en Linux).
- `ODP_VISA_ADDRESS`: dirección VISA de la fuente ODP.

## Uso

```bash
python3 main.py
```

Esto abre automáticamente el navegador en `http://localhost:5000`, desde
donde se puede configurar y lanzar un barrido, y monitorear el progreso en
tiempo real.

> ⚠️ Esta aplicación necesita el hardware físico conectado (Red Pitaya, SR620,
> fuente ODP) para funcionar: no es una página estática y no puede alojarse
> mediante GitHub Pages, solo el código puede compartirse/versionarse aquí.

## Datos

Las carpetas `datos/`, `datos_nuevabobina/`, `sistema_nuevo/` y las fechas
(`2026_05_22/`, `2026_06_18/`, etc.) contienen resultados de barridos ya
ejecutados, guardados como archivos `.npz`.
