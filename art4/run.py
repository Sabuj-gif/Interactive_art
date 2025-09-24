from sense_hat import SenseHat
import time, random

sense = SenseHat()

try:
    while True:
        x = random.randint(0, 7)
        y = random.randint(0, 7)
        color = (random.randint(0, 255),
                 random.randint(0, 255),
                 random.randint(0, 255))
        sense.set_pixel(x, y, color)
        time.sleep(0.1)

except KeyboardInterrupt:
    sense.clear()
