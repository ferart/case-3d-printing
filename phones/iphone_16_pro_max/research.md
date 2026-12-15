# Apple iPhone 16 Pro Max: measurements for the case

Researched 2026-12-15.

All numbers come from Apple's official dimensional drawing for accessory
makers, dated 2024-09-19:
https://developer.apple.com/download/files/accessories/dimensional-drawings/iphone-16-pro-max.pdf

Apple's tech specs page gives the same body size (163 × 77.6 × 8.25 mm):
https://support.apple.com/en-us/121032

## From the drawing

| Measurement | Value |
|---|---|
| Length | 163.03 mm |
| Width | 77.58 mm |
| Thickness | 8.25 mm |
| Corner profile | Curve starts about 13.75 mm from the corner and passes 3.74 mm from both edges at 45°. A 12.8 mm radius matches it within 0.1 mm. |
| Camera plateau (seen from the back, from the top-left corner) | 1.04 to 45.22 mm across, 1.04 to 46.54 mm down |
| Plateau height above the back glass | 2.05 mm (4.28 mm to the lens glass) |
| Action button (left side) | centre 34.08 mm from top, 6.9 mm long |
| Volume up (left side) | centre 48.23 mm from top, 11.2 mm long |
| Volume down (left side) | centre 62.43 mm from top, 11.2 mm long |
| SIM tray (left side) | centre 90.17 mm from top, 16.3 mm long. No opening made for it. |
| Side button (right side) | centre 55.33 mm from top, 17.7 mm long |
| Camera Control (right side) | centre 111.62 mm from top, 17.1 mm long. Apple asks for a 25 mm long opening. |
| Bottom edge (mics, screws, USB-C, speaker) | from 20.11 to 61.97 mm across the width |
| Top edge | nothing that needs an opening |
| Glass on the front | starts 1.0 mm in from the edge |

Apple's notes for cases that matter here:

- Back of the case no thicker than 2.1 mm, for MagSafe and wireless charging.
- Do not cover the cameras, flash, ports or sensors.
- No metal.

## Not in the drawing

| Field | Estimate | What to measure |
|---|---|---|
| `camera_corner_radius` | 11 mm | Corner radius of the camera plateau where it meets the back glass |
