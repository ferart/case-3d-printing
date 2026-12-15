# Google Pixel 11 Pro: measurements for the case

Researched 2026-12-15. This is the 6.3" Pixel 11 Pro, not the Pro XL.

Google's own spec page could not be opened from the build environment, so the
"published" numbers below are taken from spec sites and reviews that agree
with each other. Nothing here was measured on a real phone.

## Published

| Measurement | Value | Sources |
|---|---|---|
| Height | 152.7 mm | GSMArena, Wikipedia, TechRadar review, GSMchoice |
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

## Not found: estimates to verify with calipers

No source gave these. The values are guesses based on the general layout of
the Pixel 9 Pro / 10 Pro design. Each one is a named field in
`phones/pixel_11_pro/spec.py`.

| Field | Estimate | What to measure |
|---|---|---|
| `corner_radius` | 10.5 mm | Corner radius of the phone seen from the front |
| `camera_width` | 57 mm | Camera bar width |
| `camera_height` | 23 mm | Camera bar height |
| `camera_top` | 10 mm | Top edge of the phone to the top of the camera bar |
| `buttons_start` / `buttons_end` | 34 / 84 mm | Top edge of the phone to just above the power button and just below the volume rocker (right side) |
| `bottom_ports_width` | 46 mm | Width needed to clear USB-C, speaker and microphone on the bottom edge |
| `top_mic_x` | 12 mm right of centre | Position of the microphone hole on the top edge |

Also to confirm on the phone: that both buttons are on the right side, and
whether there is anything on the left side or top edge that needs an opening
(SIM tray, antenna window).

## Sources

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
