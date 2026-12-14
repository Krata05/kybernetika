from machine import Pin
import time

zelena_cesta = Pin(13, Pin.OUT)
zluta_cesta = Pin(12, Pin.OUT)
cervena_cesta = Pin(11, Pin.OUT)

tlacitko = Pin(15, Pin.IN, Pin.PULL_UP)

zelena_chodec = Pin(16, Pin.OUT)
cervena_chodec = Pin(17, Pin.OUT)

cervena_cesta.off()
zluta_cesta.off()
zelena_chodec.off()
cervena_chodec.on()
zelena_cesta.on()

while True:
    stisk = tlacitko.value()
    if stisk == 0:
        zelena_cesta.off()
        zluta_cesta.on()
        time.sleep(2)

        zluta_cesta.off()
        cervena_cesta.on()
        time.sleep(1)

        cervena_chodec.off()
        zelena_chodec.on()
        time.sleep(5)

        zelena_chodec.off()
        cervena_chodec.on()
        time.sleep(3)

        zluta_cesta.on()
        time.sleep(1)

        cervena_cesta.off()
        zluta_cesta.off()
        zelena_cesta.on()
