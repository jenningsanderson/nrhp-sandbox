#!/usr/bin/env python3
"""MANUAL bespoke: House at 714 North Tracy, Bozeman (87002315).
Read nomination text + viewed Photos p.1 (caption p.2: looking NW, but the
lit side + door position read as camera SW looking NE; handedness flagged).
Evidence: c.1870 Greek Revival, moved 1946, gable end faces street, roof
axis perpendicular to street; detached two-story rectangular frame house,
shiplap siding with corner boards, concrete foundation, brown asbestos
shingle gable roof, returning boxed eaves, flat roof over entranceway,
offset 4-panel front door with tripart glass transom and sidelights,
six-over-six double-hung windows both stories, one central metal
stovepipe (photo shows two thin pipes on ridge -- photo followed),
~five very small new casements on north elevation. Photo adds: 3-bay west
front (door south bay, two windows ground + two above, none over door),
south side tall ground windows + small upper windows, white trim/corner
boards, dark weathered shiplap in shade / pale grey in sun.
Footprint Overture/OSM rectangle 12.61 x 7.31 m, long axis E-W: west
gable front to N. Tracy, ridge E-W. Fits text+photo, used as-is.
Overture ML height 4.69 m is below a two-story eave with these tall
6/6 windows; eave 5.05 m, ridge 7.35 m by photo proportion, flagged."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'a03ef25d-28d6-4863-b5fc-ed4056ce5ccb','version':2,
  'outline':[[-111.03708,45.6871273],[-111.0369178,45.6871264],[-111.0369171,45.6871925],[-111.0370792,45.6871934],[-111.03708,45.6871273]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87002315", "a03ef25d-28d6-4863-b5fc-ed4056ce5ccb"
EAVE, RIDGE = 5.05, 7.35
X0, X1, Y0, Y1 = -6.30, 6.30, -3.65, 3.65   # x E (front W), y N

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    faces = [([X0, Y0], [X1, Y0]), ([X1, Y0], [X1, Y1]),
             ([X1, Y1], [X0, Y1]), ([X0, Y1], [X0, Y0])]  # S,E,N,W
    for a, b in faces:
        B.wall(a, b, 0.45, "roof")                 # concrete foundation
        B.wall(a, b, EAVE, "wall", 0.45)
        B.strip(a, b, EAVE - 0.30, EAVE, "trim", 0.13)   # boxed eave/frieze
    # corner boards with the white trim seen in photo
    for x, y in [(X0, Y0), (X0, Y1), (X1, Y0), (X1, Y1)]:
        B.box("trim", x - 0.09, x + 0.09, y - 0.09, y + 0.09, 0.45, EAVE)
    # gable roof, ridge E-W, gable triangles W (front) + E (rear)
    B.gable(X0, X1, Y0, Y1, EAVE, RIDGE, axis="x", over=0.38, gable_mat="wall")
    # returning boxed eaves: short horizontal returns on both gable ends
    for x, sgn in [(X0, -1), (X1, 1)]:
        for y in (Y0 + 0.55, Y1 - 0.55):
            B.box("trim", min(x, x + sgn * 0.42), max(x, x + sgn * 0.42),
                  y - 0.42, y + 0.42, EAVE - 0.30, EAVE - 0.02)
    # two thin metal stovepipes on ridge (photo; text says one central)
    for x in (-0.6, 2.6):
        g.cylinder("accent", [x, RIDGE - 0.25, 0.0], 0.09, 1.15, segments=8)
        g.cylinder("trim", [x, RIDGE + 0.82, 0.0], 0.14, 0.10, segments=8)

    west = ([X0, Y1], [X0, Y0])   # t: 0 north -> 1 south; door south bay
    # front: door south (t .82) with sidelights + tripart transom, flat canopy
    B.door(west[0], west[1], 0.79, w=1.02, h0=0.45, h1=2.62, transom=False)
    for dt in (-0.115, 0.115):    # sidelights
        B.rect(west[0], west[1], 0.79 + dt, 0.34, 0.75, 2.62, "accent", True, 0)
    B.rect(west[0], west[1], 0.79, 1.72, 2.72, 3.12, "accent", True, 2)  # tripart transom
    dy = Y1 - 0.79 * (Y1 - Y0)
    B.box("roof", X0 - 0.85, X0 + 0.05, dy - 0.92, dy + 0.92, 3.28, 3.42)  # flat entrance roof
    B.box("trim", X0 - 0.85, X0 - 0.73, dy - 0.92, dy + 0.92, 3.02, 3.30)  # canopy fascia
    for sy in (dy - 0.92, dy + 0.92):  # brackets
        B.box("trim", X0 - 0.80, X0 - 0.62, sy - 0.06, sy + 0.06, 2.72, 3.28)
    B.steps(west[0], west[1], 0.79, w=1.7, top=0.45, n=3)
    # front windows: two ground + two upper, none over door (photo)
    for t in (0.18, 0.47):
        B.rect(west[0], west[1], t, 0.92, 1.05, 2.85, "accent", True, 1)   # 6/6 ground
        B.rect(west[0], west[1], t, 0.92, 3.40, 4.82, "accent", True, 1)  # 6/6 upper
    # south side (lit in photo): tall ground windows, small upper windows
    south = ([X0, Y0], [X1, Y0])
    for t in (0.18, 0.48, 0.80):
        B.rect(south[0], south[1], t, 0.88, 1.05, 2.85, "accent", True, 1)
    for t in (0.18, 0.62):
        B.rect(south[0], south[1], t, 0.62, 3.85, 4.65, "accent", True, 1)
    # north side: ~five very small casements (text) + two ground inferred
    north = ([X1, Y1], [X0, Y1])
    for t in (0.14, 0.32, 0.50, 0.68, 0.86):
        B.rect(north[0], north[1], t, 0.55, 3.55, 4.25, "accent", True, 0)
    for t in (0.30, 0.70):
        B.rect(north[0], north[1], t, 0.88, 1.05, 2.85, "accent", True, 1)
    # rear east gable: inferred pair upper + door/window ground
    east = ([X1, Y0], [X1, Y1])
    for t in (0.30, 0.70):
        B.rect(east[0], east[1], t, 0.88, 3.45, 4.65, "accent", True, 1)
    B.door(east[0], east[1], 0.68, w=0.95, h0=0.35, h1=2.45, transom=True)
    B.rect(east[0], east[1], 0.28, 0.88, 1.05, 2.85, "accent", True, 1)
    B.steps(east[0], east[1], 0.68, w=1.4, top=0.35, n=2)
    return B

def main():
    B = build()
    write_model(REF, "House at 714 North Tracy", GERS, B,
                [0.72, 0.68, 0.60, 1],   # weathered shiplap (sunlit side, photo)
                [0.37, 0.28, 0.20, 1],   # brown asbestos shingles (text)
                [0.17, 0.20, 0.23, 1],
                EAVE, RIDGE,
                "Manual bespoke from NRHP text + Photos p.1 viewed; Greek Revival "
                "gable-front west, eave 5.05m/ridge 7.35m photo proportion "
                "(Overture ML height 4.69m below two-story eave, flagged). "
                "Footprint 12.61x7.31m used as-is. No generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()
