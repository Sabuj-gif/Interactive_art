from sense_hat import SenseHat
import time, colorsys, math

sense = SenseHat()
sense.clear()

x, y = 3, 3
locked_pixels = []  
placing = False     
running = True

def hsv_to_rgb(h, s, v):
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return int(r * 255), int(g * 255), int(b * 255)

def draw_scene():
    sense.clear()
    for px, py in locked_pixels:
        sense.set_pixel(px, py, (255, 255, 255)) 
    if placing:
        sense.set_pixel(x, y, (255, 0, 0))    

def set_mirrored(x, y, color):
    coords = [
        (x, y),
        (7 - x, y),
        (x, 7 - y),
        (7 - x, 7 - y),
        (y, x),
        (7 - y, x),
        (y, 7 - x),
        (7 - y, 7 - x),
    ]
    for cx, cy in coords:
        if 0 <= cx < 8 and 0 <= cy < 8:
            sense.set_pixel(cx, cy, color)

def mandala_mode(pixels):
    hue = 0.0
    t = 0
    while True:
        hue = (hue + 0.01) % 1.0
        color = hsv_to_rgb(hue, 1, 1)

        sense.clear()


        dx = int(round(math.sin(t / 10) * 1)) 
        dy = int(round(math.cos(t / 10) * 1)) 

        for px, py in pixels:
            nx, ny = px + dx, py + dy
            if 0 <= nx < 8 and 0 <= ny < 8:
                set_mirrored(nx, ny, color)

        for event in sense.stick.get_events():
            if event.direction == "middle" and event.action == "pressed":
                sense.clear()
                return  

        t += 1
        time.sleep(0.1)

placing = True
draw_scene()

while running:
    for event in sense.stick.get_events():
        if event.action == "pressed":
            if placing:
                if event.direction == "up":
                    y = max(0, y - 1)
                elif event.direction == "down":
                    y = min(7, y + 1)
                elif event.direction == "left":
                    x = max(0, x - 1)
                elif event.direction == "right":
                    x = min(7, x + 1)
                elif event.direction == "middle": 
                    locked_pixels.append((x, y))
                    placing = False
            else:
                if event.direction == "middle":  
                    x, y = 3, 3
                    placing = True

        # If joystick is held --> mandala mode
        if event.action == "held" and event.direction == "middle":
            mandala_mode(locked_pixels)
            locked_pixels = []
            placing = True
            x, y = 3, 3
            draw_scene()

    draw_scene()
    time.sleep(0.05)
