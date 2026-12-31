#!/usr/bin/env python3
"""Wasatch Saloon (Main St., Heber City).
Evidence: 1901 Wasatch Saloon: one-story boom-town frame commercial, high false front, tall signboard of horizontal novelty siding topped by simple cornice, lower wood storefront resembling cast iron, bracketed dentil cornice with transom row below, three fluted columns breaking front into four bays, heavier fluted pilasters at wood panelled doors, large four-pane windows in outside bays, curved-corner openings, later metal/neon sign (lettering not modelled). Photos p.1 viewed (east front facade). Section 7 read.
MATCH: Point-in-footprint top candidate score 90.0, 461.8 m2, but Overture name 'Ideal Theatre' and 38 m depth suggest merged/replaced theatre mass; identity held. Adjacent similar long traces south/north rejected as neighbouring Main St buildings.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003986"; NAME='Wasatch Saloon'; GERS="fba8584d-432c-4688-a38b-1e5edf24b35c"
ANG=0; EAVE=6.2; TOTAL=6.8
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-111.41395178333335, 40.5093016)
FOOTPRINTS=[
 {'gersId': 'fba8584d-432c-4688-a38b-1e5edf24b35c', 'version': 1, 'outline': [[-111.414024, 40.5093577], [-111.4141244, 40.5093593], [-111.4141275, 40.5092495], [-111.4140819, 40.5092488], [-111.413678, 40.5092423], [-111.4136749, 40.509352], [-111.414024, 40.5093577]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000095f0845e7fda5bc09fbb13a232414440719ea00381da5bc0ecb47faf32414440f437a11081da5bc08f006e162f41444065975e5180da5bc07dc38e102f414440c8444ab379da5bc0b21e08da2e41444045ab49a679da5bc07b1343723241444095f0845e7fda5bc09fbb13a232414440",-111.41395178333335,40.5093016)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # stage-5: saloon (front 13 m) split from lower theatre mass
    s.box(U1-13.0,U1,V0,V1,0,0.4,mat='trim')
    s.walls(U1-13.0,U1,V0,V1,0.4,4.4)
    s.walls(U0,U1-13.0,V0+0.8,V1-0.8,0.4,3.7,mat='trim')
    s.roof_shed_u(U0,U1-13.0,V0+0.8,V1-0.8,3.55,4.25,over=0.25)
    s.box(U1-0.5,U1,V0,V1,4.4,6.35,mat='wall')
    s.roof_shed_u(U1-13.0,U1-0.4,V0,V1,4.25,5.05,over=0.25)
    W((U1,V0),(U1,V1),[0.38,0.62],1.5,0.4,3.0,'door')
    W((U1,V0),(U1,V1),[0.13,0.87],2.2,0.75,3.0); W((U1,V0),(U1,V1),[0.13,0.38,0.62,0.87],1.8,3.2,3.85)
    for t in (0.25,0.55,0.85):
        W((U1-13.0,V0),(U1,V0),[t],1.0,1.3,3.2); W((U1-13.0,V1),(U1,V1),[t],1.0,1.3,3.2)
    for t in (0.3,0.7):
        W((U0,V0+0.8),(U1-13.0,V0+0.8),[t],0.9,1.5,3.0)
        W((U0,V1-0.8),(U1-13.0,V1-0.8),[t],0.9,1.5,3.0)
    for t in (0.03,0.27,0.5,0.73,0.97): s.box(U1-0.18,U1+0.42,V0+Dp*t-0.32,V0+Dp*t+0.32,0.4,6.35,mat='trim')
    s.band(U1-0.55,U1,V0,V1,5.85,6.25,mat='trim',off=0.16)
    s.band(U1-0.55,U1,V0,V1,3.95,4.3,mat='trim',off=0.14)
    s.brackets(((U1+0.25,V0),(U1+0.25,V1)),5.85,n=10)
    s.box(U1+0.02,U1+0.42,CV-3.1,CV+3.1,4.5,5.7,mat='accent')
    s.steps(((U1,V0),(U1,V1)),0.5,w=3.2,top=0.4,n=2)

    s.band(U1-0.6,U1,V0,V1,6.05,6.42,mat='trim',off=0.2)
    s.brackets(((U1+0.38,V0),(U1+0.38,V1)),6.05,n=14)
    for t in (0.03,0.27,0.5,0.73,0.97):
        v=V0+Dp*t
        for dv in (-0.18,0,0.18): s.box(U1+0.4,U1+0.5,v+dv-0.035,v+dv+0.035,0.5,6.2,mat='accent')
    for t in (0.13,0.87):
        v=V0+Dp*t
        s.box(U1-0.02,U1+0.16,v-0.07,v+0.07,0.75,3.0,mat='trim')
        s.box(U1-0.02,U1+0.16,v-1.1,v+1.1,1.82,1.96,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'False-front top 6.2 m, roof total 6.8 m from photo proportion one-story boomtown front.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
