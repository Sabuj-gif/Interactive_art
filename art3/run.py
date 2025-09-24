from sense_hat import SenseHat
import time

sense = SenseHat()

colors = [
    (255, 0, 0),   # red
    (255, 127, 0), # orange
    (255, 255, 0), # yellow
    (0, 255, 0),   # green
    (0, 0, 255),   # blue
    (75, 0, 130),  # indigo
    (148, 0, 211)  # violet
]

try:
    while True:
        for c in colors:
            sense.clear(c)
            time.sleep(0.5)

except KeyboardInterrupt:
    sense.clear()
