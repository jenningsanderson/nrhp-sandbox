#!/usr/bin/env python3
"""Opera Block (84002934), Main St., Westville.
Evidence: Section 7 + 2 photos viewed: ca.1911-12 large two-story buff+red brick Plains Commercial Opera Block, buff brick pilasters with capitals divide front into five bays (upper windows 3/3/4/2/1 per bay), blind rectangular arcading in stepped parapet, brick string course, ground 3 storefronts with display windows/clerestories, north storefront cutaway corner angled entry with sidelights/transom, round-arch entablature inscribed Opera House Block (lettering not modelled), side stepped roofline blind arcading six pilaster strips, corbelled buff water table between stories, 2nd floor opera house. Long front modelled on north (+v, Main St) per photos; text east/north labels vs footprint axes flagged.
MATCH: score 90 point-in-footprint, margin 65; 26.9x17.4m. Buffington Hotel footprint rejected here (neighbouring ref 84002929). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 9.7deg, u -16.2..10.8m, v -6.9..10.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002934"; NAME='Opera Block'; GERS="b3148f18-e213-4f60-8937-f6e7c4168ac2"
ANG=9.7; EAVE=8.2; TOTAL=9.4
U0=-16.17; U1=10.78; V0=-6.91; V1=10.36
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.85, 0.78, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-94.56819038,35.99331898)
FOOTPRINTS=[{'gersId': 'b3148f18-e213-4f60-8937-f6e7c4168ac2', 'version': 4, 'outline': [[-94.5680595, 35.9932739], [-94.5680923, 35.9934277], [-94.5683867, 35.9933866], [-94.5683539, 35.9932328], [-94.5680595, 35.9932739]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a8ab3b165ba457c0353c629923ff41400167ce9f5ba457c062388da328ff4140cffe9b7260a457c06fa4c74a27ff4140764309e95fa457c042a89c4022ff4140a8ab3b165ba457c0353c629923ff4140",-94.56819038,35.99331898)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.2,EAVE+0.05,mat='roof')
    for i,cnt in enumerate((3,3,4,2,1)):
        for j in range(cnt): s.win(F,(i+(j+0.5)/cnt)/5,1.05,4.8,7.6)
    for t in (0.14,0.38,0.62): s.win(F,t,3.6,0.5,3.5)  # storefront display+clerestory
        
    s.win(F,0.9,2.0,0.15,3.8,'arch')  # cutaway-corner angled entry approx
    for seg in (Lf,Rt):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.15,4.8,7.5)
        for t in (0.3,0.65): s.win(seg,t,1.4,0.8,3.4)
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,1.15,4.8,7.5)
    for i in range(6):
        u=U0+(U1-U0)*i/5; s.box(u-0.35,u+0.35,V1-0.05,V1+0.3,0,8.2,mat='trim')  # buff pilasters
    s.band(U0,U1,V0,V1,7.8,8.2,mat='trim',off=0.12); s.band(U0,U1,V0,V1,3.85,4.2,mat='trim',off=0.1)  # string course + water table
    s.box(U0,U1,V1-0.1,V1+0.25,8.2,8.9,mat='wall')  # stepped parapet front
    for i in range(12): s.win(F,(i+0.5)/12,0.7,8.3,8.8,'arch')  # blind arcading
    s.win(F,0.9,2.6,8.15,9.3,'arch')  # Opera House Block inscription arch (lettering not modelled)
    #STAGE5 fix: five-bay pilasters, blind arcading, storefronts
    for i in range(6):
        u=U0+(U1-U0)*i/5; s.box(u-0.5,u+0.5,V1-0.05,V1+0.55,0,8.2,mat='trim')  # prouder buff pilasters
        s.box(u-0.68,u+0.68,V1-0.05,V1+0.68,7.55,8.2,mat='trim'); s.box(u-0.68,u+0.68,V1-0.05,V1+0.68,0,0.7,mat='trim')
    for i in range(12): s.win(((U0,V1+0.42),(U1,V1+0.42)),(i+0.5)/12,0.85,8.28,8.85,'arch',mat='trim')  # blind arcading, proud
    for t in (0.14,0.38,0.62):  # storefront clerestory + bulkhead + entry
        s.win(F,t,3.6,2.95,3.65); s.box(U0+(U1-U0)*t-1.9,U0+(U1-U0)*t+1.9,V1-0.05,V1+0.3,0,0.55,mat='trim')
        s.win(F,t+0.085,1.05,0.15,2.9,'door')
    for i in range(6):  # side pilaster strips
        v=V0+(V1-V0)*i/5; s.box(U0-0.45,U0+0.05,v-0.32,v+0.32,0,8.2,mat='trim'); s.box(U1-0.05,U1+0.45,v-0.32,v+0.32,0,8.2,mat='trim')
    s.band(U0,U1,V0,V1,3.85,4.25,mat='trim',off=0.22)  # string course, prouder

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
