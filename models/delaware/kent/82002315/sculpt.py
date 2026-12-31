#!/usr/bin/env python3
"""Sipple House (Denny and Front Sts., Leipsic). Evidence: NPS Text (continuation) + Photos 1-2 viewed (front, oblique east/rear el; rest of PDF is Alexander Laws House, NOT modelled). 1880-90 two-story cruciform single-pile frame Second Empire/Italianate: gable roof box cornice bracketed, projecting mansard-roofed central bay with dormer 2/2 sash, interior gable-end chimneys paired terra-cotta pots, balanced 3-bay centre-door facade, first-floor bow-front windows paired segmental-arch sash shallow hip caps, second-floor paired windows round-arch lintels, Empire door transom, distyle front porch + tetrastyle east gable-end porch bracket/sawnwork, one-story rear el + west lean-to. MATCH top exact-name score 51 dist 14m area 165.2. Frame u east, v north; facade north v=7.1, main v -0.74..7.1 u -5.61..5.9, rear el u -5.61..2.5 v -9.9..-0.74. Anchor unverified."""
import math, sys
from pathlib import Path
REF="82002315"; NAME='Sipple House'; GERS="1ad8d2c2-b64d-4687-889c-867e69f18fb1"
ANG=3.1; EAVE=6.4; TOTAL=9.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.51735532857143, 39.2410555)
FOOTPRINTS=[
 {'gersId': '1ad8d2c2-b64d-4687-889c-867e69f18fb1', 'version': 2, 'outline': [[-75.5174248, 39.2411168], [-75.5174139, 39.2409633], [-75.5173201, 39.2409673], [-75.5173259, 39.2410501], [-75.5172864, 39.2410517], [-75.5172914, 39.2411225], [-75.5174248, 39.2411168]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000eb88e87c1de152c0124251eadc9e4340bbbf304f1de152c0a384aae2d79e434010c4c3c51be152c0e5733804d89e4340ec7717de1be152c04919ccbada9e434099aa6a381be152c0961238c8da9e43402260634d1be152c036ea211add9e4340eb88e87c1de152c0124251eadc9e4340",-75.51735532857143,39.2410555)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.61,5.9,-0.74,7.1,0,0.4,mat='trim'); s.box(-5.61,2.5,-9.9,-0.74,0,0.35,mat='trim')
    s.walls(-5.61,5.9,-0.74,7.1,0,6.4)    # main block
    s.roof_gable(-5.61,5.9,-0.74,7.1,6.4,9.2,axis="u",over=0.45)
    s.walls(-1.35,1.65,5.7,7.25,0,7.6)    # projecting mansard central bay
    s.roof_hip(-1.35,1.65,5.7,7.25,7.6,9.8,inset=1.15,over=0.22)
    s.walls(-5.61,2.5,-9.9,-0.74,0,3.1)   # one-story rear el
    s.roof_gable(-5.61,2.5,-9.9,-0.74,3.1,5.2,axis="v",over=0.35)
    for cx in (-3.9,4.1):  # first-floor bow-front windows, shallow hip caps
        s.walls(cx-1.05,cx+1.05,7.1,7.75,0.4,3.15); s.roof_hip(cx-1.05,cx+1.05,7.05,7.8,3.15,3.75,inset=0.85,over=0.15)
    # distyle front porch + tetrastyle east porch (inset SE)
    s.box(-1.5,1.8,7.25,8.35,0,0.4,mat='trim'); s.roof_hip(-1.5,1.8,7.2,8.4,3.25,3.85,inset=1.2,over=0.15)
    for u in (-1.25,1.55): s.column(u,8.1,0.4,3.25,0.11)
    s.roof_hip(3.1,5.95,-0.8,2.6,3.15,3.8,inset=1.5,over=0.15)
    for v in (-0.5,0.7,1.9,2.45): s.column(5.7,v,0.4,3.15,0.11)
def openings(s):
    s.win(((-0.45,7.25),(0.75,7.25)),0.5,1.1,0.15,2.85,"arch")  # Empire door, segmental arch
    for cx in (-3.9,4.1):
        for du in (-0.5,0.5): s.win(((cx+du-0.32,7.75),(cx+du+0.32,7.75)),0.5,0.58,0.95,2.95,"arch")
        for du in (-0.5,0.5): s.win(((cx+du-0.35,7.1),(cx+du+0.35,7.1)),0.5,0.65,3.9,5.9,"arch")
    for du in (-0.55,0.55): s.win(((0.15+du-0.35,7.25),(0.15+du+0.35,7.25)),0.5,0.65,3.9,5.9,"arch")
    s.win(((-0.25,7.32),(0.55,7.32)),0.5,0.7,7.85,9.15,"arch")  # mansard dormer sash approx on slope face
    for v in (1.0,4.5):  # east gable end
        s.win(((5.9,v-0.5),(5.9,v+0.5)),0.5,0.9,3.9,5.9,"arch")
    s.win(((5.9,2.2),(5.9,3.2)),0.5,0.85,6.7,8.2,"arch")
    for v in (1.0,4.5): s.win(((-5.61,v+0.5),(-5.61,v-0.5)),0.5,0.9,3.9,5.9,"arch")
    for v in (-3.5,-6.5): s.win(((-5.61,v+0.45),(-5.61,v-0.45)),0.5,0.85,0.9,2.5)
    for u in (-3.5,0.0): s.win(((u+0.45,-9.9),(u-0.45,-9.9)),0.5,0.85,0.9,2.5)
def refine(s):
    s.band(-5.61,5.9,-0.74,7.1,6.05,6.4,mat='trim',off=0.11)  # bracketed box cornice
    s.brackets(((-5.61,7.18),(5.9,7.18)),6.15,n=16)
    s.band(-1.35,1.65,5.7,7.25,7.3,7.6,mat='trim',off=0.09)
    for u in (-5.0,5.3):  # gable-end chimneys, paired pots approx
        s.chimney(u,3.18,8.4,10.0,w=0.8,mat='wall')
        s.cyl(u-0.2,3.18,0.13,10.0,10.45,mat='trim',seg=8); s.cyl(u+0.2,3.18,0.13,10.0,10.45,mat='trim',seg=8)
    s.steps(((-0.45,8.35),(0.75,8.35)),0.5,w=1.7,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.2m, mansard bay top 9.8m from Photo 1 proportions; Overture height 4.52m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
