"""mimimomo KMK configuration for the Waveshare ESP32-S3-Zero.

This starter maps the four Kailh switches to USB-MIDI notes.
It is a separate firmware option; do not run it alongside the Arduino sketch.
"""
import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.modules.midi import MidiKeys

keyboard = KMKKeyboard()

# Pin mapping follows the current KiCad ESP32-S3-Zero symbol/pad assignments:
# SW1 -> GPIO4, SW2 -> GPIO43 (TX), SW3 -> GPIO5, SW4 -> GPIO44 (RX).
# GPIO43/44 are also the board's UART0 TX/RX pins; they are used here as
# switch inputs, so UART0 serial communication is not available on those pins.
keyboard.direct_pins = (
    board.IO4,
    board.IO43,
    board.IO5,
    board.IO44,
)

# KMK's MIDI module sends USB-MIDI messages. Install adafruit_midi in CIRCUITPY/lib.
keyboard.modules.append(MidiKeys())

# Four switches send four MIDI notes (middle C, D, E, F).
# MIDI note-off is sent when the switch is released.
keyboard.keymap = [
    [
        KC.MIDI_NOTE(60, 100),
        KC.MIDI_NOTE(62, 100),
        KC.MIDI_NOTE(64, 100),
        KC.MIDI_NOTE(65, 100),
    ]
]

if __name__ == "__main__":
    keyboard.go()
