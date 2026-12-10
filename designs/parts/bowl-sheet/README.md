# Bowl sheet

One clear sheet with a shallow bowl formed into it for every arena: six
bowls over one monitor, where the [single bowls](../bowl/README.md) stood on
a cover sheet in a frame. The sheet is carried by its flat part, the flange,
round its edges; the bowls hang below it over the screen. Spilled water
stays on the sheet.

**A concept, drawn to try spacings with in the enclosure's model** (Peter,
2026-12-10). Nothing is to be made from it before the former, the material
and whoever makes the [mould](../bowl-sheet-mould/README.md) are known.

**Its numbers are in [the study](../../../studies/bowl-sheet/README.md)**
(`studies/bowl-sheet/study.json`; what follows from them is in
[`summary.md`](../../../studies/bowl-sheet/summary.md) there).
`parameters.json`, `checks.json` and `interface.json` here are written from
the study by its script.

## The frame

The origin is the middle of the bowls, in the plane of the flange's
underside: the face that rests on the supports. Z points up, out of the
bowls. X runs along the three columns, which is the monitor's long side, and
Y along the two rows. The flange lies between Z = 0 and the sheet's
thickness; the floors' undersides are at Z = -20.

In place, the origin is over the middle of a monitor's lit area. That is
also the middle of the monitor's mounting holes, so in the enclosure it is
on the axis of the monitor's mount.

## What is drawn and what a formed part is

The model has the sheet's thickness everywhere. A formed part does not: the
flange, which lies on the mould from the start, keeps its thickness, the
floor loses a little, and the corner between floor and wall, which the sheet
reaches last, loses most. The summary gives the average for a bowl from how
much surface the sheet is drawn into; the corner may come out at half to two
thirds of the sheet. None of that changes where anything is in an assembly:
the underside is the mould's surface, and the upper side moves down by what
is lost.

A formed part is also smaller than the mould by what it shrinks, which the
mould allows for.

## Why these numbers

- **Formed into a cavity, not over plugs.** Two rows of 160 mm openings on a
  lit area 333 mm high leave 12 mm between two openings. Over plugs that
  would be a slot 12 mm wide and 20 mm deep between two plugs, which a
  3 mm sheet does not go into; in a cavity mould it is the top of a wall,
  which the sheet only has to lie on. A cavity also keeps the flange at full
  thickness, where the sheet is carried, and leaves the water's side
  untouched by the tool.
- **Thickness, 1/8 in (3.175 mm).** The draw is shallow, a depth of one
  eighth of the opening, so a sheet of this thickness forms easily and
  thins little; thicker sheet takes longer to heat through, on some formers
  from both sides, and follows a radius less closely. The load is small:
  about 2.3 l of water with every bowl full to the rim, 3.6 kg with the
  sheet. A flat acrylic sheet of this outline, carried on all four edges,
  would sag about 4 mm in the middle under that, and more over months as
  acrylic creeps; the bowls stiffen the sheet, by how much has not been
  calculated. If a formed part sags too much, 3/16 in is the next step, or a
  support under the flat between the bowls.
- **The wall and the radii.** 10° of draft is more than a cavity needs to
  let the part go (it shrinks away from the wall) and is kept because a
  leaning wall and a large radius into the floor are what thin the sheet
  least. The radius at the rim cannot be smaller than the sheet is thick:
  the mould's edge is that radius less the thickness.
- **The outline, 26 x 18 in.** The monitor's body is 24.0 in long, so a
  sheet 24 in long has nothing to rest on beyond it. This outline reaches
  25 mm beyond the body at each end and 45 mm at the nearer side, and its
  blank, with the mould's margin and the former's frame, is about
  30 x 22 in: one from a stock sheet of 24 x 36 in. On 18 x 24 in the six
  bowls fit only with the columns pushed together and with no flange beyond
  the monitor's ends.

## What is open

- The former: the largest blank it takes, how thick a sheet it heats, and
  whether from both sides. That decides the blank and may decide the
  thickness.
- The material: extruded acrylic forms more readily than cast; PETG is the
  more forgiving sheet and less stiff and scratches sooner. Acrylic that has
  been formed crazes when it is wiped with alcohol unless it is annealed,
  which matters if the bowls are cleaned that way.
- How clear the floors come out. The underside of a floor touches the
  mould, and what the mould's floor looks like shows in the part.
- How the sheet is carried in the enclosure, and how high over the screens:
  what the model is for.
- The questions for the researcher in
  [`studies/bowls/questions.md`](../../../studies/bowls/questions.md) stand
  for these bowls as well.

## Building and checking it

```sh
make bowl-sheet                           # everything that follows from the study, built and checked
make part KEY=bowl-sheet                  # this part alone
make picture KEY=bowl-sheet VIEWS=iso,below UP=+Z
make section KEY=bowl-sheet CUT=-y=-86    # cut through a row of bowls, as a drawing to scale
```

The checks are: one solid, its size, its volume against the sections' first
moments, the floor of every bowl, the wall of two bowls on both faces, the
flange at the edge and between two columns and two rows.
