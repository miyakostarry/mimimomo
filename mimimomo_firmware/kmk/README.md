# mimimomo KMK firmware

This is an **additional firmware option** for the Waveshare ESP32-S3-Zero.
The original Arduino C++ sketch is retained in the sibling folder and is not
replaced.

## Current scope

- Four mechanical switches are scanned by KMK.
- SW1, SW2, SW3 and SW4 send USB-MIDI notes 60, 62, 64 and 65.
- Notes are released when the corresponding switch is released.
- USB keyboard HID remains enabled because KMK uses it; USB-MIDI is enabled
  through `boot.py`.

The capacitive pads, two slide potentiometers, rotary encoder and RGB LEDs
are **not yet implemented in this KMK configuration**. They must be added
after the PCB pin assignments and the touch-sensing implementation are
validated. The Arduino sketch currently implements only the four-switch
colour selection and one brightness input.

## Install

1. Back up the board's existing firmware and files.
2. Install the official CircuitPython build for **Waveshare ESP32-S3-Zero**:
   https://circuitpython.org/board/waveshare_esp32_s3_zero/
3. Copy the upstream `kmk` package folder from
   https://github.com/KMKfw/kmk_firmware into `CIRCUITPY/lib/kmk`.
4. Install the `adafruit_midi` library from the matching CircuitPython library
   bundle into `CIRCUITPY/lib/adafruit_midi`.
5. Copy this folder's `boot.py` and `code.py` to the root of `CIRCUITPY`.
6. Restart the board and check that the computer detects a USB-MIDI device.
7. Test one switch at a time with a MIDI monitor or DAW.

Use a CircuitPython release compatible with the installed KMK revision.
KMK currently describes itself as being on limited maintenance, so pin the
KMK revision used for a tested build in your project notes.

## Pin mapping caution

The four switch GPIOs above follow the ESP32-S3-Zero symbol pin mapping in
the supplied KiCad project. The old Arduino sketch uses a different set of
GPIOs for SW1 and SW3. Confirm the physical PCB routing and continuity before
flashing either firmware. GPIO43 and GPIO44 are the board's UART0 TX/RX pins.

The supplied KiCad PCB also appears to assign the second slide-potentiometer
and encoder nets to ESP32 module pads that the symbol identifies as power
pads. Resolve that schematic/footprint mapping before implementing those
controls in firmware.

## Important

Arduino and KMK are alternative firmware builds. Flashing CircuitPython
replaces the Arduino application currently stored on the ESP32-S3-Zero.
To return to Arduino, re-upload the `.ino` sketch using the Arduino IDE.
