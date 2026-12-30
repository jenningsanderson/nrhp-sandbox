#!/usr/bin/env python3
"""MANUAL bespoke model: Frank Brooder House, Fromberg (92001787).

Read Section 7 (.cache-nrhp-text/92001787.txt) + viewed Photos PDF
pp.1,3,5 (1988 east/front, c.1912 SE elevation, west+north) and
captions. NOT the generic generator; no photo textures.
Evidence: 2.5-story Colonial Revival, square plan, brick English bond
on brick foundation (supplementary listing record), asphalt hipped
roof to central ridge with corbeled brick chimneys at either ridge
end, wide entablature/boxed wall-roof junction, gable on three-sided
pavilion centred on east front (double entry doors, 1/1 sash in
canted sides, window each side second floor, Palladian window in
broken cornice of pavilion gable, paneled sides, shingled gable end),
full-width front porch enclosed 1950s with bands of fixed windows and
plywood infill crossing in front of pavilion (1909 open, round
columns, roof balcony balustrade; enclosed state sculpted),
sandstone sills/segmental arches main level, cottage window either
side of pavilion first floor, one-story three-sided north bay with
brick quoins and hip roof (openings boarded), flat-roofed west porch
toward south end with door at its roof level. South dormer removed,
not modeled. Garage non-contributing, separate, omitted.
FOOTPRINT MISMATCH (flagged): ML footprint east bump merges pavilion
+ enclosed porch and omits north bay and west porch; bay/porch
sculpted proud of footprint per text/photos. Heights from 2.5
stories + photo proportion; Overture ML 4.63m superseded.
Plan coords x=east, y=north, footprint centroid origin.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'8310cff2-ceaf-44fa-9db8-e20a56061a82','version':4,
  'outline':[[-108.9108986,45.3942123],[-108.9108969,45.3942537],[-108.9110282,45.3942565],[-108.9110333,45.394135],[-108.910894,45.3941321],[-108.9108922,45.3941735],[-108.9108601,45.3941728],[-108.9108584,45.3942115],[-108.9108986,45.3942123]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "92001787", "8310cff2-ceaf-44fa-9db8-e20a56061a82"
X0, X1, Y0, Y1 = -6.0, 4.65, -6.75, 6.9
EAVE, TOP = 6.9, 9.7

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0]+b[0])/2, (a[1]+b[1])/2]
            if (mid[0]-self.ref[0])*n[0] + (mid[1]-self.ref[1])*n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); C = [(X0+X1)/2, (Y0+Y1)/2]; B.ref = C
    faces = {"S": ([X0, Y0], [X1, Y0]), "N": ([X0, Y1], [X1, Y1]),
             "E": ([X1, Y0], [X1, Y1]), "W": ([X0, Y0], [X0, Y1])}
    for a, b in faces.values():
        B.wall(a, b, EAVE, "wall", 0.0, 0.0)
        B.strip(a, b, 0.0, 0.75, "roof", 0.06)        # brick foundation band
        B.strip(a, b, EAVE-0.5, EAVE, "trim", 0.16)   # wide entablature
    B.hip(X0, X1, Y0, Y1, EAVE, TOP, inset=3.1, over=0.3)
    for y in (-3.4, 3.4):  # corbeled chimneys at either ridge end
        B.chimney((X0+X1)/2, y, TOP-0.7, TOP+0.85, w=0.72)
    # three-sided pavilion, centre east front, two stories + gable
    PV = [([X1, -2.15], [6.35, -1.3]), ([6.35, -1.3], [6.35, 1.3]),
          ([6.35, 1.3], [X1, 2.15])]
    B.ref = [5.2, 0]
    for a, b in PV:
        B.wall(a, b, EAVE, "wall", 0.0, 0.0)
        B.strip(a, b, EAVE-0.5, EAVE, "trim", 0.14)
    B.gable(4.45, 6.6, -2.15, 2.15, EAVE, 9.05, axis="x", over=0.25, gable_mat="roof")
    # Palladian window in pavilion gable (east face)
    B.arch([6.35, -1.3], [6.35, 1.3], 0.5, 0.85, 7.05, 8.35, mat="accent")
    for t in (0.16, 0.84):
        B.rect([6.35, -1.3], [6.35, 1.3], t, 0.42, 7.05, 7.95, mat="accent", mullions=0)
    # pavilion upper windows each side; lower double door + canted sash
    for a, b in PV:
        B.rect(a, b, 0.5, 0.85, 4.55, 6.15, mat="accent", mullions=0)
    B.door(PV[1][0], PV[1][1], 0.5, w=1.6, h0=0.85, h1=3.15, double=True, transom=True)
    for a, b in (PV[0], PV[2]):
        B.rect(a, b, 0.5, 0.8, 1.45, 3.15, mat="accent", mullions=0)
    # enclosed full-width front porch crossing in front of pavilion
    PX0, PX1 = 4.65, 7.05
    B.ref = [(PX0+PX1)/2, 0]
    for a, b in [([PX0, -6.5], [PX1, -6.5]), ([PX1, -6.5], [PX1, 6.5]),
                 ([PX1, 6.5], [PX0, 6.5])]:
        B.wall(a, b, 3.25, "wall", 0.0, 0.0)
    B.box("roof", PX0-0.15, PX1+0.15, -6.65, 6.65, 3.25, 3.48)  # porch roof/balcony floor
    B.box("trim", PX1-0.06, PX1+0.1, -6.5, 6.5, 3.48, 3.62)     # balustrade rail remnant
    a, b = [PX1, -6.5], [PX1, 6.5]  # bands of fixed windows + plywood infill
    for y in (-5.2, -3.4, 3.4, 5.2):
        t = (y+6.5)/13.0
        B.rect(a, b, t, 1.55, 1.25, 2.65, mat="accent", mullions=2)
        B.poly(a, b, t, 1.55, [(-.5, 0.25), (.5, 0.25), (.5, 1.15), (-.5, 1.15)], "trim", 0.08)
    B.door(a, b, 0.5, w=1.5, h0=0.3, h1=2.75, double=True, transom=False)
    B.steps(a, b, 0.5, w=2.0, top=0.3, n=2)
    for y in (-6.5, 6.5):  # porch end window bands
        B.ref = [(PX0+PX1)/2, 0]
        B.rect([PX0, y], [PX1, y], 0.55, 1.5, 1.25, 2.65, mat="accent", mullions=1)
    B.ref = C
    # main-block windows: south 3+3 (c.1912 photo), north 2+2, west 3/2,
    # east upper singles + cottage windows either side of pavilion
    def win(face, coord, h0, h1, w=0.92):
        a, b = faces[face]
        lo = a[0] if face in "SN" else a[1]; hi = b[0] if face in "SN" else b[1]
        B.rect(a, b, (coord-lo)/(hi-lo), w, h0, h1, mat="accent", mullions=0)
    for x in (-4.1, -0.7, 2.7):
        win("S", x, 1.45, 3.35); win("S", x, 4.55, 6.15)
    for x in (-4.3, 3.1):
        win("N", x, 1.45, 3.35); win("N", x, 4.55, 6.15)
    for y in (-4.4, 0.2, 4.6):
        win("W", y, 4.55, 6.15)
    for y in (0.2, 4.6):
        win("W", y, 1.45, 3.35)
    for y in (-4.5, 4.5):
        win("E", y, 4.55, 6.15)
        win("E", y, 1.35, 3.2, w=1.35)   # cottage window (behind porch)
    # one-story three-sided north bay, quoins, hip roof, boarded openings
    NB = [([-2.1, Y1], [-1.45, 7.95]), ([-1.45, 7.95], [0.45, 7.95]),
          ([0.45, 7.95], [1.1, Y1])]
    B.ref = [-0.5, 7.2]
    for a, b in NB:
        B.wall(a, b, 3.45, "wall", 0.0, 0.0)
        B.rect(a, b, 0.5, 0.85, 1.35, 3.0, mat="trim", mullions=0)  # boarded
    B.hip(-2.1, 1.1, Y1-0.1, 7.95, 3.45, 4.35, inset=0.75, over=0.22)
    for x in (-2.1, 1.1):  # decorative brick quoins at junctures
        for h in (0.9, 1.7, 2.5):
            B.box("trim", x-0.16, x+0.16, Y1-0.05, Y1+0.22, h, h+0.42)
    # flat-roofed west porch toward south end; door at its roof level
    B.ref = [-6.55, -4.2]
    for a, b in [([-7.15, -6.2], [-7.15, -2.2]), ([-7.15, -6.2], [X0, -6.2]),
                 ([-7.15, -2.2], [X0, -2.2])]:
        B.wall(a, b, 2.85, "trim", 0.0, 0.0)  # masonite siding
    B.box("roof", -7.3, X0+0.1, -6.35, -2.05, 2.85, 3.02)
    B.ref = C
    win("W", -4.2, 3.05, 5.05, w=0.95)  # door opening at porch roof level
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Brooder, Frank, House", GERS, build(),
                [0.55, 0.32, 0.26, 1],    # brick, English bond (text)
                [0.35, 0.33, 0.32, 1],    # asphalt hip roof / foundation
                [0.16, 0.19, 0.23, 1],    # dark sash / doors
                EAVE, TOP + 0.85,
                "Manual model from nomination Section 7 + Photos pp.1,3,5; "
                "FOOTPRINT MISMATCH: ML footprint merges pavilion+enclosed porch "
                "and omits north bay/west porch, sculpted proud per evidence; "
                "eave 6.9m/hip 9.7m/chimney 10.55m from 2.5 stories + photo "
                "proportion (Overture ML 4.63m superseded).",
                texture="brick")
