import socket
import time

import network
import sht31
from machine import I2C, Pin
from wifi import init_net

# time.sleep(10)

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
sensor = sht31.SHT31(i2c, addr=0x44)
led = machine.Pin("LED", machine.Pin.OUT)

led.on()
init_net(led)

time.sleep(2)
led.off()
addr = socket.getaddrinfo("0.0.0.0", 9001)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)
print("listening on", addr)


header = """# HELP sensors_env_temp Air enviroment temp from sensor +- 0.3
# TYPE sensors_env_temp gauge
"""

middle = """
# HELP sensors_env_rh Air Relitive humidity +- 2%
# TYPE sensors_env_rh gauge
"""
# sensors_env_temp 20.666056305790804
# sensors_env_rh 57.58449683375295


while True:
    try:
        led.on()
        cl, addr = s.accept()
        print("client connected from", addr)
        cl_file = cl.makefile("rwb", 0)
        while True:
            line = cl_file.readline()
            if not line or line == b"\r\n":
                break
        temp = "sensors_env_temp " + str(sensor.get_temp())
        rh = "sensors_env_rh " + str(sensor.get_rh())
        response = header + temp + middle + rh
        cl.send("HTTP/1.0 200 OK\r\nContent-type: text/html\r\n\r\n")
        cl.send(response)
        cl.close()
        time.sleep(1)
        led.off()
    except OSError as e:
        cl.close()
        print("connection closed")
        led.off()

# print(sensor.get_rh())
# print(sensor.get_temp())
