"""Apple iPhone 16 Pro Max. Sources: research.md in this folder.

Every value comes from Apple's official dimensional drawing, except the
camera corner radius, which the drawing does not state.
"""

from casekit.phone import PhoneSpec

PHONE = PhoneSpec(
    name="iPhone 16 Pro Max",
    height=163.03,
    width=77.58,
    depth=8.25,
    corner_radius=12.8,  # fitted to the corner profile points in the drawing
    # Camera plateau: 1.04 to 45.22 mm across and 1.04 to 46.54 mm down from
    # the top-left corner of the back.
    camera_width=44.18,
    camera_height=45.50,
    camera_top=1.04,
    camera_corner_radius=11.0,  # ESTIMATE
    camera_x=15.66,  # 38.79 (centre) - 23.13 (plateau centre)
    # Right: side button 46.5-64.2. Camera Control with Apple's 25 mm keepout,
    # 99.1-124.1. Each span has a little extra room.
    right_buttons=((45.0, 66.0), (98.0, 125.5)),
    # Left: Action button 30.6-37.5, volume up and down 42.6-68.0, as one span.
    left_buttons=((29.0, 70.0),),
    # Bottom features run from 20.1 to 62.0 mm across the 77.58 mm width.
    bottom_ports_width=48.0,
    top_mic_x=None,  # nothing on the top edge
)
