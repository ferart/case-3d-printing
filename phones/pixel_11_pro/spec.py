"""Google Pixel 11 Pro (6.3", not the Pro XL). Sources: research.md in this folder.

Values tagged IMAGE were measured on Google's straight-on product image, to
about 0.3 mm. Values tagged ESTIMATE were not found in any source and must be
checked against the real phone with calipers. Values tagged CASE were read from
another designer's Pixel 11 Pro case, see research.md.
"""

from casekit.phone import PhoneSpec

PHONE = PhoneSpec(
    name="Pixel 11 Pro",
    height=152.7,  # published
    width=71.9,  # published
    depth=8.4,  # published
    corner_radius=12.0,  # IMAGE
    camera_width=65.2,  # IMAGE
    camera_height=24.1,  # IMAGE
    camera_top=13.8,  # IMAGE
    right_buttons=((41.0, 84.5),),  # IMAGE: power + volume, 42.6 to 82.7 plus room
    bottom_ports_width=46.0,  # CASE: its openings span 45.5
    top_mic_x=24.5,  # CASE
)
