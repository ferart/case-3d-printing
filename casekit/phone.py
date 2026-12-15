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

    # Camera bump on the back
    camera_width: float
    camera_height: float
    camera_top: float  # from top, to the top edge of the bump
    # Buttons as (start, end) spans measured from top. Neighbouring buttons
    # can share one span.
    right_buttons: tuple[tuple[float, float], ...]

    # Bottom edge: width, centred, that clears USB-C, speaker and microphone
    bottom_ports_width: float

    left_buttons: tuple[tuple[float, float], ...] = ()
    # Bump corner radius. None means a pill shape (radius = half the height).
    camera_corner_radius: float | None = None
    # Bump centre, offset from the phone's centre toward the right side.
    # Remember right is as you look at the screen: a bump that is on the left
    # when you look at the back has a positive offset.
    camera_x: float = 0.0
    # Top edge microphone: offset from centre toward the right side, or None.
    top_mic_x: float | None = None
