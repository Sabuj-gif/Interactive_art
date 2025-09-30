from sense_hat import SenseHat
import time, random

sense = SenseHat()
sense.low_light = True

WALL  = (0, 70, 180)    # blue
PATH  = (0, 0, 0)       # off/black
START = (0, 180, 0)     # green
FIN   = (200, 0, 0)     # red
BALL  = (255, 200, 0)   # yellow

# '#' = wall, '.' = path, 'S' = start, 'F' = finish
MAZE = [
    "########",
    "#S...#.#",
    "#.##.#.#",
    "#.#..#.#",
    "#.#.##.#",
    "#.#....#",
    "#..#.#F#",
    "########",
]

# Ball position
ball = [1,1]

def draw_maze():
    pixels = []
    for y, row in enumerate(MAZE):
        for x, c in enumerate(row):
            if c == '#':
                pixels.append(WALL)
            elif c == 'S':
                pixels.append(START)
            elif c == 'F':
                pixels.append(FIN)
            else:
                pixels.append(PATH)
    # Draw base maze
    sense.set_pixels(pixels)
    # Draw ball on top
    sense.set_pixel(ball[0], ball[1], BALL)

def move_pixel(dx, dy):
    global ball

    # Clear the previous pixel
    sense.clear()

    # Calculate the new position
    new_x = ball[0] + dx
    new_y = ball[1] + dy

    # Keep the pixel within the 8x8 grid (0-7)
    if new_x < 0:
        new_x = 0
    elif new_x > 7:
        new_x = 7

    if new_y < 0:
        new_y = 0
    elif new_y > 7:
        new_y = 7

    # Update the global x and y to the new position
    ball[0] = new_x
    ball[1] = new_y

try:
    while True:
        acceleration = sense.get_accelerometer_raw()
        x = acceleration['x']
        y = acceleration['y']

        x = round(x, 0)
        y = round(y, 0)

        move_pixel(x, y)
        draw_maze()
        time.sleep(0.1)

except KeyboardInterrupt:
    sense.clear()
