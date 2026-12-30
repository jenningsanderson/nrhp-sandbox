#!/usr/bin/env python3
"""Uchida Coffee Farm (94001621), off Mamalahoa Hwy, Kealakekua. Evidence: single-story 3-bedroom
vernacular house (1925), board-and-batten + tongue-and-groove single-wall, dark creosote-stained
wood, rusting corrugated-metal gable roof, front porch with double-door entry between kitchen and
1940s spare room, simple 1-to-6-lite sliding windows, eyebrow shades on SW side, rear on near
one-story stilts on steep grade, lava-rock/wood foundation. Mill (kuridana 8x12 ft, 15 ft high +
hoshidana drying shed) is a separate contributing building NOT in this footprint. Photos: house
front, house side + water tank, mill (1993) viewed. Footprint 4cb9dbdc: clean 14.6x12.8 m ML
rectangle 13 m from NRHP point, size fits house; larger/irregular candidates rejected as other
farm/ranch buildings. Front taken as south long side. Anchor = ring vertex-mean. No args."""
import math, sys
from pathlib import Path
REF = "94001621"; NAME = "Uchida Coffee Farm"
GERS = "4cb9dbdc-e6eb-4615-8d8e-85de421cb0af"
FOOTPRINTS=[
 {'gersId': '4cb9dbdc-e6eb-4615-8d8e-85de421cb0af', 'version': 4, 'outline': [[-155.913742, 19.49261], [-155.913881, 19.49261], [-155.913881, 19.492494], [-155.913742, 19.492494], [-155.913742, 19.49261]]},
]
ANG = 0; EAVE = 5.6; TOTAL = 7.4  # floor held at 2.75 over rear grade (stilts)
WALL = [0.32, 0.26, 0.2, 1]; ROOF = [0.48, 0.42, 0.36, 1]
ACCENT = [0.24, 0.18, 0.12, 1]; TEXTURE = "wood"  # dark creosote/lava tone
ANCHOR = (-155.9137976, 19.4925636)
WKB = "010300000001000000050000006adfdc5f3d7d63c0bcae5fb01b7e3340f2ed5d833e7d63c0bcae5fb01b7e3340f2ed5d833e7d63c0ea793716147e33406adfdc5f3d7d63c0ea793716147e33406adfdc5f3d7d63c0bcae5fb01b7e3340"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    # Steep grade (text): entrance at ground level in front (v-), rear (v+)
    # on almost one-story stilts. Floor held at 2.75; front grade meets it,
    # rear grade is 0, so post rows lengthen toward the rear.
    s.box(-8.8,5.8,-7.7,5.1,2.55,2.75,"accent")           # floor platform
    s.walls(-8.8,5.8,-7.7,5.1,2.75,5.6)                  # 14.6 x 12.8 m house body
    s.roof_gable(-8.8,5.8,-7.7,5.1,5.6,7.4,axis="u",over=0.55)  # corrugated gable
    for u in (-8.8,5.8):                                 # close gable-end gaps to roof edge
        s.B.g.triangle("wall",P(s.T(u,-8.25),5.6),P(s.T(u,5.65),5.6),P(s.T(u,-1.3),7.4))
    s.box(-8.8,5.8,-7.85,-7.4,2.0,2.75,"accent")  # buried at front grade         # front lava/wood foundation at grade
    for v,ground in ((-6.0,2.3),(-2.0,1.45),(2.0,0.6),(4.9,0.0)):  # stilt rows, lengthening rearward
        for u in (-8.2,-4.5,-0.8,2.9,5.2):
            s.column(u,v,ground,2.6,r=0.14,mat="accent")
        s.box(-8.6,5.6,v-0.12,v+0.12,2.32,2.55,"accent") # bearer beam under floor
    s.box(-8.6,5.6,4.78,5.02,0.55,0.75,"accent")         # rear stilt cross-rail
    # shallow front porch (photo), 0.9 m deep, still just beyond ML rectangle
    s.box(-3.6,1.6,-8.6,-7.7,2.5,2.75,"accent")
    s.roof_shed_v(-3.8,1.8,-8.7,-7.6,4.85,5.3,over=0.05)
    for u in (-3.5,1.5):
        s.column(u,-8.45,2.75,4.9,r=0.09,mat="accent")

def openings(s):
    front=((-8.8,-7.7),(5.8,-7.7))
    s.win(front,(-1.0+8.8)/14.6,1.7,2.8,4.95,"door")     # double-door porch entry
    for u in (-6.8,-4.6,3.4,5.0):
        s.win(front,(u+8.8)/14.6,1.25,3.55,4.95)         # sliding lite windows
    back=((5.8,5.1),(-8.8,5.1))
    for u in (-6.5,-3.0,0.5,3.8):
        s.win(back,(5.8-u)/14.6,1.2,3.55,4.95)
    for seg in (((5.8,-7.7),(5.8,5.1)),((-8.8,5.1),(-8.8,-7.7))):
        for t in (0.3,0.68):
            s.win(seg,t,1.15,3.55,4.95)
    s.win(((-8.8,5.1),(-8.8,-7.7)),0.85,1.0,2.8,4.8,"door")  # genkan side door

def materials(s):
    # eyebrow shades over south-west windows
    for u in (-6.8,-4.6):
        s.box(u-0.85,u+0.85,-8.5,-7.65,5.05,5.18,"roof")
    # board-and-batten verticals in dark creosote (accent), not light trim
    for i in range(15):
        u=-8.4+i*0.98
        s.box(u-0.05,u+0.05,-7.82,-7.68,2.75,5.6,"accent")
        s.box(u-0.05,u+0.05,5.08,5.22,2.75,5.6,"accent")
    # 1-to-6-lite subdivision: dark wall-tone bars over front/back sliders
    for u in (-6.8,-4.6,3.4,5.0):
        for du in (-0.21,0.21):
            s.box(u+du-0.03,u+du+0.03,-7.86,-7.74,3.55,4.95,"wall")
        s.box(u-0.62,u+0.62,-7.86,-7.74,4.22,4.28,"wall")
    for u in (-6.5,-3.0,0.5,3.8):
        for du in (-0.2,0.2):
            s.box(u+du-0.03,u+du+0.03,5.14,5.26,3.55,4.95,"wall")
        s.box(u-0.6,u+0.6,5.14,5.26,4.22,4.28,"wall")
    s.band(-8.8,5.8,-7.7,5.1,5.42,5.6,mat="accent",off=0.05)  # dark eave trim

def build():
    s = UVSculptor(PTS, T, _th); s.gable_panel_step = 1.8
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Floor 2.75 m over rear grade on stilts, entrance at grade in front; eave 5.6 m, ridge 7.4 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
