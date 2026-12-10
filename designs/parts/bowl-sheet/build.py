"""Bowls formed in one sheet: a flat sheet of clear plastic with a shallow bowl drawn down into it at every seat.

The sheet is carried by its flat part, the flange, and the bowls hang below
it. It is the part as designed, with the sheet's thickness everywhere; a
formed part is thinner where the sheet was stretched, most in the corner
between a bowl's floor and its wall.

The frame: the origin is the middle of the bowls, in the plane of the
flange's underside, which is the face that rests on the supports and on the
mould. Z points up, out of the bowls' openings; X runs along the columns of
bowls and Y along the rows. The flange lies between Z = 0 and Z = thickness;
the underside of a bowl's floor is at Z = -(inside depth).

`section(parameters)` gives the section of one bowl in the plane through its
axis, as (radius, height) pairs, out to the radius at which a bowl is joined
to the flat sheet; the study's script works the checks and the volumes out
from it. `build(parameters)` returns the solid and touches no file:
mechanical-cad/tools/build_part.py calls it and writes part.step,
receipt.json and facts.json beside this file.

The solid is put together without cutting or joining anything at a curved
face: each bowl is one section turned about its axis, a disc with a bowl in
it, and the flat sheet has a round hole of that disc's size at every seat.
A bowl meets the sheet at the wall of its hole, where both are flat.
"""


def section(parameters):
    """The corners of one bowl's section before they are rounded, and the radius that rounds each.

    The upper surface, which the water touches, runs floor, wall, flange:
    (0, t - depth), a1, a2, (reach, t). The lower surface, which the mould
    touches, is the same line moved by the thickness: (reach, 0), b2, b1,
    (0, -depth). Rounding a1 with the floor's radius and b1 with that radius
    plus the thickness, and a2 with the rim's radius and b2 with that radius
    less the thickness, gives arcs about the same two centres, so the sheet
    has one thickness all the way.
    """
    from math import cos, radians, tan

    asked, assumed, sheet = parameters["requested_mm"], parameters["assumed_mm"], parameters["sheet_mm"]
    rim, depth = asked["inside_diameter_at_rim"] / 2, asked["inside_depth"]
    t, draft = sheet["thickness"], radians(assumed["wall_draft_deg"])
    floor_radius, rim_radius = assumed["floor_corner_radius"], assumed["rim_radius"]
    reach = parameters["layout_mm"]["cell_radius"]
    if not 0 <= draft < radians(60):
        raise ValueError("the wall's draft is between 0 and 60 degrees")
    if rim_radius < t:
        raise ValueError("the rim's radius cannot be smaller than the sheet is thick: the mould's edge would have none")
    turn = tan((radians(90) - draft) / 2)          # a radius r takes r * turn of each line it joins
    floor_corner = rim - depth * tan(draft)        # where the inside of the wall would meet the floor
    if floor_corner - floor_radius * turn <= 0:
        raise ValueError("the floor's corner radius leaves no flat floor")
    if (floor_radius + rim_radius) * turn > depth / cos(draft):
        raise ValueError("the wall is too short for its two radii")
    if reach <= rim + rim_radius * turn:
        raise ValueError("a bowl is joined to the flat sheet inside the radius at its rim")

    def under(z):
        """How far from the axis the lower surface of the wall is at a height."""
        return rim - (t - z) * tan(draft) + t / cos(draft)

    upper = [(0.0, t - depth), (floor_corner, t - depth), (rim, t), (reach, t)]
    lower = [(reach, 0.0), (under(0.0), 0.0), (under(-depth), -depth), (0.0, -depth)]
    radii = {1: floor_radius, 2: rim_radius, 5: rim_radius - t, 6: floor_radius + t}
    return upper + lower, radii


def build(parameters):
    from math import pi

    from build123d import Align, Axis, Cylinder, Plane, Polygon, Pos, Rectangle, RectangleRounded, extrude, fillet, revolve

    if parameters["units"] != "mm":
        raise ValueError("the dimensions are expected in millimetres")
    sheet, where = parameters["sheet_mm"], parameters["layout_mm"]
    t, reach, seats = sheet["thickness"], where["cell_radius"], where["bowls"]

    def same(volume, expected, what, relative=1e-6):
        if abs(volume - expected) > relative * abs(expected):
            raise ValueError(f"{what}: the kernel gives {volume:.4f} mm3 where {expected:.4f} mm3 was expected")

    # One bowl: its section, rounded, turned about its axis. It is a disc of the sheet with the bowl in it.
    corners, radii = section(parameters)
    face = Polygon(*corners, align=None)
    for index, radius in sorted(radii.items()):
        if radius <= 0:
            continue                       # a rim radius equal to the thickness leaves a sharp edge underneath
        x, y = corners[index]
        vertex = min(face.vertices(), key=lambda v: (v.X - x) ** 2 + (v.Y - y) ** 2)
        face = fillet(vertex, radius)
    # The section is drawn in a plane's own x and y; in the plane XZ those are the radius and the height.
    bowl = revolve(Plane.XZ * face, Axis.Z)

    # The flat sheet, with a hole for each of those discs.
    corner = sheet["corner_radius"]
    outline = RectangleRounded(sheet["length"], sheet["width"], corner) if corner > 0 else Rectangle(sheet["length"], sheet["width"])
    plate = extrude(outline, amount=t)
    whole = plate.volume
    same(whole, (sheet["length"] * sheet["width"] - (4 - pi) * corner ** 2) * t, "the flat sheet")
    plate -= [Pos(x, y, -1) * Cylinder(reach, t + 2, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in seats]
    same(plate.volume, whole - len(seats) * pi * reach ** 2 * t, "the flat sheet with its holes")

    solid = plate + [Pos(x, y, 0) * bowl for x, y in seats]
    same(solid.volume, plate.volume + len(seats) * bowl.volume, "the bowls in the sheet")
    if len(solid.solids()) != 1:
        raise ValueError(f"the bowls and the sheet became {len(solid.solids())} solids where one was expected")
    return solid
