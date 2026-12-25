# Hackpad firmware - CircuitPython + KMK
# Each switch is wired straight from a XIAO pin to GND (no matrix, no diodes):
#   SW1 -> D10, SW2 -> D9, SW3 -> D8
import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.extensions.media_keys import MediaKeys
from kmk.modules.tapdance import TapDance

keyboard = KMKKeyboard()

# Direct pins: pressed = pulled LOW to GND, internal pull-ups on
keyboard.matrix = KeysScanner(
    pins=[board.D10, board.D9, board.D8],
    value_when_pressed=False,
    pull=True,
)

keyboard.extensions.append(MediaKeys())

tapdance = TapDance()
tapdance.tap_time = 250          # ms window for a double tap
keyboard.modules.append(tapdance)

# Tap = first key, double tap = second key
MUTE_PLAY = KC.TD(KC.AUDIO_MUTE, KC.MEDIA_PLAY_PAUSE)
VOLUP_NEXT = KC.TD(KC.AUDIO_VOL_UP, KC.MEDIA_NEXT_TRACK)
VOLDN_PREV = KC.TD(KC.AUDIO_VOL_DOWN, KC.MEDIA_PREV_TRACK)

keyboard.keymap = [
    [MUTE_PLAY, VOLUP_NEXT, VOLDN_PREV],
]

if __name__ == "__main__":
    keyboard.go()
