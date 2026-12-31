#!/usr/bin/env python3
"""Stark, Gen. John, House (73000166), 2000 Elm St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Small 1-story frame gable-roof center-chimney clapboard house, 1-story wing from NW rear corner giving L plan (ell extended 1937-38 meeting room), main 5 bays wide 2 deep center door, 2nd floor bedrooms in roof. Photo gable end + long ell viewed: steep dark gable roof, large center chimney, white-trim sash, ell lower ridge.
MATCH: confident: score35.7 dist4.3 margin29.3 class house, L-plan footprint matches main+ell; other candidates 33m+. Chosen GERS 8c8713f6-4995-4c6b-a89a-1120a3b0f90f v2 score 35.7 dist 4.3m area 196.4m2. Anchor = footprint ring vertex-mean, never NRHP point [-71.46621771999997, 43.00843485200005].
Frame: u at 6deg, explicit individual dimensions, no procedural generator."""
import math, sys
from pathlib import Path
REF="73000166"; NAME="Stark, Gen. John, House"; GERS="8c8713f6-4995-4c6b-a89a-1120a3b0f90f"
ANG=6; EAVE=4.2; TOTAL=7.0
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="clapboard"  # stage5: pale/white clapboard, dark sash (was brown)
ANCHOR=(-71.466227583,43.008523433)
FOOTPRINTS=[{'gersId': '8c8713f6-4995-4c6b-a89a-1120a3b0f90f', 'version': 2, 'outline': [[-71.466199, 43.008471], [-71.4660853, 43.0084802], [-71.4661016, 43.0085884], [-71.4663903, 43.0085652], [-71.4663822, 43.0085109], [-71.4662071, 43.0085249], [-71.466199, 43.008471]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000639b5434d6dd51c072fbe593158145405e297057d4dd51c0efd412e1158145404027ce9bd4dd51c0ff8fb86c19814540fc6ab356d9dd51c01df11aaa18814540f01bba34d9dd51c06b949ae2168145406fea4d56d6dd51c0d0590b5817814540639b5434d6dd51c072fbe59315814540",-71.466227583,43.008523433)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-2,9,-6,6,0,4.2); s.roof_gable(-2,9,-6,6,4.2,7.0,axis='v',over=0.3)
    s.walls(-12.7,-2,0,6,0,3.4); s.roof_gable(-12.7,-2,0,6,3.4,5.3,axis='u',over=0.3)
    F=((9,-6),(-2,-6)); Bk=((-2,6),(9,6)); E=((9,6),(9,-6)); W=((-2,-6),(-2,6))
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.85,1.0,3.0)
    s.win(F,0.5,1.05,0.2,2.7,'door'); s.win(F,0.38,0.8,4.7,6.2); s.win(F,0.62,0.8,4.7,6.2)
    for t in (0.25,0.75): s.win(Bk,t,0.85,1.0,3.0)
    for t in (0.22,0.5,0.78): s.win(E,t,0.85,1.0,3.0); s.win(W,t,0.85,1.0,3.0)
    EF=((-2,0),(-12.7,0)); EB=((-12.7,6),(-2,6)); EW=((-12.7,0),(-12.7,6))
    for t in (0.2,0.5,0.8): s.win(EF,t,0.85,1.0,2.9); s.win(EB,t,0.85,1.0,2.9)
    s.win(EW,0.5,0.9,0.2,2.6,'door')
    s.chimney(3.5,0,6.2,8.0,1.25,mat='roof')  # brick-grey centre chimney against pale walls
    s.band(-2,9,-6,6,0,0.55,mat='roof',off=0.07); s.band(-12.7,-2,0,6,0,0.55,mat='roof',off=0.07)  # stone foundation
    s.band(-2,9,-6,6,3.85,4.2,mat='trim',off=0.09); s.band(-12.7,-2,0,6,3.05,3.4,mat='trim',off=0.09)  # white eaves cornice
    for u in (-0.45,2.05,4.95,7.45): s.box(u-0.22,u+0.22,-6.14,-6.0,1.0,3.0,mat='accent')  # front shutters
    s.steps(F,0.5,w=1.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.0m from nomination form/story count + photo proportion (documented tower heights where stated); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
