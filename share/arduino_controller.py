import serial
import json
import time

class ArduinoController:
    def __init__(self, port="COM3", baudrate=9600):  # Mudar porta conforme seu dispositivo
        """Inicializa conexão com Arduino/ESP32"""
        try:
            self.serial_conn = serial.Serial(port, baudrate, timeout=1)
            time.sleep(2)  # Aguardar inicialização
            print(f"Conectado a {port}")
        except Exception as e:
            print(f"Erro ao conectar: {e}")
            self.serial_conn = None
    
    def send_command(self, command, value=None):
        """Envia comando para Arduino"""
        if not self.serial_conn or not self.serial_conn.is_open:
            return False
        
        try:
            message = {"cmd": command, "value": value}
            self.serial_conn.write(json.dumps(message).encode() + b'\n')
            return True
        except Exception as e:
            print(f"Erro ao enviar comando: {e}")
            return False
    
    def send_raw(self, data):
        """Envia dados brutos"""
        if not self.serial_conn or not self.serial_conn.is_open:
            return False
        
        try:
            self.serial_conn.write(data.encode() + b'\n')
            return True
        except Exception as e:
            print(f"Erro: {e}")
            return False
    
    def read_response(self):
        """Lê resposta do Arduino"""
        if not self.serial_conn or not self.serial_conn.is_open:
            return None
        
        try:
            if self.serial_conn.in_waiting > 0:
                line = self.serial_conn.readline().decode().strip()
                return json.loads(line) if line else None
        except Exception as e:
            print(f"Erro ao ler: {e}")
        
        return None
    
    def close(self):
        """Fecha conexão"""
        if self.serial_conn:
            self.serial_conn.close()

# Exemplo de controle
class SmartLabController:
    def __init__(self, arduino_port="COM3"):
        self.arduino = ArduinoController(arduino_port)
    
    def ligar_luz(self, sala="geral"):
        """Comando: JARVIS, liga a luz"""
        pin = {"geral": 13, "teste": 12}
        self.arduino.send_command("led_on", pin.get(sala, 13))
    
    def desligar_luz(self, sala="geral"):
        """Comando: JARVIS, desliga a luz"""
        pin = {"geral": 13, "teste": 12}
        self.arduino.send_command("led_off", pin.get(sala, 13))
    
    def leitura_sensor(self, tipo="temperatura"):
        """Comando: JARVIS, qual é a temperatura?"""
        self.arduino.send_command("read_sensor", tipo)
        time.sleep(0.5)
        return self.arduino.read_response()