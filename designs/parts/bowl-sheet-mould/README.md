# Bowl sheet mould

The tool the [bowl sheet](../bowl-sheet/README.md) is vacuum formed into: a
plate with a cavity for every bowl. A heated sheet is laid over it and drawn
down; the plate's upper face gives the flange its underside and a cavity
gives a bowl its outside. The side of the sheet that the water touches meets
nothing.

**A concept, like the sheet it follows.** It shows how the tool comes from
the part and what it would be; it is not to be made before the sheet is
settled and whoever makes it and whoever forms the part have seen it.

**Its numbers are in [the study](../../../studies/bowl-sheet/README.md)**
(`studies/bowl-sheet/study.json`, under `mould`; what follows is in
[`summary.md`](../../../studies/bowl-sheet/summary.md) there).
`parameters.json` and `checks.json` here are written from the study by its
script.

## How the vacuum reaches the part

No hose goes to the tool. It stands on the former's table, the sheet seals
round it, and the table draws the air from under the sheet. **A cavity is
shut by the sheet that lies over it, so the air in it has no way out but
through the tool**: unlike a plug, this tool does not form at all without
its vents.

- **Vents.** Small holes round the bottom corner of every cavity, which the
  sheet reaches last. They are kept out of the flat floor, where the display
  is seen through, and under a millimetre across so that the sheet does not
  show them. Each is met from below by a wider hole, so that the small hole
  is only a few millimetres long.
- **Channels in the underside.** A vent ends in the underside of the plate.
  Where the plate lies flat on the table the vent would be shut, so a ring
  under each cavity joins the feet of its vents and straight channels
  through the middles of the cavities carry the air to the plate's edges and
  to the table's holes. Standing the tool on mesh does the same.

What this rests on: published guides for the vents, and reasoning for the
channels. None of it has been tried here, and the former has not been looked
at.

## It is built from the sheet

`parameters.json` names the sheet as an input and holds no dimension of it.
`build.py` takes the sheet's solid and

1. finds the space under it: a block whose upper face is the plane of the
   flange's underside, less the sheet, is one piece under the sheet and one
   in every bowl; the first is the tool;
2. enlarges it by the shrinkage allowance, about the middle of the upper
   face;
3. drills the vents and their reliefs;
4. cuts the channels in the underside.

When the sheet changes, `make validate` says this part is to be built again.
Each step holds what the kernel returns to a volume worked out another way
and stops when they differ.

**The tool is larger than the sheet as drawn**, by the allowance: half a
millimetre on a bowl's diameter and a millimetre on the place of an outer
bowl. Laid into the tool in a CAD assembly, the drawn sheet does not fit; a
hot sheet does, and shrinks to the drawn size.

## The frame

The sheet's own: the upper face of the plate is Z = 0, the cavities open
upwards, the origin is the middle of the cavities. The tool stands on the
table as the sheet lies in use; nothing is turned over.

## How it would be made, and what is open

- **Machined, not printed.** It is 710 x 507 mm, larger than a printer's
  plate, and every surface is reached from above by a ball cutter: board
  (MDF, or tooling board, which stands the heat better and leaves a finer
  surface) on a router, or aluminium plate on a mill. 38.1 mm is two boards
  of 3/4 in or one plate of 1.5 in. Which, and on which machine, is not
  decided.
- **The floors.** The underside of a bowl's floor lies on the floor of its
  cavity, and what that surface looks like shows in the clear part. Guides
  advise a fine, even, matt surface over a polished one, which traps air,
  and a warm tool. To be asked of whoever forms the parts.
- **The wall between two cavities of a column** is 6.7 mm at the upper face
  where they are nearest, a rounded crest with 1.9 mm of flat. That follows
  from two rows of 160 mm openings on this display. In aluminium or tooling
  board it stands; in MDF it is the place that chips.
- **The vents** are drilled from above into the reliefs, which are drilled
  from below.
- **The former**: the size of its table and where its holes are, the
  largest tool it takes, whether tools stand on mesh there.

## Building and checking it

```sh
make bowl-sheet                              # everything that follows from the study, built and checked
make part KEY=bowl-sheet-mould               # this part alone, after the sheet
make picture KEY=bowl-sheet-mould VIEWS=iso,below UP=+Z
make section KEY=bowl-sheet-mould CUT=-y=-86.43
```

The checks are: one solid, its size, its volume, every cavity and the plate
under it, a cavity's wall, the plate between two columns and two rows, a
vent that is narrow near the cavity and wide below, the ring channel and the
plate above it, a straight channel and the plate beside it.
