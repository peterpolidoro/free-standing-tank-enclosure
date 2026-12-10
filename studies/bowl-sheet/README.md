# Bowls formed in one sheet: one file of numbers

The [bowl sheet](../../designs/parts/bowl-sheet/README.md), six bowls formed
in one sheet of clear plastic, and the
[mould](../../designs/parts/bowl-sheet-mould/README.md) it is formed into
both follow from [`study.json`](study.json). Change a number there, run one
command, and both parts, their checks and the assembly follow.

It stands beside [the study of single bowls](../bowls/README.md), which
draws the same bowl as a part of its own, standing on a cover sheet in a
frame. The two do not share a file of numbers; this study's script takes a
few functions from that study's.

| | |
| --- | --- |
| [`study.json`](study.json) | **The file to edit.** The bowl, the sheet, how many bowls and how they are spaced, the stock, the mould; and what each number means |
| [`summary.md`](summary.md) | The numbers as they stand, written by the script |
| [`derive.py`](derive.py) | The script. It needs Python and nothing else |

```sh
make bowl-sheet-show SET='pitch_x=180 sheet.length=609.6'   # what would follow, at once; nothing is written
# then edit studies/bowl-sheet/study.json, and:
make bowl-sheet                                             # write, build, check, fit
make open KEY=monitor-with-bowl-sheet                       # look at it in FreeCAD
make bowl-sheet-pictures                                    # the sheet and the mould as pictures, and a section through a row
make bowl-sheet-variant NAME=tight SET='pitch_x=175 sheet.length=609.6'   # the same parts with other numbers, beside the tracked ones
```

`make bowl-sheet-show` needs no CAD and answers in a second; it refuses a
layout that does not fit, with the limit it breaks and the amount.
`make bowl-sheet` takes about a minute. A variant is built as a project of
its own under the ignored `.cache/bowl-sheet-variants/` and leaves the
tracked parts alone.

The files to put into another CAD program are
`designs/parts/bowl-sheet/part.step` and
`designs/parts/bowl-sheet-mould/part.step`.

## What can be changed

- **The bowl**: the opening and the depth (asked for), the wall's draft, the
  radius at the floor, the radius at the rim.
- **The sheet**: its thickness and its trimmed outline.
- **How many and where**: columns and rows about the middle of the sheet. A
  pitch of `"auto"` spaces the bowls evenly over the lit area where the
  limits allow it, and otherwise half way between the smallest pitch the rim
  radii need and the largest that keeps the openings over the picture. A
  number in its place is taken as given, and refused if it breaks a limit.
- **The limits**: how far inside the lit area an opening has to stay, the
  least flat between two rims, the least flat flange to the trimmed edge.
- **The mould**: the shrinkage allowance, the plate's thickness and margin,
  the vents, the channels.

The monitor is not part of the study: its lit area and its outline are read
from `designs/parts/aw2725q-monitor/interface.json`.

## Who writes what

`derive.py` is the one writer of the `parameters.json`, `checks.json` and
`interface.json` of `bowl-sheet`, the `parameters.json` and `checks.json` of
`bowl-sheet-mould`, `designs/assemblies/monitor-with-bowl-sheet/assembly.json`
and `summary.md`. Do not edit those; each says so. The programs (`build.py`)
and the README files are written by hand, and `mechanical-cad`'s build
command writes each `part.step`, `receipt.json` and `facts.json`.
