# config.py
import os

class Config:
    # Ruta BASE del proyecto (donde está este archivo)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Red Pitaya
    PITAYA_URL = 'http://10.0.32.212/lock_in+pid_harmonic/?type=run#!'
    
    # SR620 - Windows
    SR620_PORT = 'COM6'
    
    # ODP
    ODP_VISA_ADDRESS = 'USB::0x5345::0x1234::2312204::INSTR'
    
    # Parámetros por defecto
    DEFAULT_SETPOINT_CENTER = 100e6
    DEFAULT_SWEEP_RANGE = 1500
    DEFAULT_SWEEP_STEP = 15
    DEFAULT_SETTLE_TIME = 4
    DEFAULT_VOLTAGES = [0.5]
    
    # Carpeta por defecto (relativa a la BASE)
    DEFAULT_DATA_FOLDER = 'datos'
    
    # Servidor web
    WEB_HOST = '0.0.0.0'
    WEB_PORT = 5000