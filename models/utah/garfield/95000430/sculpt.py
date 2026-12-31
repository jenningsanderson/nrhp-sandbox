#!/usr/bin/env python3
"""Administration Building, Old (Bryce Canyon National Park, Bryce Canyon).
Evidence: Old Administration Building (HS-31), Bryce Canyon: T-shaped log building on stone foundation, ventral saddle notches, chopper-cut staggered log ends, vertical-log gable infill, dark-brown stained logs, green window trim, cross-gable wood-shingle roofs doubled every fifth course, east central open porch with cross-gable roof on log columns and exposed king-post truss, eight-light casements flanking entry, picture windows north/west (Section 7; Photos pp.1-3 viewed).
MATCH: Top named 'Old Administration Building' b0cce053 score 58.7, 2.6 m, 142 m2, name-sim 0.85. Anchor verified.
Frame u at 4 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="95000430"; NAME='Administration Building, Old'; GERS="b0cce053-3718-4bcf-88b5-10997851353a"
ANG=4; EAVE=3.2; TOTAL=5.6
WALL=[0.4, 0.28, 0.18, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.2, 0.35, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-112.16509854166667, 37.63152579166667)
FOOTPRINTS=[
 {'gersId': 'b0cce053-3718-4bcf-88b5-10997851353a', 'version': 3, 'outline': [[-112.1652192, 37.631541], [-112.1652017, 37.6314724], [-112.1651163, 37.6314862], [-112.1651134, 37.6314748], [-112.1650355, 37.6314873], [-112.1650426, 37.6315151], [-112.1650232, 37.6315182], [-112.1650331, 37.6315569], [-112.1650542, 37.6315535], [-112.1650614, 37.6315816], [-112.1651428, 37.6315686], [-112.1651391, 37.6315539], [-112.1652192, 37.631541]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f62a8df3920a5cc0a48ae255d6d0424097af26aa920a5cc0cf296d16d4d042405622f543910a5cc00a70308ad4d042406848cb37910a5cc0c31f8f2ad4d0424075cb0ef18f0a5cc070ab6a93d4d04240995cd60e900a5cc010b79e7cd5d0424033c577bd8f0a5cc016ea9f96d5d042407bd0fde68f0a5cc0158843dbd6d0424051c47d3f900a5cc05116bebed6d042403fb5b05d900a5cc0af6076aad7d04240df4a1bb3910a5cc01b17693dd7d042409e7296a3910a5cc0a41419c2d6d04240f62a8df3920a5cc0a48ae255d6d04240",-112.16509854166667,37.63152579166667)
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
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.55,mat='trim')  # stone foundation
    s.walls(a,b,c0,d0,0.55,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.55)
    s.roof_gable(CU-Wd*0.20,CU+Wd*0.20,c0,d0,EAVE,TOTAL-0.5,axis='v',over=0.45)  # cross gable
    # eight-light casements flanking east entry; picture windows north/west
    W(((b,c0),(b,d0)),[0.2,0.8],1.15,1.0,2.65,'rect')
    W(((a,d0),(b,d0)),[0.25,0.75],2.1,0.95,2.65,'rect')
    W(((a,c0),(a,d0)),[0.5],2.1,0.95,2.65,'rect')
    W(((a,c0),(b,c0)),[0.18,0.42,0.66,0.88],1.0,1.0,2.65,'rect')
    W(((b,c0),(b,d0)),[0.5],1.2,0.55,2.7,'door')
    # east open porch: cross-gable on log columns, exposed king-post truss
    s.roof_gable(b,b+2.6,CV-2.6,CV+2.6,3.3,4.7,axis='u',over=0.35)
    s.box(b,b+2.6,CV-2.6,CV+2.6,0.3,0.55,mat='trim')
    for vv in (CV-2.35,CV+2.35): s.column(b+2.35,vv,0.55,3.3,0.16,mat='wall')
    s.box(b+2.22,b+2.48,CV-2.6,CV+2.6,3.05,3.3,mat='wall')  # tie beam
    s.box(b+2.22,b+2.48,CV-0.13,CV+0.13,3.3,4.55,mat='wall')  # king post
    for sgn in (-1,1):  # diagonal struts (stepped)
        for i in range(4):
            vv=CV+sgn*(0.35+0.5*i); hh=4.15-0.26*i
            s.box(b+2.24,b+2.46,vv-0.28,vv+0.28,hh,hh+0.22,mat='wall')
    s.steps(((b+2.6,CV-2.6),(b+2.6,CV+2.6)),0.5,w=2.0,top=0.55,n=3)
    # vertical-log gable infill on both gable ends
    for uu in (a,b):
        for i in range(7):
            vv=c0+(d0-c0)*(i+0.5)/7; hh=EAVE+(TOTAL-EAVE)*(1-abs(vv-CV)/(Dp/2))*0.92
            s.box(uu-0.09,uu+0.09,vv-0.11,vv+0.11,EAVE,hh,mat='wall')
    for i in range(6): s.band(a,b,c0,d0,0.8+i*0.42,0.88+i*0.42,mat='accent',off=0.035)  # log courses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2 m, total 5.6 m from Section 7/photo proportion and footprint scale; Overture height 4.628742694854736 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
