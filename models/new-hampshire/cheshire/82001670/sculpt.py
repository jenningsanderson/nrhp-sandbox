#!/usr/bin/env python3
"""Mason--Watkins House (82001670), RD # 2, Surry. Evidence: NPS nomination Text Section 7 + Photos PDF viewed. 1832 two-and-half-story central-chimney frame dwelling, fieldstone/granite foundation, five-bay facade central doorway rectangular transom, 12/12 sash square-edged casings, moulded cornice; north elevation two windows/floor + attic gable window, south three/floor + gable; long 1.5-story gable wing attached west(rear), south wall flush, kitchen + former carriage shed/garage, shed privy at west end; brick chimney through roof in front of ridge. Photo p1 viewed: white five-bay front, central door, chimney. MATCH: ASSUMPTIVE identity_held: nearest candidate score 29.5 dist 10.5m 222.2m2; L-shaped footprint (main east block + narrower west wing flush south) converges with nomination plan. Next candidate 28.3m NW rejected. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 90.0deg. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="82001670"; NAME="Mason--Watkins House"; GERS="2fdd9705-9ab0-4f1a-8188-599d2ec7acf0"
ANG=90.0; EAVE=6.6; TOTAL=9.7
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.338006250,42.986523983)
FOOTPRINTS=[{'gersId': '2fdd9705-9ab0-4f1a-8188-599d2ec7acf0', 'version': 4, 'outline': [[-72.3380319, 42.9865225], [-72.3381184, 42.9865165], [-72.3381106, 42.9864562], [-72.3378607, 42.9864736], [-72.3378763, 42.9865932], [-72.3380396, 42.9865819], [-72.3380319, 42.9865225]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004ee08c50a21552c05322895e467e4540418b5bbba31552c0713b342c467e4540945ba49aa31552c0ddf75e32447e4540a2467c829f1552c0062f55c4447e4540fca5eac39f1552c05e3a9caf487e454030b0d870a21552c0aba9d150487e45404ee08c50a21552c05322895e467e4540",-72.338006250,42.986523983)
T,_th=uv_transform(ANG)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.7,7.5,-11.7,-1.5,0,EAVE)  # main block, east front at -v
    s.roof_gable(-5.7,7.5,-11.7,-1.5,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-7.3,-0.3,-1.5,9.0,0,3.6)  # long 1.5-story rear wing west, south flush
    s.roof_gable(-7.3,-0.3,-1.5,9.0,3.6,5.6,axis='v',over=0.3)
    return s
def openings(s):
    F=((-5.7,-11.7),(7.5,-11.7)); N=((7.5,-11.7),(7.5,-1.5)); S=((-5.7,-1.5),(-5.7,-11.7))
    s.win(F,0.5,1.1,0.25,2.75,'door')
    for t in (0.11,0.30,0.70,0.89):
        s.win(F,t,0.98,1.2,3.05); s.win(F,t,0.98,4.15,6.0)
    s.win(F,0.5,0.98,4.15,6.0)
    for t in (0.32,0.68): s.win(N,t,0.92,1.25,3.0); s.win(N,t,0.92,4.15,5.9)
    s.win(N,0.5,0.75,7.2,8.45)
    for t in (0.2,0.5,0.8): s.win(S,t,0.92,1.25,3.0); s.win(S,t,0.92,4.15,5.9)
    s.win(S,0.5,0.75,7.2,8.45)
    Wf=((-7.3,-1.5),(-7.3,9.0))
    for t in (0.22,0.48,0.78): s.win(Wf,t,0.9,1.15,2.75)
    s.win(Wf,0.88,1.5,0.3,2.5,'door')  # former carriage shed opening
def refinement(s):
    s.band(-5.7,7.5,-11.7,-1.5,0,0.55,mat='accent',off=0.07)
    s.band(-5.7,7.5,-11.7,-1.5,6.3,6.6,mat='trim',off=0.09)
    s.box(0.35,1.45,-11.78,-11.66,2.85,3.25,mat='accent')  # transom
    s.chimney(0.9,-7.6,7.6,10.35,w=1.0,mat='roof')  # central chimney in front of ridge
    s.chimney(-3.8,1.2,4.4,6.3,w=0.65,mat='roof')  # wing kitchen chimney
    s.steps(((-5.7,-11.7),(7.5,-11.7)),0.5,w=1.8,top=0.3,n=2)

def build():
    s=massing(); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.7m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
