# IMPORTS
import board
import adafruit_sht31d
from prometheus_client import start_http_server, Gauge
import time

# Setup Sensor
i2c = board.I2C()
sensor = adafruit_sht31d.SHT31D(i2c)

temp_value = Gauge('sensors_env_temp', 'Air enviroment temp from sensor +- 0.3')
temp_value.set_function(lambda: sensor.temperature)

rh_value = Gauge('sensors_env_rh', 'Air Relitive humidity +- 2%')
rh_value.set_function(lambda: sensor.relative_humidity)


if __name__ == '__main__':
    # Setup Endpoint
    start_http_server(9001)
    while True:
        time.sleep(300)
