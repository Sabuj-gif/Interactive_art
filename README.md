# RFID Art Project

This project runs different Sense HAT artworks depending on which RFID card is scanned.

---

## Project Structure

rfid_art_project/  
│  
├── main.py  
├── rfid_reader.py  
│  
├── art1/  
│   └── run.py  
├── art2/  
│   └── run.py  
├── art3/  
│   └── run.py  
└── art4/  
    └── run.py  

---

## How It Works

1. The Pico with RC522 reads an RFID card and sends its UID to the Raspberry Pi over USB.  
2. `main.py` maps each UID to an artwork (for example `art1/run.py`).  
3. If an artwork is already running, it is stopped.  
4. The new artwork starts and runs until another card is scanned.  

---

## How to Write Your Artwork

Each artwork is a standalone `run.py` file inside its own folder (`art2/run.py`, `art3/run.py`, etc.).  
Follow this pattern:

```python
try:
    while True:
        # Your artwork logic here
        sense.clear(0, 0, 255)   # Example: blue
        time.sleep(1)
        sense.clear()
        time.sleep(1)

except KeyboardInterrupt:
    # Cleanup when stopped by controller
    sense.clear()
```
