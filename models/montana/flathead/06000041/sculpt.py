#!/usr/bin/env python3
"""MANUAL bespoke model: Residence for Charles Boles, Kalispell (06000041).

Read Section 7 (.cache-nrhp-text/06000041.txt) + viewed Photos PDF
pp.1,3,5,7,9,11,13,15 (east, south, west, north, chimney, finial)
and captions. NOT the generic generator; no photo textures.
Evidence: 1932 Tudor Revival, 1.5-story blond brick, intersecting
gables (taller south gable E-W, north gable N-S), steep 12/12 asphalt
roof, raised stuccoed concrete daylight basement, stucco gable ends
with false half-timbering and wooden finials, tall brick chimney with
formed concrete cap on east slope of north wing, wide 1-story gabled
entry protruding east just south of centre with quoining/keystones
and arched doorway, ribbon of three 9/1 windows south of door, tall
narrow arched vent in south gable, breakfast-nook pair of 6/1 under
shallow shed extension of north-wing east slope, south dormer with
pair of 6/1 + half-timbering, south 12/1 west + ribbon of three 9/1
east with wrought-iron balcony, west half-timbered gable with ribbon
of four 6/1, north half-timbered gable with two 6/1 and two side
entrances. Cold-storage shed + garage are separate buildings, not in
this footprint, omitted. Modern wheelchair ramp omitted (labelled).
Footprint east bump matches entry (sculpted deeper per photo).
Heights from 12/12 pitch + photo proportion; Overture ML superseded.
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
 {'gersId':'2a1e6b68-9d92-4cdc-8854-bbeb5371dac6','version':2,
  'outline':[[-114.3355886,48.1974142],[-114.3355879,48.197298],[-114.3354591,48.1972984],[-114.3354593,48.1973224],[-114.3354519,48.1973224],[-114.3354522,48.1973709],[-114.3354638,48.1973709],[-114.335464,48.1974145],[-114.3355886,48.1974142]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "06000041", "2a1e6b68-9d92-4cdc-8854-bbeb5371dac6"
X0, X1, Y0, Y1 = -4.87, 4.74, -6.37, 6.51
EAVE_S, RIDGE_S = 4.5, 7.9    # taller south wing
EAVE_N, RIDGE_N = 4.3, 7.35   # north wing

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
        B.wall(a, b, EAVE_S, "wall", 0.0, 0.0)
        B.strip(a, b, 0.0, 1.35, "trim", 0.06)       # stuccoed basement
    # intersecting steep gables: south wing E-W (taller), north wing N-S
    B.gable(X0, X1, Y0, -0.47, EAVE_S, RIDGE_S, axis="x", over=0.35, gable_mat="trim")
    B.gable(X0, 3.87, -0.47, Y1, EAVE_N, RIDGE_N, axis="y", over=0.35, gable_mat="trim")
    # breakfast-nook shed extension of north-wing east slope
    B.roof_quad("roof", ([3.8, 0.2], 4.35), ([3.8, 5.6], 4.35),
                ([5.05, 5.6], 3.15), ([5.05, 0.2], 3.15))
    # half-timbering: dark strips on stucco gable triangles (E/W south, N)
    def timber(face, t, w, outline):
        a, b = faces[face]
        B.poly(a, b, t, w, outline, "accent", 0.09)
    for face in ("E", "W"):  # south-wing gable ends, centre y=-3.42
        a, b = faces[face]; tc = (-3.42-Y0)/(Y1-Y0)
        for dy in (-1.9, -0.95, 0.0, 0.95, 1.9):
            hh = RIDGE_S - abs(dy)/2.95*(RIDGE_S-EAVE_S) - 0.15
            timber(face, tc+dy/(Y1-Y0), 0.16, [(-.5, EAVE_S), (.5, EAVE_S), (.5, hh), (-.5, hh)])
        timber(face, tc, 3.3, [(-.5, 5.55), (.5, 5.55), (.5, 5.72), (-.5, 5.72)])
    a, b = faces["N"]; tc = (-0.5-X0)/(X1-X0)  # north gable, ridge x=-0.5
    for dx in (-2.6, -1.3, 0.0, 1.3, 2.6):
        hh = RIDGE_N - abs(dx)/4.37*(RIDGE_N-EAVE_N) - 0.15
        timber("N", tc+dx/(X1-X0), 0.16, [(-.5, EAVE_N), (.5, EAVE_N), (.5, hh), (-.5, hh)])
    # wooden finials at gable apexes
    for x, y, h in [(X1+0.3, -3.42, RIDGE_S), (X0-0.3, -3.42, RIDGE_S), (-0.5, Y1+0.3, RIDGE_N)]:
        B.column(x, y, h-0.25, h+0.48, r=0.09, mat="trim")
    B.chimney(2.75, 4.75, 4.6, 8.35, w=0.68)  # east slope, north wing; concrete cap
    # gabled entry protruding east, just south of centre
    EX0, EX1, EY0, EY1 = 4.55, 6.05, -2.65, 0.25
    B.ref = [(EX0+EX1)/2, (EY0+EY1)/2]
    for a, b in [([EX0, EY0], [EX1, EY0]), ([EX1, EY0], [EX1, EY1]),
                 ([EX1, EY1], [EX0, EY1]), ([EX0, EY1], [EX0, EY0])]:
        B.wall(a, b, 3.35, "wall", 0.0, 0.0)
        B.strip(a, b, 0.0, 1.35, "trim", 0.05)
    B.gable(EX0, EX1, EY0, EY1, 3.35, 5.35, axis="x", over=0.28, gable_mat="trim")
    B.column(EX1+0.22, -1.2, 5.1, 5.95, r=0.08, mat="trim")  # entry finial
    B.arch([EX1, EY0], [EX1, EY1], 0.5, 1.15, 1.4, 3.15, mat="accent", keystone=True)
    B.steps([EX1, EY0], [EX1, EY1], 0.5, w=1.7, top=1.4, n=4)
    B.ref = C
    # east elevation: ribbon of three 9/1 south of door, arched gable vent,
    # breakfast-nook pair, basement windows
    a, b = faces["E"]
    for y in (-5.15, -4.15, -3.15):
        B.rect(a, b, (y-Y0)/(Y1-Y0), 0.82, 1.75, 3.35, mat="accent", mullions=0)
    B.arch(a, b, (-3.42-Y0)/(Y1-Y0), 0.5, 5.95, 7.15, mat="accent")
    for y in (2.35, 3.45):
        B.rect(a, b, (y-Y0)/(Y1-Y0), 0.78, 1.8, 3.05, mat="accent", mullions=0)
    for y in (-4.6, 0.9, 4.6):
        B.rect(a, b, (y-Y0)/(Y1-Y0), 0.8, 0.45, 1.15, mat="accent", mullions=0)
    # south elevation: 12/1 west, ribbon of three 9/1 east, iron balcony
    a, b = faces["S"]
    B.rect(a, b, (-3.55-X0)/(X1-X0), 0.9, 1.75, 3.4, mat="accent", mullions=0)
    for x in (0.75, 1.95, 3.15):
        B.rect(a, b, (x-X0)/(X1-X0), 0.82, 1.75, 3.35, mat="accent", mullions=0)
    B.box("accent", 0.15, 3.75, Y0-0.42, Y0-0.34, 1.62, 1.7)   # balcony rail
    for x in (0.3, 1.2, 2.1, 3.0, 3.6):
        B.column(x, Y0-0.38, 0.95, 1.65, r=0.035, mat="accent", square=True)
    # south dormer: stucco/half-timber gable, pair of 6/1
    B.box("trim", -0.55, 1.85, -6.05, -4.55, 4.35, 6.05)
    B.gable(-0.55, 1.85, -6.05, -4.55, 6.05, 6.95, axis="y", over=0.22, gable_mat="trim")
    B.ref = [0.65, -5.3]
    for x in (0.05, 1.25):
        B.rect([-0.55, -6.05], [1.85, -6.05], (x+0.55)/2.4, 0.75, 4.75, 5.95, mat="accent", mullions=0)
    B.ref = C
    # west elevation: ribbon of four 6/1 in gable; pair+small+one below; 3 basement
    a, b = faces["W"]
    for y in (-5.35, -4.35, -3.35, -2.35):
        B.rect(a, b, (y-Y0)/(Y1-Y0), 0.8, 4.85, 6.0, mat="accent", mullions=0)
    for y, w in [(-5.3, 0.8), (-4.35, 0.8), (-2.9, 0.55), (-1.35, 0.8), (2.6, 0.85), (4.6, 0.85)]:
        B.rect(a, b, (y-Y0)/(Y1-Y0), w, 1.75, 3.3, mat="accent", mullions=0)
    for y in (-4.9, -3.4, -1.9):
        B.rect(a, b, (y-Y0)/(Y1-Y0), 0.8, 0.45, 1.15, mat="accent", mullions=0)
    # north elevation: two 6/1 in gable, windows below, two side entrances
    a, b = faces["N"]
    for x in (-1.45, 0.45):
        B.rect(a, b, (x-X0)/(X1-X0), 0.8, 4.7, 5.95, mat="accent", mullions=0)
    for x in (-3.6, -2.55, -0.6):
        B.rect(a, b, (x-X0)/(X1-X0), 0.82, 1.75, 3.3, mat="accent", mullions=0)
    B.rect(a, b, (-0.6-X0)/(X1-X0), 0.8, 0.45, 1.15, mat="accent", mullions=0)
    B.door(a, b, (3.55-X0)/(X1-X0), w=0.95, h0=1.4, h1=3.45, transom=False)  # kitchen, under shed
    B.steps(a, b, (3.55-X0)/(X1-X0), w=1.4, top=1.4, n=4)
    B.door(a, b, (-4.25-X0)/(X1-X0), w=0.9, h0=0.15, h1=2.3, transom=False)  # mudroom, ground
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Boles, Charles, House", GERS, build(),
                [0.78, 0.68, 0.52, 1],    # blond brick (text)
                [0.30, 0.27, 0.25, 1],    # asphalt shingle roof
                [0.20, 0.16, 0.12, 1],    # dark half-timber / sash
                EAVE_S, RIDGE_S + 0.48,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7,9,11,13,15; "
                "south ridge 7.9m/finial 8.65m from 12/12 pitch + photo proportion; "
                "separate cold-storage shed and garage omitted (not in footprint), "
                "modern wheelchair ramp omitted.",
                texture="brick")
