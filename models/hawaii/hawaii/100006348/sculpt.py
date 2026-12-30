#!/usr/bin/env python3
"""Honoka'a Hongwanji (100006348). Evidence: NPS Text/Photos PDFs are placeholder PNGs (not digitized); substitute Historic Hawaii summary + Heritage Center photo viewed: 1951 hondo, Hawaii International Buddhist style, Mughal rounded arch, flat-roofed towers, starburst textured glass, cream walls, brown base, green roof, attached priest residence, glass-banded side wing. Point-in-footprint 499m2 L-shape. Complex: dojo/social hall/cemetery are other footprints, not modeled. u along south edge, west facade at u=-13.8 fronts Lehua St."""
import math, sys
from pathlib import Path
REF = "100006348"; NAME = "Honoka'a Hongwanji Buddhist Mission"
GERS = "bbde5033-b3fb-4aa9-abc0-55a6357fca95"
FOOTPRINTS=[
 {'gersId': 'bbde5033-b3fb-4aa9-abc0-55a6357fca95', 'version': 1, 'outline': [[-155.4698362, 20.0786929], [-155.4701025, 20.078766], [-155.4701506, 20.0786115], [-155.4701582, 20.0785871], [-155.4699823, 20.0785388], [-155.4699546, 20.0786279], [-155.4698641, 20.0786031], [-155.4698362, 20.0786929]]},
]
ANG = -16.2; EAVE = 7.0; TOTAL = 8.3
WALL = [0.9, 0.86, 0.74, 1]; ROOF = [0.2, 0.42, 0.32, 1]
ACCENT = [0.32, 0.18, 0.12, 1]; TEXTURE = "stucco"
ANCHOR = (-155.47000692857142, 20.07863247142857)
WKB = "01030000000100000008000000432fede5086f63c06aedc7372514344092e865140b6f63c0680932022a1434403c6645790b6f63c0ea961de21f143440479e35890b6f63c03263c0481e1434405d0652180a6f63c09377691e1b1434405ab33ade096f63c09c0d43f52014344010e26f20096f63c03ddd2f551f143440432fede5086f63c06aedc73725143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 0.8])  # finer panels: openings read as rectangles, not bowtie fragments
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th); s.shed_v_step = 999  # continuous roof planes, no sawtooth segmentation
    # Massing: L footprint = main hondo block (west) + lower east wing
    s.walls(-13.8,5.4,-9.2,11.4,0,EAVE)
    s.walls(5.4,15.3,1.0,11.4,0,4.4)
    s.walls(-14.4,-13.5,-8.8,-5.2,0,8.15)  # flat-roofed south tower, clear of hip ridge
    s.walls(-14.4,-13.5,0.8,4.6,0,8.15)    # flat-roofed north tower
    s.box(-14.55,-13.4,-8.95,-5.05,8.15,8.3,"roof")  # flat tower caps, slight overhang
    s.box(-14.55,-13.4,0.65,4.75,8.15,8.3,"roof")
    s.walls(-14.1,-13.6,-5.2,0.8,0,8.18)    # raised arch panel between towers
    s.box(-14.25,-13.45,-5.35,0.95,8.18,8.3,"roof")  # arch panel cap
    s.roof_hip(-13.8,5.4,-9.2,11.4,EAVE,7.6,inset=6.0,over=0.15)  # steeper hip, less eave swallow
    s.roof_shed_v(5.4,15.3,1.0,11.4,4.9,4.4,over=0.35)
    # ==OPENINGS==
    west=((-13.8,-9.2),(-13.8,11.4))
    # Openings sit on the FRONT planes of towers/arch panel (u=-14.4/-14.1),
    # not the main wall plane behind them; arch, door and crest separated in
    # size and height so each reads (judge stage-4 fix).
    for v0,v1 in ((-8.8,-5.2),(0.8,4.6)):  # tall narrow arched tower windows, trim surround
        s.win(((-14.4,v0),(-14.4,v1)),0.5,0.95,1.7,6.7,"arch")
    arch_seg=((-14.1,-5.2),(-14.1,0.8))  # centre v=-2.2
    s.win(arch_seg,0.5,3.4,1.0,6.7,"arch")   # Mughal entrance arch, dark opening
    s.win(arch_seg,0.5,1.7,1.0,3.7,"door")   # door inside the arch, narrower
    s.win(arch_seg,0.5,0.9,7.15,8.05,"disc")  # circular crest above arch top, clear of it
    wing_s=((5.4,1.0),(15.3,1.0))
    for u in (7.0,9.5,12.0,14.2):  # glass band on wing (photo right)
        s.win(wing_s,(u-5.4)/9.9,2.0,1.6,3.9)
    south=((-13.8,-9.2),(5.4,-9.2)); north=((15.3,11.4),(-13.8,11.4))
    for u in (-10.0,-5.0,0.0,3.5):
        s.win(south,(u+13.8)/19.2,1.2,2.0,5.2)
    for u in (-8.0,-2.0,3.0,10.0):  # rear fenestration estimated, no photo evidence
        s.win(north,(15.3-u)/29.1,1.2,2.0,4.0 if u>5 else 5.2)
    east=((15.3,1.0),(15.3,11.4))
    for v in (3.5,6.5,9.5):
        s.win(east,(v-1.0)/10.4,1.2,1.8,3.8)
    # ==MATERIALS==
    s.band(-13.8,5.4,-9.2,11.4,0,1.25,mat="accent",off=0.08)  # brown base (photo)
    s.band(5.4,15.3,1.0,11.4,0,1.0,mat="accent",off=0.08)
    s.band(-13.8,5.4,-9.2,11.4,6.55,7.0,mat="trim",off=0.09)  # cornice
    s.band(5.4,15.3,1.0,11.4,4.05,4.4,mat="trim",off=0.07)
    s.steps(west,(-2.2+9.2)/20.6,w=3.6,top=1.0,n=5)  # raised entry (photo)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.0/total 8.3 m estimated from photo proportions; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": "pending independent judge; NPS PDFs placeholder; substitute photo/summary evidence"}))
