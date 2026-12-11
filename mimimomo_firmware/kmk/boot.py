"""USB configuration for mimimomo KMK.

Keep keyboard HID enabled for KMK and enable USB-MIDI.
Mouse and consumer-control endpoints are disabled to keep the USB
configuration lean. Storage and serial console remain enabled for recovery.
"""
from kmk.bootcfg import bootcfg

bootcfg(
    keyboard=True,
    midi=True,
    mouse=False,
    consumer_control=False,
    cdc_console=True,
    storage=True,
)
