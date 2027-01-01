#!/usr/bin/env python3
"""District No. 40 School (80004264), MN 109, Wells.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1896 1.5-storey rectangular clapboard school, always painted pink white trim/4-panel door, simple gable asphalt roof, 1-storey shed-roof vestibule, sunburst pediments, tall 1/1 windows N+S with stained-glass transoms (boarded), bell tower+chimney removed, moved 1976. Photo NE perspective viewed.
MATCH: nearest 11.1m score28.9 area110m2, assumptive identity_held. GERS a6039901-bef2-4d1a-a98a-3b6978fe79f1 score 28.9 dist 11.1m area 110m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11.9m at 179deg, v=10.6m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004264"; NAME='District No. 40 School'; GERS="a6039901-bef2-4d1a-a98a-3b6978fe79f1"
ANG=179; EAVE=3.6; TOTAL=6.2; W=11.92; D=10.63
WALL=[0.88, 0.62, 0.66, 1]; ROOF=[0.42, 0.4, 0.4, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-93.82729877,43.74594672)
FOOTPRINTS=[{'gersId': 'a6039901-bef2-4d1a-a98a-3b6978fe79f1', 'version': 4, 'outline': [[-93.8273026, 43.7459865], [-93.8273696, 43.745987], [-93.8273712, 43.7458912], [-93.8272237, 43.7458899], [-93.8272225, 43.7459625], [-93.827303, 43.7459632], [-93.8273026, 43.7459865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000054b99a86f27457c0f660527c7cdf4540186d9f9ff37457c0de1e84807cdf4540bf6955a6f37457c0e62fe35c79df4540797eac3bf17457c05775fb5179df4540fc00a436f17457c06dc5feb27bdf45407e384888f27457c07f02deb87bdf454054b99a86f27457c0f660527c7cdf4540",-93.82729877,43.74594672)
T,_th=uv_transform(ANG)
A=-6.15; B=5.77; C=-4.39; E=6.24; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+2.5,E,0,EAVE); s.roof_gable(A,B,C+2.5,E,EAVE,TOTAL,axis='u',over=0.35); s.walls((A+B)/2-1.7,(A+B)/2+1.7,E,E+2.6,0,2.9); s.roof_shed_v((A+B)/2-1.7,(A+B)/2+1.7,E,E+2.6,3.7,2.9)
    # Stage 2: openings/features
    [s.win(F,t,0.9,1.0,3.0) for t in (0.16,0.84)]; [s.win(Bk,t,0.9,1.0,3.0) for t in (0.2,0.4,0.6,0.8)]; s.win(F,0.5,1.05,0.15,2.5,'door'); s.win(Lf,0.65,0.85,1.1,2.9); s.win(Rt,0.65,0.85,1.1,2.9); s.win(F,0.5,0.7,4.4,5.5)
    # Stage 3: materials/refinement
    s.win(F,0.5,1.5,4.9,5.7,'disc'); s.band(A,B,C+2.5,E,3.35,3.6,mat='trim',off=0.06); s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form + photo proportion; Overture height 3.2261343002319336 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
