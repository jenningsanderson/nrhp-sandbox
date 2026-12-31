#!/usr/bin/env python3
"""Pinal County Courthouse (78000568), Pinal and 12th Sts., Florence.
Evidence: 1890-91 two-storey red brick Victorian courthouse, cross/T plan later filled to rectangle, distinctive cupola, west main entrance decorative wood porch + small second-storey balcony, cast lintels spanning paired double-hung windows, metal mansard roof dormers with circular windows, gable above entrance pair attic windows, recessed brick bays.
MATCH: point-in-footprint score 90, 1620m2 square footprint incl. additions; modelled mass fills footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -90.1deg, modelled rect fractions (0.03, 0.97, 0.03, 0.97) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="78000568"; NAME="Pinal County Courthouse"; GERS="4e561dfd-f02a-4630-9cbc-464d5f747970"
ANG=-90.09; EAVE=8.2; TOTAL=19.0
WALL=[0.45, 0.16, 0.11, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-111.38556445,33.03240563)
FOOTPRINTS=[{'gersId': '4e561dfd-f02a-4630-9cbc-464d5f747970', 'version': 4, 'outline': [[-111.3857791, 33.0322227], [-111.3853505, 33.0322222], [-111.3853498, 33.0325885], [-111.3857784, 33.0325891], [-111.3857791, 33.0322227]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bd7ed29ab0d85bc02b5899df1f844040d3bf2495a9d85bc0439a67db1f8440404a213592a9d85bc0e4dc26dc2b84404035e0e297b0d85bc0615a2fe12b844040bd7ed29ab0d85bc02b5899df1f844040",-111.38556445,33.03240563)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-20.25, 20.25, -20.0, 20.0)
a=U0+(U1-U0)*0.03; b=U0+(U1-U0)*0.97; c=V0+(V1-V0)*0.03; d=V0+(V1-V0)*0.97
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: true mansard profile (steep lower slope, shallow upper roof,
    # flat deck) so cupola stands clear; larger dormers, grounded porch.
    s.walls(a,b,c,d,0,EAVE)
    ins=2.4; mh=11.0
    for p,q,r,rr in [((a,d),(b,d),(b-ins,d-ins),(a+ins,d-ins)),((b,c),(a,c),(a+ins,c+ins),(b-ins,c+ins)),((b,d),(b,c),(b-ins,c+ins),(b-ins,d-ins)),((a,c),(a,d),(a+ins,d-ins),(a+ins,c+ins))]:
        s.B.roof_quad('roof',(s.T(*p),EAVE),(s.T(*q),EAVE),(s.T(*r),mh),(s.T(*rr),mh))
    s.roof_hip(a+ins,b-ins,c+ins,d-ins,mh,11.75,inset=10.5,over=0.05)
    s.box(cx-6.5,cx+6.5,cy-6.5,cy+6.5,11.55,11.85,mat='roof')  # deck under cupola
    # projecting entrance bay + recessed-bay pilasters break the square mass
    s.walls(cx-3.4,cx+3.4,d-0.05,d+1.15,0,EAVE,sides='NEW')
    for u in (a+6.2,a+12.4,b-12.4,b-6.2):
        s.box(u-0.32,u+0.32,d-0.05,d+0.28,0,EAVE,mat='trim')
        s.box(u-0.32,u+0.32,c-0.28,c+0.05,0,EAVE,mat='trim')
    for t in (0.14,0.30,0.70,0.86):
        s.win(F,t,2.0,1.1,3.7); s.win(F,t,2.0,4.9,7.5)
        u=a+(b-a)*t
        s.box(u-1.25,u+1.25,d-0.02,d+0.20,3.74,3.98,mat='trim')  # cast lintel, pair
        s.box(u-1.25,u+1.25,d-0.02,d+0.20,7.54,7.78,mat='trim')
    s.win(((cx-3.4,d+1.15),(cx+3.4,d+1.15)),0.5,2.2,0.15,3.8,'door')
    s.win(((cx-3.4,d+1.15),(cx+3.4,d+1.15)),0.5,1.6,4.9,7.5,'door')
    for t in (0.16,0.36,0.56,0.76,0.90):
        s.win(Lf,t,1.9,1.1,3.7); s.win(Lf,t,1.9,4.9,7.5)
        s.win(Rt,t,1.9,1.1,3.7); s.win(Rt,t,1.9,4.9,7.5)
        s.win(Bk,t,1.9,1.1,3.7); s.win(Bk,t,1.9,4.9,7.5)
    # porch grounded on deck/steps, balcony above, entrance gable on bay
    s.box(cx-2.9,cx+2.9,d+0.9,d+2.55,0,0.35,mat='trim')
    s.steps(((cx-2.9,d+2.55),(cx+2.9,d+2.55)),0.5,w=2.6,top=0.35,n=2)
    s.box(cx-2.9,cx+2.9,d+0.9,d+2.55,3.9,4.12,mat='trim')
    s.rail(((cx-2.9,d+2.5),(cx+2.9,d+2.5)),4.12,5.05,n=11)
    for u in (cx-2.55,cx+2.55): s.column(u,d+2.28,0.35,3.92,0.14,mat='trim')
    s.roof_gable(cx-3.4,cx+3.4,d-1.6,d+1.3,EAVE,10.55,axis='v',over=0.25)
    s.win(((cx-3.4,d+1.3),(cx+3.4,d+1.3)),0.38,0.95,8.6,9.85)
    s.win(((cx-3.4,d+1.3),(cx+3.4,d+1.3)),0.62,0.95,8.6,9.85)
    # larger dormers seated on mansard slope, circular windows legible
    for t in (0.16,0.33,0.67,0.84):
        u=a+(b-a)*t
        s.dormer(u,d-0.85,'N',8.55,w=1.75,h=1.95,depth=1.9)
        s.win(((u-0.85,d-0.82),(u+0.85,d-0.82)),0.5,0.95,9.35,10.3,'disc')
        s.dormer(u,c+0.85,'S',8.55,w=1.75,h=1.95,depth=1.9)
    for t in (0.25,0.5,0.75):
        v=c+(d-c)*t
        s.dormer(a+0.85,v,'W',8.55,w=1.75,h=1.95,depth=1.9)
        s.dormer(b-0.85,v,'E',8.55,w=1.75,h=1.95,depth=1.9)
    # distinctive cupola clear of roof: drum, arched lights, dome cone, finial
    s.box(cx-3.6,cx+3.6,cy-3.6,cy+3.6,11.8,12.4,mat='trim')
    s.cyl(cx,cy,3.05,12.35,15.6,mat='wall',seg=8)
    for seg in (((cx-1.0,cy+3.02),(cx+1.0,cy+3.02)),((cx-1.0,cy-3.02),(cx+1.0,cy-3.02)),
                ((cx+3.02,cy-1.0),(cx+3.02,cy+1.0)),((cx-3.02,cy+1.0),(cx-3.02,cy-1.0))):
        s.win(seg,0.5,1.0,13.0,15.2,'arch')
    s.cyl(cx,cy,3.4,15.55,15.95,mat='trim',seg=8)
    s.cone(cx,cy,3.65,15.9,18.35,mat='roof',seg=8)
    s.column(cx,cy,18.25,19.0,0.08,mat='trim')
    s.band(a,b,c,d,7.85,8.25,mat='trim',off=0.1); s.band(a,b,c,d,4.15,4.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 19.0m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
