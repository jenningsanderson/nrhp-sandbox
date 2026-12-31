#!/usr/bin/env python3
"""Sawyer Tavern (80000280), 63 Arch St., Keene. Evidence: NPS nomination Text Section 7 + Photos PDF viewed. c1803-06 tavern, main house full two stories plus attic on fieldstone foundation, two chimneys, central entrance, 12/12 sash with Indian shutters, small 1.5-story rear ell (summer kitchen), row of six carriage sheds attached, four stalls enclosed as rooms. Photo p1 viewed: white clapboard gable end with paired windows, long side elevation, low carriage-shed ell to left, dark shutters, two brick chimneys. MATCH: ASSUMPTIVE identity_held, REASSIGNED: rejected top candidate 24af14f9 score 39.3 dist 0.7m 609.4m2 31.3x19.7m ML blob - far deeper/larger than house+ell plan. Chosen eec65525 score 38.4 dist 1.6m 206.4m2 18.8x11.2m, main block + long ell/sheds length convergence, north side of Arch St front south. Margin small, identity held. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 19.3deg. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="80000280"; NAME="Sawyer Tavern"; GERS="eec65525-bdc5-4f15-a88b-d457b923c3b1"
ANG=19.3; EAVE=6.8; TOTAL=10.0
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.5, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.316157600,42.939263675)
FOOTPRINTS=[{'gersId': 'eec65525-bdc5-4f15-a88b-d457b923c3b1', 'version': 4, 'outline': [[-72.3160262, 42.9392443], [-72.3160723, 42.9393394], [-72.316289, 42.939283], [-72.3162429, 42.939188], [-72.3160262, 42.9392443]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000776bf4c5391452c02aba3f2839784540faea4f873a1452c0116c01463c78454069c537143e1452c02a58e36c3a784540e745dc523d1452c0d865f84f37784540776bf4c5391452c02aba3f2839784540",-72.316157600,42.939263675)
T,_th=uv_transform(ANG)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(-1.0,9.2,-5.4,5.4,0,EAVE)  # main block east, front south -v
    s.roof_gable(-1.0,9.2,-5.4,5.4,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-4.2,-1.0,-4.6,1.6,0,3.6)  # rear summer-kitchen ell, set back from front, taller
    s.roof_gable(-4.2,-1.0,-4.6,1.6,3.6,5.2,axis='u',over=0.28)
    s.walls(-9.2,-4.6,-5.4,-0.6,0,2.7)  # separate low carriage-shed range, flush front, gap/setback from ell
    s.roof_gable(-9.2,-4.6,-5.4,-0.6,2.7,3.9,axis='u',over=0.25)
    return s
def openings(s):
    F=((-1.0,-5.4),(9.2,-5.4)); Bk=((9.2,5.4),(-1.0,5.4)); E=((9.2,-5.4),(9.2,5.4))
    s.win(F,0.5,1.1,0.25,2.6,'door')
    for t in (0.12,0.30,0.70,0.88):
        s.win(F,t,0.95,1.15,2.85); s.win(F,t,0.95,4.0,5.9)
    s.win(F,0.5,0.95,4.0,5.9)
    for t in (0.28,0.72):
        s.win(E,t,0.95,1.15,2.85); s.win(E,t,0.95,4.0,5.9)
    s.win(E,0.5,0.8,7.3,8.6)
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,0.9,1.2,2.8); s.win(Bk,t,0.9,4.0,5.8)
    Ef=((-9.2,-5.4),(-4.6,-5.4))
    for i in range(6): s.win(Ef,(i+0.5)/6,0.52,0.25,2.35,'door')  # six carriage stalls (four enclosed read as doors)
    s.win(((-4.2,-4.6),(-1.0,-4.6)),0.5,0.95,0.2,2.5,'door')  # summer-kitchen ell door
    for t in (0.18,0.82): s.win(((-4.2,-4.6),(-1.0,-4.6)),t,0.8,1.15,2.7)
    for t in (0.3,0.7): s.win(((-1.0,1.6),(-4.2,1.6)),t,0.8,1.15,2.7)
def refinement(s):
    s.band(-1.0,9.2,-5.4,5.4,0,0.55,mat='roof',off=0.07)  # fieldstone foundation
    s.band(-1.0,9.2,-5.4,5.4,6.5,6.8,mat='trim',off=0.08)
    s.chimney(1.6,0,7.8,10.45,w=0.85,mat='accent')  # brick chimneys
    s.chimney(6.8,0,7.8,10.45,w=0.85,mat='accent')
    s.chimney(-2.6,-1.5,4.2,6.1,w=0.8,mat='accent')  # ell fireplace chimney
    s.box(-3.4,-1.8,-5.25,-4.6,2.6,2.78,mat='trim')  # ell porch hood (exterior shutters removed: documented interior Indian shutters)
    s.steps(((-1.0,-5.4),(9.2,-5.4)),0.5,w=1.8,top=0.3,n=2)

def build():
    s=massing(); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.0m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
