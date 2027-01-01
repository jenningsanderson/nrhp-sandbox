#!/usr/bin/env python3
"""West Riverside School (80002076), Co. Hwy. 14, Cambridge, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). One-story buff-brick school approx 25x37ft, three by four bays, faces east, central projecting pavilion with panelled door/transom flanked by tall narrow arched windows, open bell tower with black iron bell, slightly concave pyramidal roof on four turned posts with flagpole, decorative brick course above windows/door, four windows north/south, bracketed cornice, rear chimney, west frame entry addition. Front east.
MATCH: score 33.3 dist 6.7m, margin 17.4; 11.2x8.2m vs documented 11.3x7.6m. Identity confident nearest/address. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 11.2m, v north depth 8.2m, rooted in Overture footprint bbox 11.2x8.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002076"; NAME='West Riverside School'; GERS="2fa44fb7-1d2a-445a-a03d-94e8cb695e28"
ANG=0.0; EAVE=4.3; TOTAL=6.1; W=11.23; D=8.21
U0=-5.62; U1=5.62; V0=-4.11; V1=4.11
WALL=[0.72, 0.6, 0.42, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-93.24558100,45.58346365)
FOOTPRINTS=[
 {'gersId': '2fa44fb7-1d2a-445a-a03d-94e8cb695e28', 'version': 4, 'outline': [[-93.2455089, 45.5834997], [-93.245652, 45.5835008], [-93.2456531, 45.5834276], [-93.24551, 45.5834265], [-93.2455089, 45.5834997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002018f66ab64f57c0e75c401eb0ca46409c8c2ac3b84f57c04d987a27b0ca46404eaac7c7b84f57c0b9ca6ec1adca4640d235936fb64f57c0548f34b8adca46402018f66ab64f57c0e75c401eb0ca4640",-93.24558100,45.58346365)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.6,over=0.4)
    s.box(U1-0.4,U1+0.85,-1.55,1.55,0,EAVE,mat='wall')
    # STAGE2 openings/features
    Ef=((U1,V0),(U1,V1)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0)); Wf=((U0,V1),(U0,V0))
    s.win(((U1+0.85,-1.55),(U1+0.85,1.55)),0.5,1.15,0.2,3.0,'door')
    for t in (0.18,0.82): s.win(Ef,t,0.95,1.15,3.55,'arch')
    for f in (Nf,Sf):
     for t in (0.18,0.4,0.62,0.84): s.win(f,t,0.95,1.15,3.55,'arch')
    s.win(Wf,0.5,1.0,0.2,2.6,'door')
    # STAGE3 materials/refinement
    for du,dv in ((-0.85,-0.85),(0.85,-0.85),(-0.85,0.85),(0.85,0.85)): s.column(U1-0.1+du,dv,TOTAL-0.5,TOTAL+1.55,0.09,mat='trim')
    s.pyramid(U1-0.1,0,1.45,1.45,TOTAL+1.55,TOTAL+3.0)
    s.cyl(U1-0.1,0,0.42,TOTAL+0.55,TOTAL+1.35,mat='accent',seg=10)
    s.column(U1-0.1,0,TOTAL+3.0,TOTAL+4.7,0.04,mat='trim')
    s.band(U0,U1,V0,V1,3.8,4.1,mat='trim',off=0.08)
    s.chimney(U0+0.9,0,5.2,7.1,0.7)
    s.steps(((U1+0.85,-1.55),(U1+0.85,1.55)),0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.1m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
