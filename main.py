import time
from scservo_sdk import *

# Configuração da porta serial e instanciando controlador do servo
port = PortHandler("/dev/ttyUSB0")
port.openPort()
port.setBaudRate(1000000)
servo = sms_sts(port)
servo_id = 5

pos0, comm0, err0 = servo.ReadPos(servo_id)
print(f"Antes: pos={pos0} comm={comm0} err={err0}")

goal = 1000
speed = 500
acc = 50

ret = servo.WritePosEx(servo_id, goal, speed, acc)  
print("WritePosEx retorno:", ret)

time.sleep(1)  # Aguarda o servo completar o movimento

pos, comm, err = servo.ReadPos(servo_id)
print(f"Depois: pos={pos} comm={comm} err={err}")


# Encerra a conexão serial
port.closePort()
