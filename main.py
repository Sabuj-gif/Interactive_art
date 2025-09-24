import subprocess
import rfid_reader

card_actions = {
    "136,4,103,149,126": "art1/run.py",  # Chess artwork
    "136,4,152,237,249": "art2/run.py",
    "101,254,79,5,209":  "art3/run.py",
    "136,4,122,84,162":  "art4/run.py"
}

print("Main controller ready...")

current_proc = None

while True:
    uid = rfid_reader.read_uid()
    if uid in card_actions:
        art_path = card_actions[uid]
        print("Card:", uid, "-> Launching", art_path)

        # Stop previous artwork if running
        if current_proc and current_proc.poll() is None:
            print("Stopping previous artwork...")
            current_proc.terminate()
            current_proc.wait()

        # Start new artwork
        current_proc = subprocess.Popen(["python3", art_path])

    else:
        print("Unknown card:", uid)

