# Deny Everything

![python](https://img.shields.io/badge/python-3.13-blue)
![output](https://img.shields.io/badge/output-1024x1024%20PNG-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)

One editorial cartoon: a golden retriever enthroned in the middle of a
sofa cushion that has well and truly exploded — torn halves slumped
either side of him, white stuffing everywhere, a drift of it settled on
his head like a toupee, one paw raised palm-out to stop any questions,
eyes glancing away with unshakeable calm. Nothing happened here.

`render.py` draws the picture deterministically with Pillow at 2x and
downscales it to `entry.png` (1024x1024). No fonts, no external assets,
every tuft of stuffing seeded. `main.py` is standard-library only: it
copies `entry.png` to `/output/entry.png`.
