import sys
import time
from pathlib import Path

# # Add parent directory to path
# sys.path.insert(0, str(Path(__file__).parent))

from mistyPy.Robot import Robot
from mistyPy.Events import Events

misty = Robot("192.168.1.5") #your Robot IP Address

misty.change_led(0, 255, 0)
misty.move_head(0, 0, 0)

misty.start_qr_tag_detector()


def code(data):
    print(data['message']['decodedInfo'])
    if data['message']['decodedInfo'] == 'unknown person': #intruder
        misty.change_led(100, 70, 160)
    else :
        misty.change_led(255, 0, 0)

misty.register_event(event_name='qrtag_event', event_type=Events.QrTagDetection, callback_function=code, keep_alive=True, debounce = 500)

misty.keep_alive()