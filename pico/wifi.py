import network


def init_net(led):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect("SSID", "PSK")
    print(wlan.ifconfig())
    while not wlan.isconnected() and wlan.status() >= 0:
        print("Waiting to connect:")
        led.toggle()
        time.sleep(1)

    print(wlan.ifconfig())
