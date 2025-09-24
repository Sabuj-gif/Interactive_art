from sense_hat import SenseHat
import time

sense = SenseHat()

try:
    while True:
        sense.clear(255, 0, 0)   # red
        time.sleep(1)
        sense.clear(0, 0, 0)     # off
        time.sleep(1)

except KeyboardInterrupt:
    sense.clear()
