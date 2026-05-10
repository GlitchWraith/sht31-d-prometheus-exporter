cp exporter.py /usr/local/bin/
cp systemd/sensors_temp_rh.service /etc/systemd/system/sensors_temp_rh.service

#pip install prometheus-client adafruit-circuitpython-sht31d gpiozero

systemctl daemon-reload
systemctl enable --now sensors_temp_rh.service
systemctl status sensors_temp_rh.service
