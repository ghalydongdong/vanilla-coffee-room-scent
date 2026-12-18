#!/usr/bin/env python3
"""u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557 entry."""
from pathlib import Path
PARTS=['Velvet Nightcap — vanilla-coffee room scent (room only, never skin)\nYou need: 500 ml water, 14 g coarsely cracked coffee beans, 2 tsp vanilla extract, 10 g dark brown sugar, 1 cinnamon stick (3 g), 4 g orange peel, 1 pinch salt.\n1. Warm everything in a small pan to 75°C; do not boil — boiling turns coffee harsh and cooks off the vanilla.\n2. Hold at a bare simmer 12 ', 'minutes, lid ajar, stirring twice.\n3. Rest off the heat 20 minutes, strain into a heatproof bowl, and set it where air moves.\n4. Rewarm 5 minutes whenever the room fades; replace after 24 hours.\nScent: first warm espresso, then vanilla cream and brown-sugar caramel, with cinnamon and orange only as a polished edge — a quiet hotel lobby at 11:47 PM, not a candle shop.']
def emit():
    out=Path("/output/entry.txt"); out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__": emit()
