from control_serial import SR620_serial
from control_finn import RedPitayaApp, reg_labels
import time

class PI_unpaso:
    
    def __init__(self, setpoint=0,P=0.2,I=0.4, inte_lim=1e20):
        self.setpoint = setpoint
        self.control = 0
        self.inte = 0
        self.P = P
        self.I = I
        self.inte_lim = inte_lim
        
    def aplicar_pi(self, freq):
        err = self.setpoint - freq
        prop = err * self.P
        self.inte = self.inte + err * self.I
        if self.inte > self.inte_lim:
            self.inte = self.inte_lim
        elif self.inte < -self.inte_lim:
            self.inte = -self.inte_lim
        else:
            self.inte = self.inte 
        self.control = prop + self.inte
        return self.control    

class control_freq:
    
    def __init__(self, sr, rp, pi_unpaso, aux):
        self.sr = sr
        self.rp = rp
        self.pi_unpaso = pi_unpaso
        self.tension = 0
        
        if aux == 'aux_A':
            self.aux = 'aux_A'
            self.a = 34.98009516
            self.b = -17398.61557969
            self.pi_unpaso.inte_lim = abs((8190 -self.b)*self.a)
            
        if aux == 'aux_B':
            self.aux = 'aux_B'
            self.a = -1.49899295
            self.b = 923.11293098
            self.pi_unpaso.inte_lim = abs((8190 -self.b)*self.a)
        
    def run(self):
        self.running = True 
        
        while self.running: 
            freq = self.sr.one_val()
            self.freq = freq
            int_val = self.rp.lock.get(self.aux) 
            control = self.pi_unpaso.aplicar_pi(freq) # en freq
            control_int = self.a * control + self.b # int
            output = control_int
            
            if output < -8192:
                output = -8192
            if output > 8191:
                output = 8191
            else:
                output = round(output)
            
            self.rp.lock.set(self.aux, output)
            
            time.sleep(0.1)
                        
    def stop(self):
        self.running = False
