from sense_hat import SenseHat
import time

sense = SenseHat()
sense.clear()

# Colors
x = (139, 69, 19)     # dark beige / brown (filled pixel)
i = (245, 245, 220)   # light beige (empty pixel)

# --- Checkered background ---
checkered = []
for y in range(8):
    for x_ in range(8):
        checkered.append(i if (x_ + y) % 2 == 0 else x)

def show_checkered():
    sense.set_pixels(checkered)

# --- Chess pieces pixel art (8x8) ---

pawn = [
x,x,x,i,i,x,x,x,
x,x,i,x,x,i,x,x,
x,i,x,x,x,x,i,x,
x,x,i,x,x,i,x,x,
x,x,i,x,x,i,x,x,
x,i,x,x,x,x,i,x,
i,x,x,x,x,x,x,i,
i,i,i,i,i,i,i,i
]

rook = [
i,x,x,i,i,x,x,i,
i,x,i,i,i,i,x,i,
i,x,x,x,x,x,x,i,
x,i,i,i,i,i,i,x,
x,i,x,x,x,x,i,x,
x,i,i,i,i,i,i,x,
i,i,x,x,x,x,i,i,
i,i,i,i,i,i,i,i
]

knight = [
x,x,i,i,i,i,i,x,
i,i,x,x,i,i,i,i,
i,x,i,x,x,i,i,i,
i,x,x,x,x,x,x,i,
x,i,i,i,x,x,x,i,
x,x,i,x,x,x,i,x,
x,i,x,x,x,i,x,x,
i,i,i,i,i,i,i,x
]

queen = [
x,i,x,i,i,x,i,x,
i,i,i,i,i,i,i,i,
x,i,i,i,i,i,i,x,
x,x,i,i,i,i,x,x,
x,x,i,i,i,i,x,x,
x,x,i,i,i,i,x,x,
x,x,i,i,i,i,x,x,
x,x,i,i,i,i,x,x
]

# --- Main loop ---
try:
    show_checkered()
    time.sleep(2)

    while True:
        orientation = sense.get_orientation()
        pitch = orientation['pitch']
        roll = orientation['roll']

        # Sensitivity tuned for ~40° tilt
        if 40 < pitch < 80:          # forward
            sense.set_pixels(pawn)
        elif 280 < pitch < 320:      # backward
            sense.set_pixels(rook)
        elif 40 < roll < 80:         # left
            sense.set_pixels(knight)
        elif 280 < roll < 320:       # right
            sense.set_pixels(queen)
        else:
            show_checkered()

        time.sleep(0.1)

except KeyboardInterrupt:
    sense.clear()   # cleanup when terminated by controller
