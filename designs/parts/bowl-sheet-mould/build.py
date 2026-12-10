"""The mould the bowl sheet is vacuum formed into: a plate with a cavity for every bowl, made from the sheet itself.

A heated sheet is laid over this tool and drawn down into the cavities. The
plate's upper face gives the flange its underside and a cavity gives a bowl
its outside; the side of the sheet that the water touches meets nothing. So
the tool is the space under the sheet, enlarged by what the sheet shrinks as
it cools. It is built against the sheet's solid and has no dimension of the
sheet typed into it: when the sheet changes, this part is reported stale and
built again.

    1. The space under the sheet: a block whose upper face is the plane of
       the flange's underside, less the sheet, is one piece under the sheet
       and one piece inside every bowl. The piece under the sheet is the
       tool.
    2. Enlarged about the middle of the bowls in the plane of the upper
       face, so that face stays where it is. The block is made smaller by as
       much beforehand, so the tool comes out at the size asked for.
    3. Vents: small holes round the bottom corner of every cavity, where the
       sheet arrives last, each met from below by a wider hole.
    4. Channels in the underside: a ring through the feet of the vents of
       every cavity, and straight channels through the middles of the
       cavities from edge to edge. A vent ends in the underside of the
       plate; where the plate lies flat on the former's table the channels
       carry the air from there to the table's own holes and to the plate's
       edge.

The frame is the sheet's: the upper face of the plate is Z = 0, the cavities
open upwards, and the origin is the middle of the cavities. The tool stands
on the former's table as the sheet lies in use.

Every solid the kernel returns is held to a volume worked out another way,
and the build stops when they differ. `plan` works out, without the kernel,
where the vents and channels are and how much they take out of the plate;
the study's script uses it for this part's checks as well.

`build(parameters, inputs)` returns the solid and touches no file.
"""


def plan(tool, seats, circle, rise, floor_depth, size):
    """Where the vents and the channels are, and the volume they take out of the plate, without the kernel.

    Everything is in the tool's frame and at the tool's size: `seats` the
    axes of the cavities, `circle` the radius the vents of a cavity stand on,
    `rise` how high the radius in a cavity's bottom corner reaches above its
    floor, `floor_depth` how far a cavity's floor is below the upper face,
    `size` the plate's length and width. Returns the dimensions that follow
    and `removed_least` and `removed_most`: a vent comes out in the corner's
    radius, between the floor's height and `rise` above it.
    """
    from math import asin, cos, pi, radians, sin, sqrt

    thick, count = tool["plate_thickness"], tool["vent_count"]
    across, land, wide = tool["vent_diameter"], tool["vent_land"], tool["vent_relief_diameter"] / 2
    width, deep = tool["channel_width"], tool["channel_depth"]
    under = thick - floor_depth                       # the plate under a cavity's floor
    if under < 5:
        raise ValueError(f"the plate is {under:.2f} mm thick under a cavity; it needs 5 mm at the least")
    out = {"vent_angles": [360.0 * (k + 0.5) / count for k in range(count)] if count else [],
           "rows": sorted({round(y, 6) for _, y in seats}), "columns": sorted({round(x, 6) for x, _ in seats})}
    vents = [(x + circle * cos(radians(a)), y + circle * sin(radians(a))) for x, y in seats for a in out["vent_angles"]]
    least = most = 0.0
    if count:
        relief = under - land                         # the length of the wide hole, from the underside
        if wide <= across / 2 or land <= 0 or relief <= 0:
            raise ValueError("a relief has to be wider than its vent and end below the cavity's floor")
        if circle * sin(pi / count) <= wide:
            raise ValueError("the vents stand too close together")
        narrow = pi * (across / 2) ** 2
        least += len(vents) * (pi * wide ** 2 * relief + narrow * land)
        most += len(vents) * (pi * wide ** 2 * relief + narrow * (land + rise))
        out.update(wide=wide, relief=relief)
    if width:
        if deep <= 0 or under - deep < 5:
            raise ValueError("the channels leave less than 5 mm of plate under a cavity")
        inner, outer = circle - width / 2, circle + width / 2
        if inner <= width / 2:
            raise ValueError("the channels are wider than a cavity's ring of vents")
        for x, y in seats:                            # a straight channel passes only the rings it goes through the middle of
            if any(1e-4 < abs(y - row) < outer + width for row in out["rows"]) or any(1e-4 < abs(x - col) < outer + width for col in out["columns"]):
                raise ValueError("a straight channel runs into the ring of a cavity it does not pass through the middle of")
        cut = len(seats) * 2 * pi * circle * width * deep                     # the rings
        cut += (len(out["rows"]) * size[0] + len(out["columns"]) * size[1]) * width * deep   # the straight channels
        cut -= len(out["rows"]) * len(out["columns"]) * width ** 2 * deep     # where two straight channels cross

        def strip(r):                                 # the area of a circle of radius r within half the width of a line through its middle, one side
            s = width / 2
            return s * sqrt(r ** 2 - s ** 2) + r ** 2 * asin(s / r)
        cut -= len(seats) * 4 * (strip(outer) - strip(inner)) * deep           # where a straight channel crosses a ring
        if count:
            if deep >= out["relief"]:
                raise ValueError("the channels are deeper than a relief is long")
            if wide > width / 2:
                raise ValueError("a relief is wider than the ring it stands in")
            for vx, vy in vents:
                if any(abs(vy - row) < width / 2 + wide for row in out["rows"]) or any(abs(vx - col) < width / 2 + wide for col in out["columns"]):
                    raise ValueError("a vent stands over a straight channel; another number of vents avoids it")
            cut -= len(vents) * pi * wide ** 2 * deep                         # what a relief and its ring share
        least += cut
        most += cut
    for x, y in seats:
        if abs(x) + circle + width > size[0] / 2 or abs(y) + circle + width > size[1] / 2:
            raise ValueError("a cavity's ring of vents reaches the plate's edge")
    out.update(vents=vents, removed_least=least, removed_most=most)
    return out


def build(parameters, inputs):
    from math import hypot

    from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, revolve, scale

    from mechanical_cad import interfaces

    if parameters["units"] != "mm":
        raise ValueError("the dimensions are expected in millimetres")
    tool, grow = parameters["tool_mm"], 1 + parameters["shrinkage"]["allowance"]
    thick, margin = tool["plate_thickness"], tool["margin"]
    low = (Align.CENTER, Align.CENTER, Align.MIN)
    high = (Align.CENTER, Align.CENTER, Align.MAX)

    def same(volume, expected, what, relative=1e-6):
        if abs(volume - expected) > relative * abs(expected):
            raise ValueError(f"{what}: the kernel gives {volume:.4f} mm3 where {expected:.4f} mm3 was expected")

    # 1. The space under the sheet.
    given = inputs["sheet"]
    sheet = given.build123d()
    box = sheet.bounding_box()
    face = interfaces.feature(given.interface, "support-face")["point"][2]
    if abs(face) > 1e-9:
        raise ValueError("the underside of the sheet's flange is expected in Z = 0")
    axes = sorted((f for f in interfaces.of_kind(given.interface, "axis") if f["id"].startswith("bowl-")),
                  key=lambda f: int(f["id"].split("-")[1]))
    seats = [(f["point"][0], f["point"][1]) for f in axes]
    if not seats:
        raise ValueError("the sheet's interface names no bowl")
    edge = interfaces.feature(given.interface, "floor-under-edge")["point"]
    foot = interfaces.feature(given.interface, "wall-foot-under")["point"]
    length, width = 2 * max(box.max.X, -box.min.X) + 2 * margin, 2 * max(box.max.Y, -box.min.Y) + 2 * margin
    if thick / grow <= -box.min.Z:
        raise ValueError("the plate is not as thick as a bowl is deep")
    block = Box(length / grow, width / grow, thick / grow, align=high)
    pieces = (block - sheet).solids()
    below = (seats[0][0], seats[0][1], (box.min.Z - thick / grow) / 2)       # in the plate, under the first bowl's floor
    under = [s for s in pieces if s.is_inside(below)]
    if len(under) != 1 or len(pieces) != len(seats) + 1:
        raise ValueError(f"expected the space under the sheet and one piece in each of {len(seats)} bowls; "
                         f"found {len(pieces)} pieces, {len(under)} of them under the first bowl")
    same(sum(s.volume for s in pieces) + (sheet & block).volume, block.volume, "the sheet and the space around it")

    # 2. Enlarged about the origin, which lies in the upper face. build123d's scale works in the frame a shape had
    # before it was moved; this shape was not moved.
    solid = scale(under[0], grow)
    same(solid.volume, under[0].volume * grow ** 3, "the tool enlarged")
    reach = solid.bounding_box()
    if max(abs(reach.max.Z), abs(reach.min.Z + thick), abs(reach.size.X - length), abs(reach.size.Y - width)) > 1e-6:
        raise ValueError(f"the tool should be {length:.4f} x {width:.4f} mm and reach from Z = {-thick:.4f} to 0; "
                         f"it is {reach.size.X:.6f} x {reach.size.Y:.6f} mm from {reach.min.Z:.6f} to {reach.max.Z:.6f}")

    # 3 and 4. Vents in the bottom corner of every cavity, and channels under the plate.
    near, far = hypot(edge[0] - seats[0][0], edge[1] - seats[0][1]), hypot(foot[0] - seats[0][0], foot[1] - seats[0][1])
    circle, rise, floor_depth = grow * (near + far) / 2, grow * (foot[2] - edge[2]), -grow * edge[2]
    seats = [(grow * x, grow * y) for x, y in seats]
    found = plan(tool, seats, circle, rise, floor_depth, (length, width))
    across, wide_channel, deep = tool["vent_diameter"], tool["channel_width"], tool["channel_depth"]
    tools = []
    if found["vent_angles"]:
        for x, y in found["vents"]:
            # A vent from below the plate to above the corner's radius, and its relief; both start 1 mm under the plate
            # so that no face of the cut lies in the underside itself.
            tools.append(Pos(x, y, -thick - 1) * Cylinder(across / 2, thick + 1 - floor_depth + rise, align=low))
            tools.append(Pos(x, y, -thick - 1) * Cylinder(found["wide"], found["relief"] + 1, align=low))
    if wide_channel:
        ring = [(circle - wide_channel / 2, -thick - 1), (circle + wide_channel / 2, -thick - 1),
                (circle + wide_channel / 2, -thick + deep), (circle - wide_channel / 2, -thick + deep)]
        ring = revolve(Plane.XZ * Polygon(*ring, align=None), Axis.Z)
        tools += [Pos(x, y, 0) * ring for x, y in seats]
        tools += [Pos(0, y, -thick - 1) * Box(length + 2, wide_channel, deep + 1, align=low) for y in found["rows"]]
        tools += [Pos(x, 0, -thick - 1) * Box(wide_channel, width + 2, deep + 1, align=low) for x in found["columns"]]
    if tools:
        before = solid.volume
        solid -= tools
        removed = before - solid.volume
        if not found["removed_least"] - 1.0 <= removed <= found["removed_most"] + 1.0:
            raise ValueError(f"the vents and channels removed {removed:.4f} mm3; between {found['removed_least']:.4f} and "
                             f"{found['removed_most']:.4f} mm3 was expected")
    if len(solid.solids()) != 1:
        raise ValueError("the vents and channels cut the tool apart")
    return solid
