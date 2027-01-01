#!/usr/bin/env python3
"""Schroeder Lumber Company Bunkhouse (86002120), US 61, Schroeder.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Schroeder Lumber Company Bunkhouse, rectangular gable-roof saddle-notched log structure, wood shingles gable ends, SE facade central entrance flanked by single windows, third window in gable above entrance, open interior loft. Photo looking NW viewed: steep metal-looking roof, log walls.
MATCH: nearest 21m score19 area100m2, assumptive identity_held. GERS 029d4998-c13f-4e63-8835-c446f4293360 score 19.0 dist 21.0m area 100m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=10.7m at 127deg, v=9.3m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002120"; NAME='Schroeder Lumber Company Bunkhouse'; GERS="029d4998-c13f-4e63-8835-c446f4293360"
ANG=127; EAVE=3.4; TOTAL=6.0; W=10.72; D=9.33
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-90.89492927,47.54267658)
FOOTPRINTS=[{'gersId': '029d4998-c13f-4e63-8835-c446f4293360', 'version': 2, 'outline': [[-90.8949226, 47.5427403], [-90.8950218, 47.5426899], [-90.8949359, 47.5426129], [-90.8948368, 47.5426632], [-90.8949226, 47.5427403]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e2dc706946b956c0515c9f8378c54740400d840948b956c04c2fd6dc76c547400ba139a146b956c0a1f1e95674c5474077d0910145b956c0115fdcfc75c54740e2dc706946b956c0515c9f8378c54740",-90.89492927,47.54267658)
T,_th=uv_transform(ANG)
A=-5.36; B=5.36; C=-4.66; E=4.67; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C,E,0,EAVE); s.roof_gable(A,B,C,E,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/features
    s.win(F,0.22,0.85,1.2,2.6); s.win(F,0.78,0.85,1.2,2.6); s.win(F,0.5,1.05,0.1,2.45,'door'); s.win(F,0.5,0.75,3.9,5.0); [s.win(Lf,t,0.8,1.2,2.6) for t in (0.35,0.65)]; [s.win(Rt,t,0.8,1.2,2.6) for t in (0.35,0.65)]
    # Stage 3: materials/refinement
    [s.band(A,B,C,E,h,h+0.16,mat='accent',off=0.05) for h in (0.8,1.6,2.4)]; s.steps(F,0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from nomination form + photo proportion; Overture height 4.510993480682373 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
