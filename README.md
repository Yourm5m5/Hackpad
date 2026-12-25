# Hackpad —3-Key Media Macropad

Hackpad is an ultra-compact, custom-built 3-key mechanical macropad powered by the **Seeed Studio XIAO RP2040** and running **KMK Firmware**. It features custom Tap Dance functionality, allowing you to seamlessly control volume, track navigation, and media playback with only three physical switches.

---

## Features

* **Compact Form Factor:** Designed around the tiny Seeed XIAO RP2040 footprint.
* **Tap Dance Controls:** Get 6 different media functions out of just 3 physical keys.
* **Premium Build Hardware:** Uses durable M3 heatset inserts for a robust, reusable 3D-printed case assembly.
* **Custom PCB Design:** Clean, reliable hardware routing (no messy hand-wiring birds-nests!).

---

## Design & Gallery

### Render of Macropad
![Render of Macropad](https://github.com/user-attachments/assets/31a828e8-2b13-4715-b19d-785a1a69d9b7)

### 3D Model of Case
![3D model of Case](https://github.com/user-attachments/assets/404f1bad-b3b0-47c0-9345-67d14bc2bc9d)

### PCB Layout
![PCB layout](https://github.com/user-attachments/assets/df20df70-f5af-4cbe-b86b-80ac6ba3b6a2)

### Schematic Diagram
![Schematic](https://github.com/user-attachments/assets/4b82a4d8-8efa-4747-b0eb-5d2521c19c76)

---

## Bill of Materials (BOM)

| Component | Description | Estimated Price (AUD) | Estimated Price (USD) | Link |
| :--- | :--- | :---: | :---: | :--- |
| **Microcontroller** | Seeed XIAO RP2040 Development Board | ~A$16.00 | ~US$10.52 | [Aliexpress](https://www.aliexpress.com/item/1005007427287029.html) |
| **Switches** | MX-style mechanical switches (Linear/Tactile) | ~A$11.00 | ~US$7.24 | [Aliexpress](https://www.aliexpress.com/item/1005008904106530.html) |
| **Keycaps** | Blank DSA Profile PBT Keycaps | ~A$5.00 | ~US$3.29 | [Aliexpress](https://www.aliexpress.com/item/1005002976015114.html) |
| **Screws** | M3 × 16mm socket head screws | ~A$9.00 | ~US$5.92 | [Aliexpress](https://www.aliexpress.com/item/1005005041733771.html) |
| **Threaded Inserts**| M3 × 5mm (OD) × 4mm (L) brass heatset inserts | ~A$5.00 | ~US$3.29 | [Aliexpress](https://www.aliexpress.com/item/1005004701945081.html) |
| **PCB** | Custom PCB, 5 pcs + shipping (JLCPCB) | ~A$18.00 | ~US$11.84 | [JLCPCB](https://jlcpcb.com) |
| **3D printing** | PLA filament, ~40 g of a 1 kg roll (top + bottom case) | ~A$2.00 | ~US$1.32 | [Aliexpress](https://www.aliexpress.com/item/1005006789571723.html) |
| **Total** | | **~A$66.00** | **~US$43.42** | |

---

## Default Keymap Layout (Tap Dance)

Thanks to KMK's `TapDance` module, every switch has two distinct functions based on how many times you press it:

| Switch | Single Tap Action | Double Tap Action |
| :---: | :--- | :--- |
| **Key 1** | 🔇 Mute / Unmute | Play / Pause Video |
| **Key 2** | 🔊 Volume UP | kip Forward (Next Track) |
| **Key 3** | 🔉 Volume DOWN |  Skip Backward (Previous Track) |

---

## Software & Firmware Setup

The Hackpad runs on **CircuitPython** paired with the **KMK Keyboard Firmware framework**. 

### 1. Flash CircuitPython
1. Download the latest `.uf2` stable firmware for the **Seeed XIAO RP2040** from [circuitpython.org](https://circuitpython.org/downloads).
2. Connect your XIAO to your computer while holding down the **BOOT** button.
3. A new flash drive named `RPI-RP2` will appear. Drag and drop the downloaded `.uf2` file onto it.
4. The board will reboot automatically as a USB drive named **`CIRCUITPY`**.

### 2. Install KMK Library
1. Download the KMK Firmware source code from the official [KMK GitHub Repository](https://github.com/KMKfw/kmk_firmware).
2. Copy the folder named `kmk` from the ZIP directly onto your `CIRCUITPY` drive root.

### 3. Add the Configuration Script
Save the following production code to your `CIRCUITPY` drive as **`code.py`**:

```python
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
```


