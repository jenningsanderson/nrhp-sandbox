#!/usr/bin/env python3
"""Kratzka, Gus, House (85000886), N. Maricopa and 3rd St., Casa Grande.
Evidence: 1929 large one-storey rusticated concrete-block bungalow (now Casa Grande Art Museum), medium gable composition shingles broad overhang exposed eaves bracketed main gable, full-length open porch rusticated block walls low square piers, stuccoed tapered porch gable central peak, stuccoed porch side walls arch, five-light window lattice ventilator under gable, steep gable dormer west slope, rear roof hipped latticed gablet, 3-light windows flank offset 3-light paneled door, south iron-grilled windows central door small windows.
MATCH: score 39.1 at 0.9m, named Casa Grande Art Museum = Kratzka house reuse; 188m2 fits large bungalow. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 55.2deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="85000886"; NAME="Kratzka, Gus, House"; GERS="326a1d39-dc2d-4cde-b7b5-d9ff2fcf5a22"
ANG=55.19; EAVE=3.5; TOTAL=6.1
WALL=[0.64, 0.57, 0.49, 1]; ROOF=[0.42, 0.35, 0.29, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-111.75568545,32.87910557)
FOOTPRINTS=[{'gersId': '326a1d39-dc2d-4cde-b7b5-d9ff2fcf5a22', 'version': 2, 'outline': [[-111.7555846, 32.8791438], [-111.7556786, 32.8791983], [-111.7557863, 32.8790674], [-111.7556923, 32.8790128], [-111.7555846, 32.8791438]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f97827f5bf05bc097bdb6c8877040405f52c6095df05bc07299e49189704040f35080cd5ef05bc068fdd24785704040b3953c435df05bc0f861ce7d837040401f97827f5bf05bc097bdb6c887704040",-111.75568545,32.87910557)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-8.85, 8.85, -5.33, 5.33)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: one clean main gable (rear hip/gablet intersections removed,
    # gablet becomes latticed vent panel on rear gable), narrower porch gable.
    y1=d-2.3
    s.walls(a,b,c,y1,0,EAVE)
    s.roof_gable(a,b,c,y1,EAVE,TOTAL,axis='v',over=0.55)
    s.box(a,b,y1,d,0,0.28,mat='trim')
    front=((a,y1),(b,y1))
    s.win(front,0.58,1.05,0.15,2.65,'door')
    for t in (0.28,0.84): s.win(front,t,1.15,1.05,2.65)
    s.win(front,0.5,1.5,4.3,5.3)  # five-light lattice ventilator
    for du in (-0.45,-0.15,0.15,0.45):
        s.box(cx+du-0.035,cx+du+0.035,y1-0.02,y1+0.07,4.3,5.3,mat='trim')
    for t in (0.3,0.62):
        s.win(((a,y1),(a,c)),t,1.05,1.05,2.6); s.win(((b,c),(b,y1)),t,1.05,1.05,2.6)
        s.win(((b,c),(a,c)),t,1.0,1.05,2.6)
        u=a+(b-a)*(1-t)  # iron grille bars on south (rear) windows
        for du in (-0.3,0,0.3): s.box(u+du-0.03,u+du+0.03,c-0.08,c+0.01,1.05,2.6,mat='accent')
    s.win(((b,c),(a,c)),0.5,1.0,0.15,2.55,'door')
    s.win(((b,c),(a,c)),0.5,1.1,4.15,5.1)  # latticed rear gablet vent, flush
    for du in (-0.28,0,0.28):
        s.box(cx+du-0.035,cx+du+0.035,c-0.08,c+0.01,4.15,5.1,mat='trim')
    # porch: tapered central gable only, shed wings to piers (no full gable)
    s.roof_shed_v(a-0.1,b+0.1,y1-0.1,d+0.12,3.3,2.95,over=0.2)
    s.roof_gable(cx-2.5,cx+2.5,y1-0.15,d+0.18,3.18,4.35,axis='v',over=0.22,mat='roof',gable='trim')
    for u in (a+0.45,cx-1.7,cx+1.7,b-0.45):
        s.box(u-0.38,u+0.38,d-0.62,d-0.02,0.28,1.05,mat='wall')
        s.column(u,d-0.32,1.05,3.02,0.09,mat='trim')
    s.walls(a,a+0.25,y1,d,0.28,2.2,mat='wall',sides='W')
    s.walls(b-0.25,b,y1,d,0.28,2.2,mat='wall',sides='E')
    s.win(((a,d),(a,y1)),0.5,1.15,0.7,1.95,'arch')
    s.win(((b,y1),(b,d)),0.5,1.15,0.7,1.95,'arch')
    s.brackets(front,3.45,n=10)  # bracketed eaves
    s.dormer(a+2.5,cy+1.7,'W',4.35,w=1.15,h=1.3,depth=1.45)  # west dormer, seated
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.1m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
