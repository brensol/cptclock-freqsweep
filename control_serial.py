import serial

class SR620_serial:

    def __init__(self,port='ASRL/dev/ttyUSB0::INSTR'):
        self.port = port 
        self.idn = ''
        self._connect()
        
    def _connect(self):
        self._ser = serial.Serial(self.port,baudrate=9600,parity='N',stopbits=1)
        self.idn = self.cmd('*IDN?')
        return self.connected
    
    def cmd(self,txt):
        self._ser.write(f'{txt}\r\n'.encode())
        #sleep(0.1)
        return self._ser.readline().decode().strip()
    
    def one_val(self):
        return float(self.cmd("STRT;*WAI;XAVG?"))

    def __repr__(self):
        return 'SR620_serial'
        
    @property
    def connected(self):
        "avisa si está conectado"
        return not self._ser.closed
    
    def __del__(self):
        if not self._ser.closed:
            self._ser.close()
