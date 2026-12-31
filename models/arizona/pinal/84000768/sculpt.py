#!/usr/bin/env python3
"""All Saint's Church (84000768), AZ 77, Oracle.
Evidence: 1901 Oracle Union Church (All Saint's): small one-storey coursed-rubble stone, gabled parapets against steep asbestos-shingle gable roof, north front arched entry offset east + arched stained-glass window centrally, gabled hood king-post truss brackets over entry, small Mission Revival bell tower above frontispiece, flared buttressed parapet, east/west three openings each (tripartite stained centre west), rear oculus stained glass, rubble buttresses, stuccoed rear wall.
MATCH: named 'Oracle Union Church' footprint chosen, 70.8m from NRHP point (point toward street/steps), 101m2 fits small church; nearer 230m2 unnamed rejected; identity_held distance. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 74.6deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="84000768"; NAME="All Saint's Church"; GERS="9b38c9d5-c8c3-4a71-84a2-b37291f67998"
ANG=74.61; EAVE=4.6; TOTAL=10.6
WALL=[0.56, 0.49, 0.42, 1]; ROOF=[0.42, 0.41, 0.4, 1]; ACCENT=[0.45, 0.35, 0.55, 1]; TEXTURE="stone"
ANCHOR=(-110.76651010,32.60977035)
FOOTPRINTS=[{'gersId': '9b38c9d5-c8c3-4a71-84a2-b37291f67998', 'version': 2, 'outline': [[-110.766449, 32.6098111], [-110.7665381, 32.6098316], [-110.7665712, 32.6097296], [-110.7664821, 32.6097091], [-110.766449, 32.6098111]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000052431b800db15bc0709e454a0e4e4040d5a8d1f50eb15bc09f083df60e4e40408d83a6800fb15bc09bb3999e0b4e40400b1ef00a0eb15bc06c49a2f20a4e404052431b800db15bc0709e454a0e4e4040",-110.76651010,32.60977035)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-5.86, 5.86, -4.33, 4.33)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: Mission bell tower above frontispiece, gabled/flared parapets,
    # king-post entry hood aligned to offset door, stucco rear wall.
    s.walls(a,b,c,d,0,EAVE); s.roof_gable(a,b,c,d,EAVE,TOTAL,axis='v',over=0.3)
    s.win(F,0.42,1.7,1.5,4.3,'gothic'); s.win(F,0.74,1.15,0.15,3.1,'gothic')
    for t in (0.2,0.5,0.8):
        s.win(Lf,t,1.15 if t!=0.5 else 1.7,1.5,4.0,'gothic')
        s.win(Rt,t,1.15 if t!=0.5 else 1.7,1.5,4.0,'gothic')
    # stuccoed rear wall panel, oculus + openings on its face
    s.box(a,b,c-0.16,c-0.02,0,EAVE,mat='trim')
    s.win(((b,c-0.16),(a,c-0.16)),0.5,1.55,3.1,4.65,'disc')
    for t in (0.16,0.84): s.win(((b,c-0.16),(a,c-0.16)),t,0.65,1.6,3.6,'gothic')
    # gabled front parapet stepping to ridge + flared buttressed corners
    for hw,h in ((5.4,5.35),(4.0,6.15),(2.6,6.95),(1.3,7.75)):
        s.box(cx-hw,cx+hw,d-0.02,d+0.26,h-0.85,h,mat='wall')
    for sgn in (-1,1):
        for i,(off,h) in enumerate(((0.55,5.9),(0.38,5.15),(0.22,4.4))):
            u=cx+sgn*(abs(a)-0.35+off*0.4)
            s.box(u-0.42,u+0.42,d-0.55,d+0.28,0,h,mat='wall')
        s.box(cx+sgn*abs(a)-0.55,cx+sgn*abs(a)+0.55,c-0.7,c+0.25,0,4.2,mat='wall')
    # Mission Revival bell tower above frontispiece
    tx=cx-0.45
    s.box(tx-0.95,tx+0.95,d-1.0,d+0.42,5.55,8.75,mat='wall')
    s.box(tx-1.12,tx+1.12,d-1.12,d+0.55,8.55,8.88,mat='trim')
    s.win(((tx-0.95,d+0.42),(tx+0.95,d+0.42)),0.5,0.9,6.55,8.35,'arch')
    s.win(((tx+0.95,d+0.42),(tx+0.95,d-1.0)),0.5,0.8,6.55,8.35,'arch')
    s.win(((tx-0.95,d-1.0),(tx-0.95,d+0.42)),0.5,0.8,6.55,8.35,'arch')
    s.pyramid(tx,d-0.28,1.28,1.02,8.88,10.05,mat='roof')
    s.box(tx-0.06,tx+0.06,d-0.34,d-0.22,10.0,10.55,mat='trim')   # cross finial
    s.box(tx-0.30,tx+0.30,d-0.34,d-0.22,10.28,10.40,mat='trim')
    # gabled hood over offset entry: tie beam, king post, brackets
    eu=a+(b-a)*0.74
    s.box(eu-1.15,eu+1.15,d-0.05,d+1.3,3.22,3.42,mat='trim')
    s.roof_gable(eu-1.15,eu+1.15,d-0.05,d+1.3,3.42,4.35,axis='v',over=0.16)
    s.column(eu,d+1.18,3.42,4.28,0.07,mat='trim')
    for u in (eu-1.0,eu+1.0): s.box(u-0.11,u+0.11,d+0.75,d+1.28,2.55,3.24,mat='trim')
    s.steps(F,0.74,w=1.7,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 10.6m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
