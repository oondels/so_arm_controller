from scservo_sdk import *

# Configuração da porta serial e instanciando controlador do servo
port = PortHandler("/dev/ttyUSB0")
port.openPort()
port.setBaudRate(1000000)
servo = sms_sts(port)

servo_id = 5

pos = servo.ReadPos(servo_id)
print(f"Posição atual lida do servo {servo_id}: {pos}")

servo.WritePosEx(servo_id, 500, 500, 50)  
print("Comando de movimento enviado para nova posição.")

pos = servo.ReadPos(servo_id)
print(f"Posição atual lida do servo {servo_id}: {pos}")


# Encerra a conexão serial
port.closePort()
