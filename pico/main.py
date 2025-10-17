from machine import Pin
from mfrc522 import MFRC522
import utime

# ---------------------------------------------------------
# Pin configuration for the Raspberry Pi Pico
# ---------------------------------------------------------
# These GPIO numbers correspond to the SPI interface
# connected to the MFRC522 RFID reader module.
SCK  = 2   # Serial Clock
MOSI = 3   # Master Out Slave In
MISO = 4   # Master In Slave Out
RST  = 0   # Reset pin for the RFID module
CS   = 5   # Chip Select (SDA on some MFRC522 boards)

# ---------------------------------------------------------
# Initialize the RFID reader
# ---------------------------------------------------------
# The MFRC522 constructor sets up SPI communication and
# prepares the module for operation. The baudrate and SPI ID
# must wiring and MicroPython setup.

rfid = MFRC522(
    sck=SCK,
    mosi=MOSI,
    miso=MISO,
    rst=RST,
    cs=CS,
    baudrate=1000000,  # 1 MHz SPI clock
    spi_id=0           # use SPI0 on the Pico
)

# Enable the antenna (required before any tag can be read)
rfid.antenna_on()

print("RFID reader ready")

# ---------------------------------------------------------
# Main loop: continuously scan for RFID tags
# ---------------------------------------------------------
last_uid = None  # used to avoid printing the same UID repeatedly

while True:
    # Send a "request" command to check for nearby tags
    (stat, tag_type) = rfid.request(rfid.REQIDL)

    if stat == rfid.OK:
        # Perform anti-collision detection (retrieve unique ID)
        # The argument PICC_ANTICOLL1 specifies the first cascade level.
        (stat, uid) = rfid.anticoll(rfid.PICC_ANTICOLL1)

        # If a tag was successfully read and it’s not the same as the last one:
        if stat == rfid.OK and uid != last_uid:
            # Print the UID as comma-separated integers (e.g., 123,45,67,89)
            print(",".join(str(x) for x in uid))

            # Store UID to prevent repeated reads of the same card
            last_uid = uid

            # Small delay to prevent flooding the serial output
            utime.sleep(0.5)

