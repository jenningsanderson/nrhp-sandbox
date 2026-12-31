#!/usr/bin/env python3
"""Thornton, Matthew, House (71000053), 2 Thornton St., Derry Village.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Two-story saltbox frame house, main house almost 36 ft square, five bays wide/two deep, gable roof sloping steeply to rear over one-story lean-to on north rear, two interior chimneys behind ridge, Greek Revival remodel: giant corner pilasters, one-bay one-story portico at center south door, clapboards, louvered shutters, first-story window cornices. One-story service ell about 16x44 ft at right angles from NW rear corner (L-shape). Photo 1968 rear/side: white clapboard, dark shutters, steep rear saltbox slope, two brick chimneys, low 1-story ell with own chimney.
MATCH: confident: top candidate score 103.7, dist 7.2 m, area 356.7 m2. Footprint is merged/oversize vs text main+ell (~186 m2); model main block + service ell rooted inside SE/NW portions of outline, excess footprint flagged, identity not in doubt.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -39deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000053"; NAME="Thornton, Matthew, House"; GERS="56842804-33d2-4a18-adc1-7ee7cfb36b74"
ANG=-39; EAVE=6.0; TOTAL=8.8
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.42, 0.26, 0.20, 1]; TEXTURE="clapboard"
ANCHOR=(-71.312515720,42.894095980)
FOOTPRINTS=[
 {'gersId': '56842804-33d2-4a18-adc1-7ee7cfb36b74', 'version': 1, 'outline': [[-71.3126346, 42.8939968], [-71.3124635, 42.8939212], [-71.3123826, 42.8940195], [-71.3124927, 42.8940681], [-71.3124058, 42.8941737], [-71.3124646, 42.8941997], [-71.3125015, 42.8941548], [-71.3126015, 42.894199], [-71.3126541, 42.8941351], [-71.3125563, 42.8940919], [-71.3126346, 42.8939968]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000046a68d3402d451c0445db57c6e724540666ce866ffd351c0bd9987026c724540bab59613fed351c03e3e213b6f72454048af61e1ffd351c0ccf2d0d2707245402a85e574fed351c0bf38a74874724540188a856bffd351c0e8cbc12275724540dc9c4a0600d451c0ddc71baa737245408ecbb8a901d451c0d68ee21c75724540769d578602d451c0545ada047372454029aa23ec00d451c02b0f779a7172454046a68d3402d451c0445db57c6e724540",-71.312515720,42.894095980)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: main block shrunk to documented almost-36ft square (11.0x11.0m) inside merged footprint;
    # excess footprint area east/north remains unmodeled (merged outline, identity confident)
    s.walls(0.0,11.0,-13.0,-2.0,0,6.0)  # main block, 36ft square
    s.roof_shed_v(0.0,11.0,-13.0,-7.5,6.0,8.8,over=0.35)  # front slope
    s.roof_shed_v(0.0,11.0,-7.5,1.5,8.8,3.0,over=0.35)  # steep rear saltbox over lean-to
    s.walls(0.0,11.0,-2.0,1.5,0,3.0)  # rear lean-to
    s.walls(-3.0,2.0,-1.0,12.0,0,3.4)  # 16x44ft service ell from NW rear corner
    s.roof_gable(-3.0,2.0,-1.0,12.0,3.4,5.2,axis='v',over=0.3)
    F=((0.0,-13.0),(11.0,-13.0))
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,3.9,5.7)
    s.win(F,0.5,1.1,0.5,2.9,'door'); s.win(F,0.5,0.95,3.9,5.7)
    for t in (0.3,0.7): s.win(((11.0,-13.0),(11.0,-2.0)),t,0.9,1.0,2.9); s.win(((11.0,-13.0),(11.0,-2.0)),t,0.9,3.9,5.7)
    for t in (0.3,0.7): s.win(((0.0,-2.0),(0.0,-13.0)),t,0.9,1.0,2.9); s.win(((0.0,-2.0),(0.0,-13.0)),t,0.9,3.9,5.7)  # west main elevation (stage-5)
    for t in (0.25,0.5,0.75): s.win(((-3.0,-1.0),(-3.0,12.0)),t,0.85,1.0,2.7); s.win(((0.0,1.5),(11.0,1.5)),t,0.85,1.0,2.6)
    # first-story window cornices + louvered shutters on front (stage-5)
    for t in (0.12,0.31,0.69,0.88):
        u=t*11.0; s.box(u-0.68,u+0.68,-13.24,-12.96,2.95,3.16,mat='trim')
        for du in (-0.68,0.68):
            s.box(u+du-0.16,u+du+0.16,-13.14,-13.02,1.0,2.9,mat='roof'); s.box(u+du-0.16,u+du+0.16,-13.14,-13.02,3.9,5.7,mat='roof')
    s.chimney(3.3,-6.8,7.6,10.4,w=1.0,mat='accent'); s.chimney(7.7,-6.8,7.6,10.4,w=1.0,mat='accent'); s.chimney(-0.5,8.0,4.4,6.6,w=0.8,mat='accent')
    for u in (0.15,10.85): s.box(u-0.28,u+0.28,-13.18,-12.82,0,6.0,mat='trim')  # giant corner pilasters
    s.box(4.4,6.6,-14.3,-13.0,3.05,3.25,mat='trim')  # one-bay portico roof
    s.column(4.65,-14.1,0.5,3.05,0.1); s.column(6.35,-14.1,0.5,3.05,0.1)
    s.steps(F,0.5,w=1.7,top=0.5,n=3)
    s.band(0.0,11.0,-13.0,-2.0,5.72,6.0,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m front/ridge 8.8m/rear lean-to 3.0m from two-story saltbox form + photo; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
