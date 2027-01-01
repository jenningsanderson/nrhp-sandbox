#!/usr/bin/env python3
"""Cumming Public School--Cumming High School (00000107), 101 School St., Cumming.
Evidence: 1927 one-story red-brick elongated H-plan school, utilitarian with Gothic Revival details, cross-gable asphalt-shingle roof, stone Gothic hood/parapet around recessed double-door front entrance (infilled vestibule), 2/2 metal windows in original openings, brick foundation, added exterior chimney, large auditorium rear center. Photo 1 long front with central entrance viewed.
MATCH: Chosen score 90 point-in-footprint, dist 0, area 1205.0m2, margin 90. Outline = south main bar with recessed front center + rear-center auditorium projection; modelled as end wings + central bar + rear auditorium, not full rectangle. Anchor = footprint ring vertex-mean, never NRHP point [-84.13682898399998, 34.20817656300005].
Frame: u at -6.2deg (front-facade direction), v depth; main rect u -24.7..27.9, v -11..25.7 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000107"; NAME='Cumming Public School--Cumming High School'; GERS="eba0ec8b-c106-458f-868c-88452844eb41"
ANG=-6.2; EAVE=4.8; TOTAL=8.4
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.84, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-84.13684167,34.20819294)
FOOTPRINTS=[{'gersId': 'eba0ec8b-c106-458f-868c-88452844eb41', 'version': 2, 'outline': [[-84.1368944, 34.2082782], [-84.1370976, 34.2082965], [-84.1371097, 34.2082045], [-84.137121, 34.2081182], [-84.1370113, 34.2081083], [-84.1370081, 34.2081324], [-84.1369454, 34.2081267], [-84.1368396, 34.2081172], [-84.1367405, 34.2081083], [-84.1366464, 34.2080998], [-84.1366495, 34.2080758], [-84.1365533, 34.2080671], [-84.1365298, 34.2082454], [-84.1367328, 34.2082637], [-84.1367129, 34.2084152], [-84.1368745, 34.2084298], [-84.1368944, 34.2082782]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000005bc0bae0c20855c021bc2cdca81a41400c170335c60855c086afaf75a91a4140b85dc367c60855c0a530ef71a61a414011a62897c60855c0e859ff9da31a4140ad2b0bcbc40855c05943f34aa31a414060329fbdc40855c0769e1d15a41a41409c95a3b6c30855c053f64ce5a31a41400eb3e1fac10855c017de9b95a31a41407ae2395bc00855c05943f34aa31a41406fc78ad0be0855c0eea6a503a31a4140f2608bddbe0855c0660b523aa21a41404c6a0d4abd0855c0d1ef56f1a11a41407c7b7ce7bc0855c06f4507c9a71a41409812ee3ac00855c0d4388a62a81a41403f9c76e7bf0855c0a1fe6959ad1a4140024a438dc20855c08341e3d3ad1a41405bc0bae0c20855c021bc2cdca81a4140",-84.13684167,34.20819294)
T,_th=uv_transform(ANG)
F=((-24.7, -8.3), (27.9, -8.3)); Bk=((-5.8, 25.7), (9.1, 25.7)); Lf=((-24.7, -11), (-24.7, 8.9)); Rt=((27.9, 8.9), (27.9, -11))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-24.7,-14.5,-11,8.9,0,EAVE); s.roof_gable(-24.7,-14.5,-11,8.9,EAVE,7.3,axis='v',over=0.35)
    s.walls(19.0,27.9,-11,8.9,0,EAVE); s.roof_gable(19.0,27.9,-11,8.9,EAVE,7.3,axis='v',over=0.35)
    s.walls(-14.5,19.0,-8.3,8.9,0,EAVE); s.roof_gable(-14.5,19.0,-8.3,8.9,EAVE,7.0,axis='u',over=0.35)
    s.walls(-5.8,9.1,8.9,25.7,0,5.6); s.roof_gable(-5.8,9.1,8.9,25.7,5.6,7.6,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.5,2.2,0.35,3.4,'gothic')
    # Stage-5: surveyed front rhythm on actual wing/centre planes, larger 2/2 windows
    for seg in (((-24.7,-11),(-14.5,-11)),((19.0,-11),(27.9,-11))):
        for t in (0.14,0.38,0.62,0.86): s.win(seg,t,1.55,1.05,4.05)
    for t in (0.06,0.14,0.22,0.30,0.38,0.62,0.70,0.78,0.86,0.94): s.win(((-14.5,-8.3),(19.0,-8.3)),t,1.55,1.05,4.05)
    for t in (0.18,0.38,0.62,0.82): s.win(Lf,t,1.25,1.25,3.7); s.win(Rt,t,1.25,1.25,3.7)
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,1.4,1.6,4.2)
    # Stage 3: materials/refinement
    s.box(-2.7,2.9,-9.15,-8.15,0.3,5.65,mat='trim')  # stone Gothic hood/parapet entrance surround
    s.win(F,0.5,2.35,0.35,3.55,'gothic'); s.win(F,0.5,1.65,3.75,5.35,'gothic')
    s.roof_gable(-2.9,3.1,-9.3,-3.5,5.35,6.95,axis='v',over=0.18)  # entrance cross-gable
    for u in (-19.6,23.45): s.win(((u-1.0,-11.05),(u+1.0,-11.05)),0.5,0.9,5.35,6.35,'gothic')  # wing gable vents
    s.band(-24.7,27.9,-11,8.9,4.45,4.8,mat='trim',off=0.08); s.chimney(14.5,6.5,5.5,8.4,0.85)
    s.steps(F,0.5,w=3.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 8.4m from nomination form, photo proportion and footprint height 6.051584243774414; see README.",photo_credit="NRHP nomination Photos PDF" if "00000107" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
