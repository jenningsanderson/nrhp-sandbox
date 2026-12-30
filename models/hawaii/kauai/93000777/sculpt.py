#!/usr/bin/env python3
"""Kilauea Plantation Manager's House, 4591 Kauwa Rd, Kilauea (1926, L. David
Larsen). Nomination Section 7: two-story, ground story lava stone, second
floor wood frame with wood-shingle exterior; single-story kitchen wing at far
left; low-pitched hipped roof, wide overhangs, small gable projections at the
extreme ends of the hip; wide front porch on tapered stone columns with low
stone wall between, porte cochere at centre on two more stone columns; three
projections interrupt the front roof slope with large windows in the higher
walls; butterfly plan, entry hall at the joining of the two wings, one room
deep; French doors front, casements back, wide rectilinear upper openings;
arched stone openings with keystones; living area 6,114 sq ft excl. lanai;
second-story lanai later added over porte cochere. Photos (2 pp.): p.1 house
from driveway, stone ground floor, shingled upper, stone chimney, wide eaves;
p.2 stone cottage/wash house (separate outbuilding, not modelled).
Footprint: Overture GERS 5cd69ebf, 550.1 m2 ML polygon 2.2 m from NRHP point;
its north and east edges are the two butterfly wings (26.5 m at 164 deg,
25.7 m at 74 deg, meeting at the NE join); polygon also covers the inner
court, so wings are modelled as ~8.5 m-deep bands along those edges, flagged.
Sculpt origin = footprint ring vertex-mean anchor, never the NRHP point."""
import math, sys
from pathlib import Path
REF="93000777"; NAME="Kilauea Plantation Manager's House"; GERS="5cd69ebf-29bf-4278-a3d2-587ee72204e8"
EAVE=6.2; TOTAL=8.0
WALL=[0.42,0.36,0.30,1]; ROOF=[0.30,0.27,0.24,1]; ACCENT=[0.16,0.14,0.12,1]; TEXTURE="clapboard"
ANCHOR=(-159.4096185,22.20223833333333)
FOOTPRINTS=[
 {'gersId': '5cd69ebf-29bf-4278-a3d2-587ee72204e8', 'version': 4, 'outline': [[-159.409645, 22.20227], [-159.409691, 22.202125], [-159.409516, 22.202078], [-159.409447, 22.202301], [-159.409694, 22.202367], [-159.409718, 22.202289], [-159.409645, 22.20227]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Frame, footprint_from_wkb, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000abfd4cf1bed63c040f67af7c7333640e6ce4c301ced63c039b4c876be3336400a664cc11aed63c0b83d4162bb333640404e98301aed63c0b6f292ffc9333640c26b97361ced63c025cade52ce333640a452ec681ced63c02e573f36c93336400abfd4cf1bed63c040f67af7c7333640",ANCHOR[0],ANCHOR[1])
from manual_lib import Builder

def build():
    B = Builder(PTS)
    # North wing: u ESE along footprint north edge from NW corner, v NNE;
    # wing body is v in [-8.5, 0], front (porch) face at v=-8.5.
    N = Frame(-7.78, 14.22, -16)
    # East wing: u NNE along footprint east edge from SE corner, v WNW;
    # wing body v in [0, 8.5], front (inner/court) face at v=8.5.
    E = Frame(10.56, -17.72, 74)
    # --- massing: massing: stone ground story, shingled upper, low hips ---
    for F, u0, u1, v0, v1 in [(N, 0, 26.5, -8.5, 0), (E, 0, 25.7, 0, 8.5)]:
        F.walls(B, u0, u1, v0, v1, 3.1, mat="accent")            # lava-stone ground
        F.walls(B, u0, u1, v0, v1, EAVE, mat="wall", h0=3.1)     # wood-shingle upper
        F.hip(B, u0, u1, v0, v1, EAVE, TOTAL, inset=4.2, over=0.9)  # wide overhangs
    # single-story kitchen wing at far (west) end of north wing, lower hip
    N.walls(B, -4.5, 0.5, -8.0, -0.5, 3.0, mat="accent")
    N.hip(B, -4.5, 0.5, -8.0, -0.5, 3.0, 4.1, inset=2.2, over=0.7)
    # --- front porch along north wing: shed roof, tapered stone columns,
    # low stone wall between columns ---
    N.quad3(B, [(0, -11.3, 3.35), (26.5, -11.3, 3.35), (26.5, -8.4, 4.15), (0, -8.4, 4.15)], "roof")
    for u in [1.2 + 3.4 * i for i in range(8)]:
        N.col(B, u, -11.0, 0.85, 3.35, r=0.30, mat="accent", square=True)
    N.walls(B, 0.4, 26.1, -11.25, -10.85, 0.85, mat="accent")
    # porte cochere at centre, projecting south on two stone columns
    N.quad3(B, [(10.6, -15.2, 3.5), (15.9, -15.2, 3.5), (15.9, -8.4, 4.3), (10.6, -8.4, 4.3)], "roof")
    for u in (11.0, 15.5):
        N.col(B, u, -14.8, 0, 3.5, r=0.34, mat="accent", square=True)
    # three projections interrupting front roof slope, large windows high
    for uc in (5.5, 13.25, 21.0):
        N.slab(B, uc - 1.7, uc + 1.7, -8.6, -6.2, 5.2, 7.05, mat="wall")
        a, b = N.seg(uc - 1.7, -8.6, uc + 1.7, -8.6)
        B.rect(a, b, 0.5, 2.6, 5.55, 6.85)
        N.quad3(B, [(uc - 1.9, -8.85, 7.05), (uc + 1.9, -8.85, 7.05),
                    (uc + 1.9, -5.9, 7.55), (uc - 1.9, -5.9, 7.55)], "roof")
    # French doors + wide upper windows, north-wing front; casements back
    a, b = N.seg(26.5, -8.5, 0, -8.5)
    for t in (0.14, 0.34, 0.66, 0.86):
        B.door(a, b, t, 1.7, 0.15, 2.75, double=True)
    for t in (0.10, 0.26, 0.42, 0.58, 0.74, 0.90):
        B.rect(a, b, t, 1.9, 3.75, 5.65)
    a, b = N.seg(0, 0, 26.5, 0)
    for t in (0.15, 0.35, 0.55, 0.75, 0.92):
        B.rect(a, b, t, 1.1, 1.0, 2.6)
        B.rect(a, b, t, 1.5, 3.85, 5.6)
    # east-wing inner (court) face: French doors below, wide windows above
    a, b = E.seg(0, 8.5, 25.7, 8.5)
    for t in (0.16, 0.38, 0.60, 0.82):
        B.door(a, b, t, 1.7, 0.15, 2.75, double=True)
        B.rect(a, b, t, 1.9, 3.75, 5.65)
    a, b = E.seg(25.7, 0, 0, 0)
    for t in (0.18, 0.42, 0.66, 0.88):
        B.rect(a, b, t, 1.1, 1.0, 2.6)
        B.rect(a, b, t, 1.5, 3.85, 5.6)
    # arched entry at the join of the wings (NE corner, north-wing front)
    a, b = N.seg(23.2, -8.55, 26.4, -8.55)
    B.arch(a, b, 0.5, 1.8, 0.1, 3.0, keystone=True)
    # kitchen wing windows
    a, b = N.seg(0.5, -8.0, -4.5, -8.0)
    for t in (0.3, 0.7):
        B.rect(a, b, t, 1.2, 1.0, 2.5)
    # stone chimney at the join (photo p.1), small gable projections at
    # the extreme ends of the hips, lanai over porte cochere
    N.chimney(B, 24.6, -3.6, 6.4, 9.0, w=1.0, mat="accent")
    for F, u, v in [(N, 0.9, -4.25), (E, 0.9, 4.25)]:
        F.slab(B, u - 0.8, u + 0.8, v - 1.5, v + 1.5, 6.0, 7.3, mat="wall")
        F.gable(B, u - 0.8, u + 0.8, v - 1.5, v + 1.5, 7.3, 8.15, axis="v", over=0.25)
    N.slab(B, 10.8, 15.7, -15.0, -11.2, 3.5, 3.72, mat="trim")   # lanai deck
    for u in (11.0, 13.25, 15.5):
        N.col(B, u, -14.8, 3.72, 4.75, r=0.07, mat="trim")
    a, b = N.seg(10.8, -15.0, 15.7, -15.0)
    B.strip(a, b, 4.55, 4.72, "trim", 0.04)                     # lanai rail
    N.band(B, 0, 26.5, -8.5, 0, 3.02, 3.22, mat="trim", off=0.07)  # story band
    E.band(B, 0, 25.7, 0, 8.5, 3.02, 3.22, mat="trim", off=0.07)
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story: stone ground + wood-shingle upper; low-pitched hip, wide overhangs. Overture ML height 5.01m flagged below two-story eave.")
def main():
    B=build()
    print(REF,write_model(SPEC,B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
