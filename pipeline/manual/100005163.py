#!/usr/bin/env python3
"""MANUAL bespoke: Quinn's Garage (100005163), Augusta, built 1917.
NPS Text+Photos PDFs both 1,965-byte 'Unknown Asset' placeholders (listed
2020, not digitized). Evidence: Historic Montana text + its two nomination
facade photos (Pete Brown, June 2019, viewed): 'seventy-five-by-one-hundred-
foot garage', 'cast concrete block', 'oversized wooden swinging doors on
the west elevation', tall roof trusses. Photos: 1-story light-gray concrete
block, flat parapet roof, west facade with large paired wooden doors at
north end, 2 small grid windows, pedestrian door (orange in photo; modeled
dark - 4-material limit, flagged), 4 large plate-glass windows with one
boarded panel between, boarded windows on north long side.
FOOTPRINT: ML diamond 22.73x30.23m matches 75x100ft (22.86x30.48m) well;
west short edge = principal facade (text + Main St frontage), depth east.
Height: Overture 5.32m retained (photo proportion agrees).
Local u along facade N->S, v east depth, from footprint corners.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "100005163", "b40365db-31a6-4744-ae17-12da8232b6df"
PARAPET = 5.32

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # pts: 0 north, 1 west, 2 south, 3 east corners of ML diamond
    def unit(a, bb):
        d = [bb[0]-a[0], bb[1]-a[1]]; L = math.hypot(*d); return [d[0]/L, d[1]/L], L
    EU, W = unit(pts[0], pts[1]); EV, D = unit(pts[1], pts[2])
    def T(u, v): return [pts[0][0]+EU[0]*u+EV[0]*v, pts[0][1]+EU[1]*u+EV[1]*v]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    faces = {"west": S(0,0,W,0), "south": S(W,0,W,D), "east": S(W,D,0,D), "north": S(0,D,0,0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], PARAPET-0.28, PARAPET, "trim", 0.09)  # parapet cap
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)                # base course
    # flat roof slab behind parapet + small vent stack (photo)
    a, bb, c, d = T(0.3,0.3), T(W-0.3,0.3), T(W-0.3,D-0.3), T(0.3,D-0.3)
    g.quad("roof", P(a,PARAPET-0.42), P(bb,PARAPET-0.42), P(c,PARAPET-0.42), P(d,PARAPET-0.42),
           u=6, v=8, normal=[0,1,0])
    vc = T(W*0.55, D*0.45); yaw = math.atan2(-EU[1], EU[0])
    g.box("trim", [vc[0], PARAPET-0.1, -vc[1]], [0.55,0.85,0.55], yaw=yaw)
    f = faces["west"]
    def at(u): return u/W
    # oversized paired wooden swinging doors, north end of west facade
    B.poly(f[0], f[1], at(3.3), 3.7, [(-.5,0.08),(.5,0.08),(.5,3.45),(-.5,3.45)], "roof", 0.07)
    B.poly(f[0], f[1], at(3.3), 0.10, [(-.5,0.08),(.5,0.08),(.5,3.45),(-.5,3.45)], "trim", 0.09)
    for hh in (0.55, 1.75, 2.95):  # door rails
        B.poly(f[0], f[1], at(3.3), 3.7, [(-.5,hh),(.5,hh),(.5,hh+0.16),(-.5,hh+0.16)], "trim", 0.085)
    # two small grid windows, pedestrian door + sign panel, plate windows
    for u in (7.1, 8.8):
        B.rect(f[0], f[1], at(u), 1.05, 1.45, 3.25, mullions=1)
    B.rect(f[0], f[1], at(10.35), 0.95, 1.35, 3.1, mullions=0)   # window by door
    B.door(f[0], f[1], at(11.55), w=1.05, h0=0.08, h1=2.65, transom=False)
    B.rect(f[0], f[1], at(11.55), 1.15, 3.55, 4.45, mat="trim", trim=False, mullions=0)  # sign
    for u in (13.7, 16.1, 19.3, 21.35):
        B.rect(f[0], f[1], at(u), 1.95, 1.0, 3.45, mullions=2)
    B.rect(f[0], f[1], at(17.95), 0.85, 1.0, 3.45, mat="trim", trim=False, mullions=0)  # boarded
    for u in (5.6, 12.6, 18.1, 20.4):  # block pilaster strips between bays
        B.rect(f[0], f[1], at(u), 0.38, 0.35, PARAPET-0.28, mat="wall", trim=False, mullions=0)
    # north long side: boarded/grid windows (photo 1); south side inferred
    n = faces["north"]
    for v in (5, 10, 15, 20, 25):
        B.rect(n[0], n[1], 1-v/D, 1.25, 1.5, 3.3, mat="trim", mullions=0)
    s = faces["south"]
    for v in (6, 12, 18, 24):
        B.rect(s[0], s[1], v/D, 1.35, 1.4, 3.35, mullions=1)
    B.door(s[0], s[1], 27.5/D, w=1.05, h0=0.08, h1=2.6, transom=False)
    # rear east elevation (inferred): large door + windows
    e = faces["east"]
    B.poly(e[0], e[1], 0.5, 3.4, [(-.5,0.08),(.5,0.08),(.5,3.4),(-.5,3.4)], "roof", 0.07)
    for t in (0.16, 0.84):
        B.rect(e[0], e[1], t, 1.2, 1.5, 3.3, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Quinn's Garage", GERS, B,
      [0.72,0.70,0.65,1], [0.52,0.50,0.46,1], [0.18,0.22,0.26,1], PARAPET, PARAPET,
      "Manual bespoke; NPS Text/Photos PDFs are 'Unknown Asset' placeholders (not digitized) - from Historic Montana text + nomination facade photos viewed. 1917 cast-concrete-block garage 75x100ft, flat parapet 5.32m (Overture height retained), oversized wooden doors on west facade, plate-glass windows, boarded panel. ML footprint 22.7x30.2m matches documented size. Orange pedestrian door modeled dark (material limit). No generator, no photo textures.",
      texture="ashlar")
