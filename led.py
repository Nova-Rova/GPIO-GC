from gpiozero import LED
from time import sleep
from gpiozero import Device
print(Device.pin_factory)
print("================")
led = LED(3)

while True:
    led.on()
    sleep(0.1)
    led.off()
    sleep(0.1)
