import serial

def read_uid(port="/dev/ttyACM0", baud=115200):
    ser = serial.Serial(port, baud, timeout=1)
    while True:
        line = ser.readline().decode().strip()
        if line:
            return line
