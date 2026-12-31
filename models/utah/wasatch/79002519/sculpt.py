#!/usr/bin/env python3
"""Wasatch Wave Publishing Company Building (55 W. Center St., Heber City).
Evidence: 1901 Wasatch Wave Publishing building: one-story frame commercial, tall symmetrical north facade, Victorian cast-iron influence in wood cornices/pilasters/large plate glass, four pilasters, projecting dentilled main cornice broken by four brackets, tongue-and-groove sign board, shop-front cornice, three sections with central recessed paired doors flanked by show windows, transom band, stone sill; east side abuts next store, west side shiplap with five large 2/2 windows, top slanting from tall front to one-story rear. Photos p.1 viewed (north facade). Section 7 read.
MATCH: REASSIGNED: top 2c5b50d5 named 'NorthEast Utah Educational Services' (245.8 m2, 25x10 m, north side) rejected, width/depth and side of Center St wrong for north-facing Wave front; chosen 2eaad00c (209.6 m2, 12x18 m south of Center, 11.5 m, score 28.5) storefront width/depth + east-abutment convergence, <=25 m rule. Identity held (reassignment).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="79002519"; NAME='Wasatch Wave Publishing Company Building'; GERS="2eaad00c-1cef-4aa7-b731-45bf451d3365"
ANG=0; EAVE=5.6; TOTAL=6.4
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-111.4130232, 40.50713545)
FOOTPRINTS=[
 {'gersId': '2eaad00c-1cef-4aa7-b731-45bf451d3365', 'version': 2, 'outline': [[-111.4129544, 40.5072163], [-111.4130936, 40.5072155], [-111.413092, 40.5070546], [-111.4129528, 40.5070554], [-111.4129544, 40.5072163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000051af4ad86dda5bc0c33fb676ec404440f68b232070da5bc01c430070ec404440508f6d1970da5bc0a724462ae7404440aab294d16dda5bc04e21fc30e740444051af4ad86dda5bc0c33fb676ec404440",-111.4130232,40.50713545)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0+5.5,V1,0,0.45,mat='trim')
    s.walls(U0,U1,V0+5.5,V1,0.45,4.2)
    s.box(U0,U1,V1-0.45,V1,4.2,5.6,mat='wall')
    s.roof_shed_v(U0,U1,V0+5.5,V1-0.4,3.95,4.95,over=0.25)
    W((U0,V1),(U1,V1),[0.5],1.9,0.45,3.1,'door')
    W((U0,V1),(U1,V1),[0.18,0.82],2.6,0.8,3.1); W((U0,V1),(U1,V1),[0.18,0.5,0.82],2.4,3.25,3.85)
    for t in (0.1,0.3,0.5,0.7,0.9): W((U0,V0+5.5),(U0,V1),[t],1.05,1.2,3.4)
    W((U0,V0+5.5),(U1,V0+5.5),[0.3,0.7],1.05,1.2,3.2)
    for t in (0.03,0.36,0.64,0.97): s.box(U0+Wd*t-0.34,U0+Wd*t+0.34,V1-0.12,V1+0.48,0.45,5.75,mat='trim')
    s.band(U0,U1,V1-0.5,V1,5.25,5.65,mat='trim',off=0.18)
    s.band(U0,U1,V1-0.5,V1,3.9,4.25,mat='trim',off=0.15)
    s.brackets(((U0,V1+0.25),(U1,V1+0.25)),5.25,n=9)
    s.box(U0+0.7,U1-0.7,V1-0.05,V1+0.3,4.3,5.25,mat='accent')
    s.steps(((U0,V1),(U1,V1)),0.5,w=2.6,top=0.45,n=3)

    s.band(U0,U1,V1-0.55,V1,5.55,5.9,mat='trim',off=0.22)
    s.brackets(((U0,V1+0.35),(U1,V1+0.35)),5.55,n=14)
    s.band(U0,U1,V1-0.55,V1,3.12,3.32,mat='trim',off=0.16)
    for u in (U0,U1): s.box(u-0.18,u+0.18,V1-2.4,V1+0.3,5.25,5.62,mat='trim')
    for t in (0.18,0.82):
        u=U0+Wd*t
        for du in (-0.85,0,0.85): s.box(u+du-0.06,u+du+0.06,V1-0.02,V1+0.14,0.8,3.1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'False-front top 5.6 m, rear roof 6.4 m max in spec total; tall 1.5-story front over one-story rear per Section 7/photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
