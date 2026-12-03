from machine import Pin
from time import sleep_ms


LED_PIN = 0
INTERVAL_MS = 500

led = Pin(LED_PIN, Pin.OUT, value=0)

try:
    while True:
        led.on()
        sleep_ms(INTERVAL_MS)
        led.off()
        sleep_ms(INTERVAL_MS)
finally:
    led.off()
