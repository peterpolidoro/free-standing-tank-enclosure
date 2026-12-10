# One monitor with a sheet of bowls over it

The monitor lying face-up and the [bowl sheet](../../parts/bowl-sheet/README.md)
over it, the middle of the bowls over the middle of the lit area. It shows
how the bowls lie over the picture; it does not show how the sheet is
carried, which is what the enclosure's model is to settle.

The frame of the assembly is the monitor's own: the front of the screen is
Z = 0 and faces up, X runs along the display's width, Y along its height.
**The height of the sheet over the screen is a placeholder**
(`over_the_monitor.clearance_over_screen` in the study).

`assembly.json` is written by [the study](../../../studies/bowl-sheet/README.md)'s
script. Change the study, not this file.

```sh
make assembly KEY=monitor-with-bowl-sheet     # one STEP file and one FreeCAD document, in .cache/assemblies/
make open KEY=monitor-with-bowl-sheet         # the FreeCAD window
make picture KEY=monitor-with-bowl-sheet COLOUR=1 VIEWS=iso,+z
make fit KEY=monitor-with-bowl-sheet SUBJECT='BOWL SHEET:1' CLEARANCE=5
```
