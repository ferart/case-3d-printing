# Google Pixel 11 Pro: measurements for the case

Researched 2026-12-15. This is the 6.3" Pixel 11 Pro, not the Pro XL.

The published sizes are Google's own, and spec sites agree with them. Nothing
here was measured with calipers on a real phone.

## Published

| Measurement | Value | Sources |
|---|---|---|
| Height | 152.7 mm | Google Store, GSMArena, Wikipedia, TechRadar review, GSMchoice |
| Width | 71.9 mm | same |
| Depth (body, without camera bar) | 8.4 mm | same |
| Weight | 204 g | same |
| Frame / back | Aluminium frame, glass back | Kalvo, Gadgets Focus |

Disagreeing sources: PhoneArena and Phone Scoop list 152.4 × 71.1 × 7.6 mm,
which looks like a conversion from inches rounded to one decimal (6.0 × 2.8 ×
0.3 in). Android Headlines lists 152.8 × 72.0 × 8.6 mm, which is the Pixel 10
Pro's size. The model uses 152.7 × 71.9 × 8.4 mm.

Design notes from reviews:

- The shape is almost the same as the Pixel 10 Pro. The camera bar is still a
  stadium (pill) shape, now covered entirely in glass, and described as very
  tall.
- Pixel 10 Pro cases are reported not to fit because of the camera bar change.
- Thickness including the camera bar: about 12.2 mm according to one forum
  post (unverified). The Pixel 10 Pro measured 11.9 mm in Notebookcheck's
  review. So the bar sticks out roughly 3.5–4 mm from the back.

## Measured on Google's product image

Google publishes no drawing with the camera or button positions. These were
measured on 2026-12-15 on the size comparison image from the Google Store buy
page, which shows the backs of the Pro and the Pro XL straight on (1554 × 1243
px). The scale was set with Google's published sizes and agrees in every
direction, so the view is not distorted:

| Check | Pixels | Published | Scale |
|---|---|---|---|
| Pro width | 373 | 71.9 mm | 5.19 px/mm |
| Pro height | 793 | 152.7 mm | 5.19 px/mm |
| Pro XL width | 396.4 | 76.5 mm | 5.18 px/mm |

One pixel is about 0.2 mm, so expect about ±0.3 mm.

| Field | Pixels | Value | Old estimate |
|---|---|---|---|
| `camera_width` (outside of the metal rim) | 338.2 | 65.2 mm | 57 mm |
| `camera_height` (outside of the metal rim) | 125.1 | 24.1 mm | 23 mm |
| `camera_top` | 71.7 | 13.8 mm | 10 mm |
| `corner_radius` (circle fitted to the outline) | 62 | 12.0 mm | 10.5 mm |
| `right_buttons` | 221 / 429 | 42.6 / 82.7 mm, 41 / 84.5 with room | 34 / 84 mm |

The bar is centred: 3.3 mm and 3.4 mm of back are left on its two sides. Both
buttons are on the right side, seen from the screen. Nothing shows on the left.

The first print, made with the old estimates, confirmed that the camera opening
was in the wrong place.

## Compared with another case

"Pixel 11 Pro Bumper Case" by mattjaymac on MakerWorld, measured from its STEP
files on 2026-12-15. The files are not in this repo: the licence does not allow
sharing them. The designer's numbers are not official, but they were made
independently of ours.

| What | That case | Ours |
|---|---|---|
| Camera opening | 65.5 × 24.5 mm | bar measured as 65.2 × 24.1 mm |
| Camera centre, from the top | 25.8 mm | 25.9 mm |
| Inside of the case | 71.7 × 152.5 mm, corner 11.65 mm | 71.5 × 152.3 mm, corner 11.8 mm (Cruz Azul) |
| Button openings, from the top | 42.3–56.0 and 60.6–83.3 mm | 41–84.5 mm, one opening |
| USB-C and both speaker slots | 45.5 mm wide, centred | 46 mm (`bottom_ports_width`) |
| Opening on the top edge | 24.5 mm right of centre | `top_mic_x`, was a 12 mm guess |
| Lip starts closing in | 7.5 mm above the case floor | was 8.4 mm, now 7.5 mm (Cruz Azul) |

Still to confirm on the phone: the top opening, which should be about 11.5 mm
from the right edge, seen from the screen.

## Sources

- https://makerworld.com/en/models/3267657-pixel-11-pro-bumper-case
- https://store.google.com/gb/product/pixel_11_pro_specs?hl=en-GB (body size in mm)
- https://store.google.com/us/config/pixel_11_pro (buy page with the size comparison image)
- https://lh3.googleusercontent.com/ghx5WXDn8XOYjxxeEHSNgbLwoYLTfOhWZmBvDjkDoeoTbxyLjON295nrTRTAv3zXG2pyVzgfxxVf6Je_iDLYnexCcjmogs8w22U=s3000-w3000-e365-rw-v0 (that image, full size)
- https://www.gsmarena.com/google_pixel_11_pro_5g-14801.php
- https://en.wikipedia.org/wiki/Pixel_11_Pro
- https://www.techradar.com/phones/google-pixel-phones/google-pixel-11-pro-review
- https://www.gsmchoice.com/en/catalogue/google/pixel-11-pro/
- https://www.phonearena.com/google-pixel-11-pro-release-date-price-features-news
- https://www.phonescoop.com/phones/phone.php?p=7487
- https://www.androidheadlines.com/google-pixel-11-pro
- https://www.gsmarena.com/google_pixel_11_pro_hands_on-review-2990p2.php
- https://www.sypnotix.com/reviews/google-pixel-11-pro-review
- https://xdaforums.com/t/is-the-p11p-camera-bar-thinner-then-the-p9-or-p10-series.4799870/
- https://www.notebookcheck.net/Google-Pixel-10-Pro-Smartphone-Review-Compact-AI-monster-with-top-cameras.1129342.0.html
