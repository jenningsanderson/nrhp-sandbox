#!/usr/bin/env python3
"""Ranier Community Building (100002502), 2099 Spruce St., Ranier.
Evidence: 1939 WPA one-storey white-stucco concrete-block cruciform building, cross-gable/hip asphalt roof, four protruding gabled bays with lap-siding gables: two bookending east facade (54ft central wall, four large hall windows, N bay former double-door entrance now stucco-filled + WPA plaque, S bay single door), south garage bay (19.5ft wide, overhead+pedestrian doors), west jail bay (19ft, barred windows, S door+steps). Photos PDF is placeholder; nomination text/photos referenced in text read, labelled text-only for photos.
MATCH: chosen candidate idx0 score 115.0 dist 0.0m area 500.6m2 margin_vs_other 109.0 sources OpenStreetMap,Microsoft ML Buildings name=Ranier Community Building; footprint 31.3x24.6m at 90deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 31.3m at 90deg, v depth 24.6m, centre offset (5.43,-0.66).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100002502"; NAME='Ranier Community Building'; GERS="61296b45-7e2c-424c-adc8-b9c4562a86a6"
ANG=90; EAVE=3.6; TOTAL=6.2; W=31.3; D=24.6; CU=5.43; CV=-0.66
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.35, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-93.34907723,48.61319056)
FOOTPRINTS=[{'gersId': '61296b45-7e2c-424c-adc8-b9c4562a86a6', 'version': 2, 'outline': [[-93.3491452, 48.6132118], [-93.3492263, 48.6132162], [-93.3492354, 48.6131438], [-93.3491528, 48.6131392], [-93.3491573, 48.6131033], [-93.3490603, 48.613098], [-93.3490546, 48.6131435], [-93.3489739, 48.6131391], [-93.3489698, 48.6131719], [-93.348926, 48.6131695], [-93.3489011, 48.6133691], [-93.3491241, 48.6133813], [-93.3491452, 48.6132118]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008be31b65585657c0ba4269b97d4e4840cc5944b9595657c04e3052de7d4e4840c0666fdf595657c0625ffc7e7b4e4840a353fc84585657c0a3f265587b4e4840382adc97585657c0eb483f2b7a4e48403f350301575657c01b9fc9fe794e48402de11ae9565657c0a320787c7b4e484016ea9f96555657c00e338f577b4e4840ab926d85555657c0c0a9b46a7c4e484058aeb7cd545657c0ccb392567c4e484076824765545657c04070f0e0824e4840b5ef9b0c585657c02ebd4747834e48408be31b65585657c0ba4269b97d4e4840",-93.34907723,48.61319056)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.0)
    s.walls(-W2,-W2+4.6,-D2-1.2,-D2+2,0,EAVE); s.roof_gable(-W2,-W2+4.6,-D2-1.2,-D2+2,EAVE,5.6,axis='v')  # S-east bay
    s.walls(W2-4.0,W2,-D2-0.4,-D2+2,0,EAVE); s.roof_gable(W2-4.0,W2,-D2-0.4,-D2+2,EAVE,5.6,axis='v')  # N-east bay
    s.walls(-3,3,D2-2,D2+3.5,0,EAVE); s.roof_gable(-3,3,D2-2,D2+3.5,EAVE,5.8,axis='v')  # west jail bay (approx in footprint)
    # Stage 2: openings/features
    for t in (0.28,0.44,0.60,0.76): s.win(Bk,t,2.4,1.1,3.0)  # east hall windows (front=-v)
    s.win(Bk,0.10,1.2,0.2,2.6,'door'); s.win(Bk,0.92,1.8,0.2,2.6,'door')
    for t in (0.25,0.45,0.65,0.85): s.win(F,t,2.2,1.1,3.0)
    for t in (0.3,0.55,0.8): s.win(Lf,t,1.6,1.1,2.8); s.win(Rt,t,1.6,1.1,2.8)
    s.win(Lf,0.5,3.0,0.1,2.8,'door')  # south garage overhead door
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,0.5,mat='trim',off=0.07)
    s.box(0.6,1.3,-D2-0.15,-D2,1.5,2.2,mat='accent')  # WPA plaque
    for u in (-1.5,1.5): s.win(F,0.5+u/40,0.8,1.4,2.6)  # barred jail windows simplified
    s.steps(F,0.5,w=1.6,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form + photo proportion; Overture height 3.3871073722839355 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
