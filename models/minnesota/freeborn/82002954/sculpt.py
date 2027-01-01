#!/usr/bin/env python3
"""Chicago, Milwaukee, St. Paul and Pacific Railroad Depot (82002954), 606 S. Broadway, Albert Lea.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1914 Milwaukee Road depot, long rectangular SW-NE, central section steep flared hipped roof + two slightly shorter end sections, NE open section on square brick pillars, red clay tile roof, wide bracketed overhang, central chimney+2 ventilators and SW chimney, red brick with belt course, regular rectangular windows, freight doors SW, angled 3-sided trackside bay + rectangular north bay, c.1930 flat-roof express addition SW (photo: hipped tile centre, flat-roof brick addition right).
MATCH: GERS d58b9b9f score34.5 dist5.5m area506m2 long 39m outline; margin only 5.8 over 228m2 neighbour but long-depot size/shape convergence. Identity held.
Chosen GERS d58b9b9f-6e84-42f8-8014-0ea09e40a09b v2 score 34.5 dist 5.5m area 506.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 39.3m at 180deg, v depth 11.0m, front facade at +v, centre offset (-3.95,-0.31).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002954"; NAME='Chicago, Milwaukee, St. Paul and Pacific Railroad Depot'; GERS="d58b9b9f-6e84-42f8-8014-0ea09e40a09b"
ANG=180; EAVE=4.4; TOTAL=7.6; W=39.3; D=11.0; CU=-3.95; CV=-0.31
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.55, 0.25, 0.2, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-93.36914093,43.64027963)
FOOTPRINTS=[
 {'gersId': 'd58b9b9f-6e84-42f8-8014-0ea09e40a09b', 'version': 2, 'outline': [[-93.3693359, 43.6403735], [-93.3693359, 43.6401914], [-93.369239, 43.6401913], [-93.369239, 43.6402741], [-93.3688479, 43.640274], [-93.3688479, 43.6403735], [-93.3693359, 43.6403735]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000047ef0a33a35757c0cfdc43c2f7d1454047ef0a33a35757c01917b3caf1d14540185a9d9ca15757c08457dcc9f1d14540185a9d9ca15757c0e8fc6f80f4d14540b1ec38349b5757c0533d997ff4d14540b1ec38349b5757c0cfdc43c2f7d1454047ef0a33a35757c0cfdc43c2f7d14540",-93.36914093,43.64027963)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    # central + end sections along u; flat express addition at u- end
    s.walls(U0+9,U1-8,V0,V1,0,EAVE); s.roof_hip(U0+9,U1-8,V0,V1,EAVE,TOTAL,inset=4.2,over=0.85)
    s.walls(U1-8,U1,V0+0.6,V1-0.6,0,EAVE-0.5); s.roof_hip(U1-8,U1,V0+0.6,V1-0.6,EAVE-0.5,TOTAL-1.3,inset=2.6,over=0.7)
    s.walls(U0,U0+9,V0-1.5,V1+1.5,0,4.1); s.box(U0-0.25,U0+9.25,V0-1.75,V1+1.75,4.1,4.45,mat='roof')
    # open NE pavilion pillars beyond u+ end
    for v in (V0+0.8,V1-0.8):
        for u in (U1+1.2,U1+4.2): s.column(u,v,0,3.9,0.3,mat='wall')
    s.roof_hip(U1,U1+5.4,V0+0.4,V1-0.4,3.9,5.6,inset=1.8,over=0.6)
    for t in (0.3,0.42,0.58,0.7,0.82,0.93):
        s.win(F,t,1.15,1.2,3.3); s.win(Bk,t,1.15,1.2,3.3)
    s.win(F,0.5,1.6,0.15,3.1,'door')
    s.win(F,0.12,2.6,0.1,3.2,'door'); s.win(F,0.22,1.1,1.2,3.0)
    s.band(U0+9,U1,V0,V1,1.05,1.3,mat='trim',off=0.06)
    s.brackets(F,4.25,n=16)
    s.chimney(0,0,6.9,8.7,0.8); s.chimney(U0+13,0,5.8,7.5,0.7)
    s.column(-4.5,0,6.6,8.0,0.22,mat='trim'); s.column(4.5,0,6.6,8.0,0.22,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination storeys/form + photo proportion; Overture height 3.420034408569336 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
