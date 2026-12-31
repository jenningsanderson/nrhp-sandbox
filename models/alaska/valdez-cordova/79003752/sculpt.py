#!/usr/bin/env python3
"""McCarthy Power Plant, McCarthy (79003752). Evidence: 'three story, 60 long by 40 wide, distinctive clerestory roof'; painted green with white trim; corrugated metal roof 'small stair/eave front door; east smaller addition removed; garage doors northeast'; boarded windows Photo: tall three-story wood industrial block, clerestory monitor roof, weathered siding
Match: point-in-footprint 226m2 St Elias Mountain Guides = documented 60x40ft power plant reused; named Old Motherlode 110m2 at 20m is half-size, rejected. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "79003752"; NAME = 'McCarthy Power Plant'
GERS = "941ecbc5-4d84-4c3f-ba34-59a4003e6e44"
ANG = 55.7; EAVE = 8.6; TOTAL = 13.8
WALL = [0.34, 0.46, 0.34, 1]; ROOF = [0.5, 0.5, 0.48, 1]; ACCENT = [0.9, 0.89, 0.85, 1]; TEXTURE = "siding"
ANCHOR = (-142.92705035, 61.4319925)
WKB = "010300000001000000050000005040c9d3a8dd61c0f7065f984cb74e4073cb587eaadd61c0f5b86fb54eb74e40647f34f7abdd61c00f971c774ab74e4041f4a44caadd61c011e50b5a48b74e405040c9d3a8dd61c0f7065f984cb74e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '941ecbc5-4d84-4c3f-ba34-59a4003e6e44', 'version': 1, 'outline': [[-142.9268588, 61.432025], [-142.9270622, 61.4320895], [-142.9272419, 61.43196], [-142.9270385, 61.4318955], [-142.9268588, 61.432025]]},
]
U0, U1, V0, V1 = -9.1, 9.1, -6.1, 6.1  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)


def build():
    s = UVSculptor(PTS, T, _th)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -9.1, 9.1, -6.1, 6.1, 0, 8.6)
    s.roof_gable(-9.1,9.1,-6.1,6.1,8.6,11.2,axis='u',over=0.35)
    seg_walls(s, -6.5, 6.5, -1.8, 1.8, 0, 12.4)
    s.roof_gable(-6.5,6.5,-1.8,1.8,12.4,13.8,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U1,V1)),t,1.0,4.3,6.0,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U0,V0)),t,1.0,4.3,6.0,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U1,V1)),t,1.0,4.3,6.0,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U0,V0)),t,1.0,4.3,6.0,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U1,V1)),t,1.0,7.1,8.799999999999999,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U0,V0)),t,1.0,7.1,8.799999999999999,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U1,V1)),t,1.0,7.1,8.799999999999999,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U0,V0)),t,1.0,7.1,8.799999999999999,'rect')
    # === stage 3: materials/refinement ===
    [s.win(((-6.5,1.8),(6.5,1.8)),t,1.1,11.3,12.2) for t in (0.1,0.25,0.4,0.55,0.7,0.85)]; [s.win(((-6.5,-1.8),(6.5,-1.8)),t,1.1,11.3,12.2) for t in (0.1,0.25,0.4,0.55,0.7,0.85)]; s.win(((U0,V1),(U1,V1)),0.5,1.2,0.1,2.6,'door'); s.box(-1.4,1.4,V1,V1+1.0,2.8,3.0,'trim'); s.chimney(7,3,10.0,12.0)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 8.0.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
