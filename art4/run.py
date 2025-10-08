from sense_hat import SenseHat
import time

sense = SenseHat()
#sense.low_light = True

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

WIDTH, HEIGHT = 8, 8
TILT_THRESHOLD = 0.35   # increase if too sensitive
MOVE_DELAY = 0.14       # seconds between moves

# --- helpers ---
def find_start():
    for y, row in enumerate(MAZE):
        for x, c in enumerate(row):
            if c == 'S':
                return [x, y]
    return [1, 1]  # fallback

def in_bounds(x, y):
    return 0 <= x < WIDTH and 0 <= y < HEIGHT

def is_wall(x, y):
    return MAZE[y][x] == '#'

def is_finish(x, y):
    return MAZE[y][x] == 'F'

def draw_maze(ball):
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
    sense.set_pixels(pixels)
    sense.set_pixel(ball[0], ball[1], BALL)

def tilt_to_step():
    raw = sense.get_accelerometer_raw()
    x = raw['x']
    y = raw['y']

    # map to -1, 0, or +1 using threshold
    dx = 1 if x >  TILT_THRESHOLD else (-1 if x < -TILT_THRESHOLD else 0)
    dy = 1 if y >  TILT_THRESHOLD else (-1 if y < -TILT_THRESHOLD else 0)

    # prefer single-axis movement to avoid diagonal jumps
    if abs(x) > abs(y):
        dy = 0
    else:
        dx = 0

    return dx, dy

def try_move(ball, dx, dy):
    if dx == 0 and dy == 0:
        return ball
    nx = ball[0] + int(dx)
    ny = ball[1] + int(dy)
    if not in_bounds(nx, ny):
        return ball
    if not is_wall(nx, ny):
        return [nx, ny]
    return ball

# --- main ---
ball = find_start()
last_move = 0.0

try:
    draw_maze(ball)
    while True:
        now = time.time()
        if now - last_move >= MOVE_DELAY:
            dx, dy = tilt_to_step()
            new_ball = try_move(ball, dx, dy)
            if new_ball != ball:
                ball = new_ball
                draw_maze(ball)
                if is_finish(ball[0], ball[1]):
                    sense.show_message("WIN!", scroll_speed=0.06, text_colour=(0,255,120))
                    ball = find_start()
                    draw_maze(ball)
            last_move = now
        time.sleep(0.01)

except KeyboardInterrupt:
    sense.clear()
