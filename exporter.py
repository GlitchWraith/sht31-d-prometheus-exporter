# IMPORTS
import time

import adafruit_sht31d
import board
from gpiozero import PWMOutputDevice
from micropython import const
from prometheus_client import Gauge, start_http_server

# Setup Sensor
i2c = board.I2C()
sensor = adafruit_sht31d.SHT31D(i2c)

temp_value = Gauge("sensors_env_temp", "Air enviroment temp from sensor +- 0.3")
temp_value.set_function(lambda: sensor.temperature)

rh_value = Gauge("sensors_env_rh", "Air Relitive humidity +- 2%")
rh_value.set_function(lambda: sensor.relative_humidity)

fan_pwm_value = Gauge("fan_pwm_value", "Fan PWM %")
fan_pwm_value.set_function(lambda: fan.value)

# Setup Fan Speed
fan = PWMOutputDevice(18)

min_fanspeed_pwm = 30

min_fanspeed_temp = 15

max_fanspeed_pwm = 100
max_fanspeed_temp = 38


def pwm_value(min_pwm, min_temp, max_pwm, max_temp, sensor_temp):
    sensor_temp = int(sensor_temp)
    if sensor_temp < min_temp:
        return min_pwm / 100
    if sensor_temp > max_temp:
        return max_pwm / 100
    ratio = min_pwm / max_pwm

    curve = (sensor_temp - ratio) * (sensor_temp + ratio)
    curve = curve / (1.5 * min_temp)
    pwm_output = curve + (min_temp / 2) + 13

    return pwm_output / 100


if __name__ == "__main__":
    # Setup Endpoint
    start_http_server(9001)
    while True:
        time.sleep(2)
        fan.value = pwm_value(
            min_fanspeed_pwm,
            min_fanspeed_temp,
            max_fanspeed_pwm,
            max_fanspeed_temp,
            sensor.temperature,
        )
#    fan.value = 0
#    print(" Init Done ")
#    while True:
#        if fan.value > 0.05:
#            fan.value = 0
#        print(fan.value)
#        time.sleep(5)
#        fan.value = fan.value +0.1
#        print(fan.value)
