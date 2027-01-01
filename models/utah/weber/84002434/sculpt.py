#!/usr/bin/env python3
"""Cross, Charles W., House (451 17th St., Ogden).
Evidence: 1890-91 Queen Anne, 2-story brick, irregular plan, stone foundation, pyramid roof with three gable cross-wings (E/W/N) each ending in 3-part bay + decorative gable, fishscale shingles; main double door east half of north facade, porch wraps NE corner with conical roof over circular porch projection, fluted columns, balustrade; small 2nd-story screen porch over entrance; 1-story brick kitchen wing rear with multi-hip roof. Photo p.1: north/east front, porch, gables.
MATCH: Point-in-footprint score 90 but trace 3833 m2/57x85 m is a merged block trace, not the house; house modelled as sub-volume at north frontage only, merged trace NOT filled; identity_held for merged trace/placement.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="84002434"; NAME='Cross, Charles W., House'; GERS="d9013f3b-8d90-49e9-96ff-f015f65ace18"
ANG=0; EAVE=7.2; TOTAL=11.2
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.98029947,41.2361459)
FOOTPRINTS=[
 {'gersId': 'd9013f3b-8d90-49e9-96ff-f015f65ace18', 'version': 3, 'outline': [[-111.9799563, 41.2357626], [-111.9799492, 41.2360422], [-111.9799754, 41.2360426], [-111.9799741, 41.236092], [-111.9800694, 41.2360934], [-111.9800628, 41.2363552], [-111.9800986, 41.2363557], [-111.9800944, 41.236522], [-111.9805763, 41.2365288], [-111.9805806, 41.2363585], [-111.9805437, 41.2363579], [-111.9805505, 41.2360904], [-111.9806271, 41.2360915], [-111.9806311, 41.2359358], [-111.980549, 41.2359346], [-111.9805531, 41.2357712], [-111.9799563, 41.2357626]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009600a19ab7fe5bc05a4f08782d9e4440726fd97cb7fe5bc0eabc7ca1369e44409c78bdeab7fe5bc03dbbd7a4369e4440559b49e5b7fe5bc0726c3d43389e4440dd330175b9fe5bc096e6fb4e389e4440ad815259b9fe5bc0a91e1fe3409e4440bf767aefb9fe5bc091dc50e7409e444089bfdcddb9fe5bc06b64575a469e4440e4ee18c3c1fe5bc0f4476293469e4440e40522d5c1fe5bc0d9d0cdfe409e444020f35c3ac1fe5bc05c53c5f9409e4440e564e256c1fe5bc02573d135389e444091042b98c2fe5bc08aae0b3f389e444031fcf1a8c2fe5bc0517af024339e444008c89750c1fe5bc0577fdf1a339e4440731fca61c1fe5bc05aab2cc02d9e44409600a19ab7fe5bc05a4f08782d9e4440",-111.98029947,41.2361459)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     # house sub-volume inside merged trace, north frontage (17th St), ~13x15 m
     HX0,HX1,HV0,HV1=CU-6.5,CU+6.5,CV+18,CV+33
     s.box(HX0,HX1,HV0,HV1,0,0.7,mat='trim')
     s.walls(HX0,HX1,HV0,HV1,0.7,7.2)
     s.walls(HX0+2.5,HX1-2.5,HV1-1.2,HV1+1.6,0.7,7.2)  # north cross-wing bay
     s.walls(HX1-1.2,HX1+1.6,CV+22,CV+29,0.7,7.2)  # east cross-wing bay
     s.walls(HX0-1.6,HX0+1.2,CV+22,CV+29,0.7,7.2)  # west cross-wing bay
     s.roof_hip(HX0,HX1,HV0,HV1,7.2,11.2,4.5,over=0.5)  # pyramid roof
     s.roof_gable(HX0+2.5,HX1-2.5,HV1-1.2,HV1+1.6,7.2,9.6,axis='v',over=0.35)
     s.roof_gable(HX1-1.2,HX1+1.6,CV+22,CV+29,7.2,9.4,axis='u',over=0.35)
     s.roof_gable(HX0-1.6,HX0+1.2,CV+22,CV+29,7.2,9.4,axis='u',over=0.35)
     s.walls(CU-4,CU+3,HV0-6,HV0,0.5,3.6)  # rear kitchen wing
     s.roof_hip(CU-4,CU+3,HV0-6,HV0,3.6,5.6,2.2,over=0.4)

def openings(s):
     HX0,HX1,HV0,HV1=CU-6.5,CU+6.5,CV+18,CV+33
     s.win(((HX0+1,HV1+1.6),(HX1-1,HV1+1.6)),0.72,1.5,0.7,3.4,'door')
     for b in (1.4,4.4):
      rows(s,((HX0+2.8,HV1+1.6),(HX1-2.8,HV1+1.6)),3,1.1,b,b+1.9)
      rows(s,((HX1+1.6,CV+22.4),(HX1+1.6,CV+28.6)),3,1.1,b,b+1.9)
      rows(s,((HX0-1.6,CV+28.6),(HX0-1.6,CV+22.4)),3,1.1,b,b+1.9)
     # open wrap porch NE corner with conical cap
     s.box(HX0+3,HX1+2.2,HV1+1.6,HV1+4.2,0.55,0.75,mat='trim')
     s.box(HX0+3,HX1+2.2,HV1+1.6,HV1+4.2,3.5,3.75,mat='roof')
     for u in (HX0+3.4,CU+1,HX1+1.8): s.column(u,HV1+3.9,0.75,3.5,r=0.13)
     s.cyl(HX1+1.4,HV1+2.9,1.5,0.55,3.5,mat='trim',seg=12)
     s.cone(HX1+1.4,HV1+2.9,1.85,3.5,5.6,seg=12)
     s.box(HX0+4.5,HX1-0.5,HV1+1.6,HV1+3.6,3.75,3.95,mat='trim')  # screen porch deck
     s.roof_gable(HX0+4.5,HX1-0.5,HV1+1.6,HV1+3.6,6.2,7.4,axis='v',over=0.25)
     for u in (HX0+4.9,CU+2,HX1-0.9): s.column(u,HV1+3.35,3.95,6.2,r=0.1)

def refine(s):
     HX0,HX1,HV0,HV1=CU-6.5,CU+6.5,CV+18,CV+33
     s.band(HX0-0.05,HX1+0.05,HV0-0.05,HV1+0.05,6.8,7.2,mat='trim',off=0.1)
     s.chimney(CU-2,CV+27,8.6,11.4,w=0.8)  # seated in pyramid slope
     s.chimney(CU+3,CV+21,8.2,10.8,w=0.7)

def stage5(s):
    # Cross: NE wrap porch strengthened (merged trace itself cannot be fixed here)
    HX0,HX1,HV0,HV1=CU-6.5,CU+6.5,CV+18,CV+33
    s.box(HX1+1.6,HX1+4.1,HV0+7,HV1+4.2,0.55,0.78,mat='trim')  # east return of wrap porch
    s.box(HX1+1.6,HX1+4.35,HV0+7,HV1+4.45,3.5,3.78,mat='roof')
    for v in (HV0+8.2,CV+25.5,HV1+3.6): s.column(HX1+3.8,v,0.78,3.5,r=0.17)
    for u in (HX0+3.4,CU-1.5,CU+1,HX1+1.8): s.column(u,HV1+3.9,0.75,3.5,r=0.17)  # fluted porch columns, full scale
    s.rail(((HX0+3.2,HV1+4.05),(HX1+1.2,HV1+4.05)),0.78,1.75,n=16)  # balustrade, north
    s.rail(((HX1+3.95,HV1+4.05),(HX1+3.95,HV0+7.6)),0.78,1.75,n=14)  # balustrade, east return
    s.cone(HX1+1.4,HV1+2.9,2.25,3.55,6.15,seg=14)  # conical porch roof, full scale
    s.rail(((HX0+4.7,HV1+3.5),(HX1-0.7,HV1+3.5)),3.95,4.85,n=12)  # screen-porch railing
    for (u,v) in ((CU,HV1+1.75),(HX1+1.75,CV+25.5),(HX0-1.75,CV+25.5)):
        s.box(u-2.0,u+2.0,v-0.18,v+0.18,6.55,7.25,mat='trim')  # decorative gable/fishscale band
    s.brackets(((HX0+3,HV1+1.85),(HX1-3,HV1+1.85)),7.15,n=8)
    rows(s,((HX0+3,HV0),(HX1-3,HV0)),3,1.1,1.4,3.3); rows(s,((HX0+3,HV0),(HX1-3,HV0)),3,1.1,4.4,6.3)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 (2 story), pyramid ridge 11.2 scaled from photo; merged trace height 6.24 ML not used for house.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
