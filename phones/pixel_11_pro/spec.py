"""Google Pixel 11 Pro (6.3", not the Pro XL). Sources: research.md in this folder.

Values tagged ESTIMATE were not found in any source and must be checked
against the real phone with calipers.
"""

from casekit.phone import PhoneSpec

PHONE = PhoneSpec(
    name="Pixel 11 Pro",
    height=152.7,  # published
    width=71.9,  # published
    depth=8.4,  # published
    corner_radius=10.5,  # ESTIMATE
    camera_width=57.0,  # ESTIMATE
    camera_height=23.0,  # ESTIMATE
    camera_top=10.0,  # ESTIMATE
    buttons_start=34.0,  # ESTIMATE
    buttons_end=84.0,  # ESTIMATE
    bottom_ports_width=46.0,  # ESTIMATE
    top_mic_x=12.0,  # ESTIMATE
)
