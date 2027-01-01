#!/usr/bin/env python3
"""Wasatch Stake Tabernacle and Heber Amusement Hall (Main St. at 100 North St. and 100 West St. corners, Heber City).
Evidence: Wasatch Stake Tabernacle (1887-89): 50x90 ft, 30 ft to square, rock walls 2 ft thick with buttresses sides/front/rear, self-supporting wood/iron roof, rock tower extending 10 ft above ridge then redwood/metal tower 25 ft more, about 90 ft to weather vane, tower 14 ft square, east entrance foyer/steps. Heber Amusement Hall (red sandstone T-plan) is the second building in the record, NOT modelled here. Photos p.1 viewed (looking southwest, tower east). Section 7 read.
MATCH: REASSIGNED by name/form: top 39c560bf (929.7 m2 T-outline west) rejected for this model as the Amusement Hall T (126x61 ft + 61x41 ft); chosen 8e9c0b12 named 'Wasatch Stake Tabernacle' (542.2 m2, 31x18 m, 32.7 m, score 23.7) name + 50x90 ft size convergence. Identity held (complex; hall unmodelled).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="70000633"; NAME='Wasatch Stake Tabernacle and Heber Amusement Hall'; GERS="8e9c0b12-1c48-4fec-b548-4e754b18635b"
ANG=0; EAVE=9.1; TOTAL=29.2
WALL=[0.66, 0.55, 0.45, 1]; ROOF=[0.4, 0.36, 0.34, 1]; ACCENT=[0.2, 0.16, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-111.414207575, 40.50858585)
FOOTPRINTS=[
 {'gersId': '8e9c0b12-1c48-4fec-b548-4e754b18635b', 'version': 2, 'outline': [[-111.4140245, 40.5085069], [-111.4140248, 40.5086653], [-111.4143907, 40.5086648], [-111.4143903, 40.5085064], [-111.4140245, 40.5085069]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000089cf9d607fda5bc02aa50cc116414440e9eedf617fda5bc0150ecef11b4144400f11926085da5bc02d509ced1b414440e591e45e85da5bc042e7dabc1641444089cf9d607fda5bc02aa50cc116414440",-111.414207575,40.50858585)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,1.0,mat='trim')
    s.walls(U0,U1,V0,V1,1.0,9.1)
    s.roof_gable(U0,U1,V0,V1,9.1,13.5,axis='u',over=0.5)
    W((U1,V0),(U1,V1),[0.5],2.2,1.0,4.6,'arch')
    W((U1,V0),(U1,V1),[0.18,0.82],1.2,2.2,6.4,'arch'); W((U1,V0),(U1,V1),[0.5],1.4,6.2,8.6,'arch')
    for t in (0.15,0.35,0.55,0.75,0.92):
        W((U0,V0),(U1,V0),[t],1.15,2.4,6.8,'arch'); W((U0,V1),(U1,V1),[t],1.15,2.4,6.8,'arch')
    W((U0,V0),(U0,V1),[0.3,0.7],1.15,2.4,6.8,'arch')
    s.box(U1-4.3,U1,V0+4.6,V1-4.6,0,16.5,mat='wall')
    # stage-5: open belfry stages, tapered, to taller spire/vane
    s.band(U1-4.3,U1,V0+4.6,V1-4.6,16.2,16.7,mat='trim',off=0.14)
    for (a,b,c,d,h0,h1) in [(U1-4.0,U1-0.3,V0+4.9,V1-4.9,16.7,20.6),
                             (U1-3.7,U1-0.6,V0+5.2,V1-5.2,20.6,23.9)]:
        for u in (a+0.35,b-0.35):
            for v in (c+0.35,d-0.35): s.box(u-0.35,u+0.35,v-0.35,v+0.35,h0,h1,mat='wall')
        s.walls(a,b,c,d,h0,h0+0.55,mat='wall'); s.walls(a,b,c,d,h1-0.55,h1,mat='wall')
        W((b,c),(b,d),[0.5],1.5,h0+0.55,h1-0.55,'arch')
        W((a,c),(a,d),[0.5],1.5,h0+0.55,h1-0.55,'arch')
        W((a,c),(b,c),[0.5],1.5,h0+0.55,h1-0.55,'arch')
        W((a,d),(b,d),[0.5],1.5,h0+0.55,h1-0.55,'arch')
        s.band(a,b,c,d,h1-0.25,h1+0.08,mat='trim',off=0.12)
    s.pyramid(U1-2.15,CV,2.15,2.15,23.9,28.3)
    s.box(U1-2.24,U1-2.06,CV-0.09,CV+0.09,28.3,29.2,mat='accent')
    s.box(U1-2.55,U1-1.75,CV-0.05,CV+0.05,28.85,29.0,mat='accent')
    W((U1,V0+4.6),(U1,V1-4.6),[0.5],1.3,10.5,14.5,'arch')
    for t in (0.08,0.28,0.48,0.68,0.88):
        s.box(U0+Wd*t-0.45,U0+Wd*t+0.45,V0-0.7,V0+0.2,0,7.5,mat='trim')
        s.box(U0+Wd*t-0.45,U0+Wd*t+0.45,V1-0.2,V1+0.7,0,7.5,mat='trim')
    s.steps(((U1,V0),(U1,V1)),0.5,w=3.4,top=1.0,n=5)
    s.band(U0,U1,V0,V1,8.65,9.15,mat='trim',off=0.12)

    for t in (0.08,0.28,0.48,0.68,0.88):
        s.box(U0+Wd*t-0.55,U0+Wd*t+0.55,V0-0.75,V0+0.2,7.5,8.15,mat='trim')
        s.box(U0+Wd*t-0.55,U0+Wd*t+0.55,V1-0.2,V1+0.75,7.5,8.15,mat='trim')
        s.pyramid(U0+Wd*t,V0-0.28,0.55,0.48,8.15,8.75)
        s.pyramid(U0+Wd*t,V1+0.28,0.55,0.48,8.15,8.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.1 m (30 ft to square), total 27.4 m (90 ft to vane) per Section 7 dimensions.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
