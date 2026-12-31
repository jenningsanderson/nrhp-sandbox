#!/usr/bin/env python3
"""National Park Service Housing, Old, Historic District (Bryce Canyon National Park, Bryce Canyon).
Evidence: Old NPS Housing Historic District, Bryce Canyon: nine buildings in loose cluster; modelled building is the cabin at the NRHP point, of HS-2 type: one-story rectangular, stone foundation, 8-inch rustic brown siding, side-gable wood-shingle roof, shingled gable ends, open entry porch with cross-gable roof, 4/2 windows, stone fireplace chimney (Section 7 HS-2 description; Photos pp.1-4 viewed, interiors). Other district buildings not modelled.
MATCH: Top 9438e25b score 63, 7.0 m, 52 m2, polygon-overlap 1.00; district complex — single nearest cabin modelled, identity (which HS number) held, anchor unverified.
Frame u at -88 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="95000424"; NAME='National Park Service Housing, Old, Historic District'; GERS="9438e25b-1e70-4c77-bb32-a041449be298"
ANG=-88; EAVE=2.9; TOTAL=4.7
WALL=[0.45, 0.32, 0.22, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-112.168932025, 37.63042015)
FOOTPRINTS=[
 {'gersId': '9438e25b-1e70-4c77-bb32-a041449be298', 'version': 3, 'outline': [[-112.1689116, 37.6304681], [-112.1689707, 37.6304604], [-112.1689524, 37.6303722], [-112.1688934, 37.6303799], [-112.1689116, 37.6304681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000907a9972cf0a5cc0ec55bf2db3d04240dd9e7b6ad00a5cc027b627edb2d042402a25ba1dd00a5cc05ea74709b0d04240a8604326cf0a5cc02347df49b0d04240907a9972cf0a5cc0ec55bf2db3d04240",-112.168932025,37.63042015)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.6,mat='trim')  # stone foundation
    s.walls(a,b,c0,d0,0.6,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.45,gable='roof')  # shingled gable ends
    # regular 4/2 window rhythm, uniform size
    W(((a,c0),(b,c0)),[0.14,0.38,0.62,0.86],0.85,1.15,2.45,'rect')
    W(((a,d0),(b,d0)),[0.14,0.38,0.62,0.86],0.85,1.15,2.45,'rect')
    W(((a,c0),(a,d0)),[0.5],0.85,1.15,2.45,'rect')
    # open entry porch with cross-gable roof on posts (no rail/deck box)
    W(((b,c0),(b,d0)),[0.5],1.1,0.6,2.6,'door')
    W(((b,c0),(b,d0)),[0.18,0.82],0.8,1.15,2.45,'rect')
    s.roof_gable(b,b+2.1,CV-1.7,CV+1.7,2.95,3.95,axis='u',over=0.3)
    for vv in (CV-1.5,CV+1.5): s.column(b+1.9,vv,0.45,2.95,0.11)
    s.box(b,b+2.1,CV-1.7,CV+1.7,0.25,0.45,mat='trim')
    s.steps(((b+2.1,CV-1.7),(b+2.1,CV+1.7)),0.5,w=1.8,top=0.45,n=3)
    s.chimney(CU,CV,EAVE-0.5,TOTAL+0.65,0.9,mat='wall')  # stone fireplace chimney
    s.band(a,b,c0,d0,0.6,0.78,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9 m, total 4.7 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
