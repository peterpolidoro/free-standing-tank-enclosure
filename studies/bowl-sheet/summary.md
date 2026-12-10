# Bowls formed in one sheet: the numbers as they stand

Written by `studies/bowl-sheet/derive.py` from `studies/bowl-sheet/study.json`; do not edit. Change a number in the
study and run `make bowl-sheet`, or ask what would follow with `make bowl-sheet-show SET='NAME=VALUE'`.

**Concept, to try spacings with in the enclosure's model. Nothing is to be made from it before the former, the material and whoever makes the mould are known.**

## A bowl

| | mm | |
| --- | ---: | --- |
| Inside diameter at the rim | 160 | asked for, read as the opening |
| Inside depth | 20 | asked for |
| Draft of the wall | 10° | assumed |
| Radius between floor and wall | 10 | assumed; on the water's side. The mould's is 13.175 |
| Radius at the rim | 6 | assumed; on the water's side. The mould's edge has 2.825 |

| What follows | |
| --- | ---: |
| Flat floor | 136.16 mm across |
| Across the rim's radius, where the flat flange begins | 170.07 mm |
| Water, filled to the rim | 381 ml a bowl, 2.28 l in all |
| Stretch | the surface of a cavity is 1.27 times the flat disc drawn into it |
| Thickness after forming | about 2.5 mm on average in a bowl, from that stretch; least in the corner between floor and wall. The model has the sheet's thickness everywhere |

## The sheet

| | |
| --- | ---: |
| Thickness before forming | 3.175 mm (0.125 in) |
| Trimmed outline | 660.4 × 457.2 mm (26 × 18 in), corners of 6 mm |
| Height, flange to the underside of the floors | 23.175 mm; the floors hang 20 mm below the flange's underside |
| Flat flange outside the outer bowls | 48.51 mm at each end, 57.57 mm at each side |
| Beyond the monitor's body, centred on the lit area | 25.44 mm at each end, 45.13 mm at the nearer side |
| Material | 1075.1 cm³, about 1.28 kg in acrylic (1.19 g/cm³); with water to the rims 3.56 kg |
| Blank | at least 760 × 557 mm (29.9 × 21.9 in): the mould and 25 mm all round for the former's frame, a guess until the former is known |
| From a stock sheet of 36 × 24 in | the blank fits |

## Over the display

The lit area is 589.97 × 332.93 mm. The middle of the sheet lies over its middle, which is 5.48 mm from the middle of the monitor's body.

| | along the length (x) | along the width (y) |
| --- | ---: | ---: |
| Bowls | 3 | 2 |
| Pitch, mm | 196.66 (auto: even; 171.07 to 214.99 fit) | 172.00 (auto: between its two limits; 171.07 to 172.93 fit) |
| Openings inside the lit area, mm | 18.33 | 0.47 |
| Flat between two rim radii, mm | 26.59 | 1.93 |
| Between two openings, mm | 36.66 | 12.00 |

## The mould

| | |
| --- | ---: |
| Plate | 710.40 × 507.20 mm, 38.1 mm thick: the trimmed outline and 25 mm all round |
| Cavities | 6, the space under the bowls, 0.5 % larger: 20.10 mm deep, 18.00 mm of plate under each |
| Radii | 2.84 mm at the edge of a cavity, 13.24 mm in its bottom corner |
| Wall between two cavities of a column | 6.70 mm at the upper face where they are nearest, before the edge radii |
| Wall between two cavities of a row | 31.49 mm at the upper face |
| Vents | 16 in each cavity, 0.8 mm across, on a circle of 149.89 mm in the bottom corner; each met from below by a 4 mm hole that ends 3 mm under the floor |
| Channels in the underside | a ring under each cavity through the feet of its vents, and 2 + 3 straight ones through the middles of the cavities from edge to edge; 6 mm wide, 3 mm deep |
| Volume | 11.18 l: about 8 kg in MDF, 30 kg in aluminium |

## Where the bowls are

In the sheet's frame: the origin is the middle of the bowls in the plane of the flange's underside, x along the length, z up.

| Bowl | x, mm | y, mm |
| --- | ---: | ---: |
| 1 | -196.657 | -86.000 |
| 2 | 0.000 | -86.000 |
| 3 | 196.657 | -86.000 |
| 4 | -196.657 | 86.000 |
| 5 | 0.000 | 86.000 |
| 6 | 196.657 | 86.000 |

In `monitor-with-bowl-sheet` the sheet's origin is 30 mm above the screen, over the middle of the lit area: the floors' undersides are 10 mm above the screen. That height is a placeholder.
