#!/usr/bin/env python3
"""Antlers Cafe and Bar (14000251), 40 & 46 Moffat Ave., Yampa, Colorado.
Evidence: Section 7 read; Photos PDF explicitly not digitized (text-only): c.1903/04 one-story wood-frame false-front cafe/bar, clapboard, stone foundation, tin front-gable roof, main section 23x57ft (80x23ft overall with additions), shed-roof historic additions, metal chimneys/vents, faces north to Moffat Ave.
MATCH: name-convergence: score25 exact name-sim1.00 Antlers Cafe and Bar, dist188m from NRHP point (point rejected as lot/road point); 145m2/13.2x11.1m vs main 122m2 — plausible main+addition. Flagged identity-by-name.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -5.1deg, W=13.2m D=11.1m centred CU=-0.02 CV=-0.02 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14000251"; NAME='Antlers Cafe and Bar'; GERS="3656483c-e5ba-460f-b02d-952b18ca03ec"
ANG=-5.1; EAVE=3.6; TOTAL=5.6; W=13.2; D=11.1; CU=-0.02; CV=-0.02
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-106.908558075,40.1501909)
FOOTPRINTS=[
 {'gersId': '3656483c-e5ba-460f-b02d-952b18ca03ec', 'version': 1, 'outline': [[-106.9084754, 40.1502356], [-106.9086295, 40.1502462], [-106.9086387, 40.1501464], [-106.9084887, 40.1501354], [-106.9084754, 40.1502356]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001D0E017624BA5AC0F4588EEB3A13444093AB58FC26BA5AC094AC79443B1344405118EF2227BA5AC05ACE4AFF3713444047D2C9AD24BA5AC0677C04A3371344401D0E017624BA5AC0F4588EEB3A134440",-106.908558075,40.1501909)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.25)
    s.box(CU-W2,CU+W2,CV+D2-0.25,CV+D2+0.05,EAVE,TOTAL+0.5,mat='wall')
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.45, 3.0)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.chimney(CU+3.0,CV,4.6,6.0,0.45,mat='trim')
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.5,2.8,3.0,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story false-front text proportion.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
