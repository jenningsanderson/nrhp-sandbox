#!/usr/bin/env python3
"""Bethel Church, NE of Morning Star, off US 61, Morning Star (79003698).
1855, one-room rectangular limestone church 23 x 38.4 ft, side walls uncoursed rubble, end walls rubble ashlar, low-pitched gable roof with narrow returned cornices, sides five bays, originally 9/6 sash now boarded, stone lintels/sills, recessed entrance in south end under wide flat lintel, slight quoining from larger corner stones; rural, cemetery on three sides, iron fence (1861) along gravel road at south. Photo 1: long rubble side, five boarded openings, entrance at left (south) end. Match: Index candidate f8898182 accepted for identity (point-in-footprint, score 90) but footprintProblem: wrong-shape - outline 8.5x19.7 m (157 m2) vs stated 7.0x11.7 m; excess length may be ML inflation or an unrecorded extension. Modelled on full outline so it roots correctly, 5 bays spread over the length; anchor unverified. u/v local metres about footprint ring vertex-mean anchor, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f8898182-88d5-48ec-9ee5-7378990eedd3', 'version': 4, 'outline': [[-91.1876685, 41.1100045], [-91.1877638, 41.1100029], [-91.1877584, 41.1098259], [-91.1876631, 41.1098276], [-91.1876685, 41.1100045]]},
]
import math, sys
from pathlib import Path
REF="79003698"; NAME="Bethel Church"; GERS="f8898182-88d5-48ec-9ee5-7378990eedd3"
ANG=0; EAVE=4.3; TOTAL=6.4
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.78, 0.75, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-91.18770446,41.10993308)
WKB="01030000000100000005000000527fbdc202cc56c0d8f4a0a0148e4440da17755204cc56c08afb3493148e444028e3ce3b04cc56c07b606cc60e8e44409f4a17ac02cc56c05e19afd40e8e4440527fbdc202cc56c0d8f4a0a0148e4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-4.25,2.75,-11.8,-0.1,0,EAVE)                   # stage5: historic 7.0x11.7 m (23x38.4 ft), south end rooted; excess outline length not modelled
    s.roof_gable(-4.25,2.75,-11.8,-0.1,EAVE,TOTAL,axis="v",over=0.35)  # low gable, ridge N-S
def openings(s):
    S=((-4.25,-11.8),(2.75,-11.8))
    s.win(S,0.5,1.5,0,3.1,"door")                           # recessed south entrance
    s.box(-1.9,0.4,-11.95,-11.7,3.1,3.45,"trim")            # wide flat stone lintel
    for v in (-9.8,-7.5,-5.2,-2.9,-0.6):                   # stage5: five regular bays each side at historic spacing, boarded sash; unevidenced gable window removed
        s.win(((-4.25,-0.1),(-4.25,-11.8)),(-0.1-v)/11.7,1.15,1.5,3.6,mat="accent")
        s.win(((2.75,-11.8),(2.75,-0.1)),(v+11.8)/11.7,1.15,1.5,3.6,mat="accent")
def refinement(s):
    s.band(-4.25,2.75,-11.8,-0.1,3.95,4.3,mat="trim",off=0.1)  # narrow returned cornice line
    s.band(-4.25,2.75,-11.8,-0.1,0,0.55,mat="trim",off=0.08)
    for u,v in ((-4.25,-11.8),(2.75,-11.8),(-4.25,-0.1),(2.75,-0.1)):
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,EAVE,"trim")    # larger corner stones / quoining suggestion

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Rubble limestone, dark low gable roof, pale boarded sash. Eave 4.3 m, ridge 6.4 m (photo proportion; Overture height 4.70 m).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"Stage-5 fix: modelled historic 7.0x11.7 m length/width rooted at south entrance end, five regular bays, gable window removed. Still held: footprint 8.5x19.7 m vs nomination, excess outline (extension vs ML inflation) unresolved; pending independent re-judge.","footprintProblem":"wrong-shape"}))
