"""The measurements a case design needs from a phone.

Every phones/<phone>/spec.py fills in one PhoneSpec. All values are in
millimetres. "From top" means measured down from the phone's top edge.
"Right side" is the right-hand edge when you look at the screen.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PhoneSpec:
    name: str  # display name, e.g. "Pixel 11 Pro"

    # Body
    height: float
    width: float
    depth: float  # body only, without the camera bump
    corner_radius: float  # corner radius seen from the front

    # Camera bar: a pill ("stadium") shape across the back, centred left-right
    camera_width: float
    camera_height: float
    camera_top: float  # from top, to the top of the bar

    # Buttons on the right side (power + volume), as one span
    buttons_start: float  # from top, just above the first button
    buttons_end: float  # from top, just below the last button

    # Bottom edge: width, centred, that clears USB-C, speaker and microphone
    bottom_ports_width: float

    # Top edge microphone: offset from centre toward the right side
    top_mic_x: float
