#!/usr/bin/env python3
"""Utah Parks Company Service Station (Bryce Canyon National Park, Bryce Canyon).
Evidence: Utah Parks Company Service Station, Bryce Canyon: irregular one-story, concrete foundation, curved west wall of rough-cut regularly coursed local stone extending beyond other walls, small stone chimney, glass/wood-panel south/east/north elevations, picture windows with smaller upper windows, glass-light door, overhead sliding garage door to lift room, east canopy on steel posts over former pump island (Section 7; Photos pp.1-3 viewed).
MATCH: Top named 'Historic Service Station' b60c90cf score 52, 4.4 m, 200 m2, name-sim 0.66, margin decisive. Anchor verified.
Frame u at -66 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="95000426"; NAME='Utah Parks Company Service Station'; GERS="b60c90cf-0ba5-4adf-907f-980cecf69014"
ANG=-66; EAVE=3.4; TOTAL=3.7
WALL=[0.7, 0.58, 0.45, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.25, 0.3, 0.33, 1]; TEXTURE="stone"
ANCHOR=(-112.16703918666667, 37.62934241999999)
FOOTPRINTS=[
 {'gersId': 'b60c90cf-0ba5-4adf-907f-980cecf69014', 'version': 2, 'outline': [[-112.166985, 37.6293655], [-112.1669939, 37.629409], [-112.1670242, 37.6294322], [-112.167042, 37.6294219], [-112.1670614, 37.6294042], [-112.1670849, 37.6293833], [-112.1671049, 37.6293575], [-112.1671164, 37.6293326], [-112.1671239, 37.629306], [-112.1671259, 37.6292691], [-112.1670602, 37.6292625], [-112.1670562, 37.6292979], [-112.1669167, 37.6292561], [-112.1668943, 37.6292947], [-112.1669979, 37.6293438], [-112.166985, 37.6293655]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000000b7bdae1af0a5cc087dd770c8fd042406ac82e07b00a5cc06f675f7990d04240ff284586b00a5cc05006fd3b91d04240bdc3edd0b00a5cc06ef195e590d04240225b4c22b10a5cc0877b1b5190d04240f349dd84b10a5cc00413c9a18fd042401620c0d8b10a5cc004ff5bc98ed042400428fc08b20a5cc040a77bf88dd0424052387128b20a5cc09a9658198dd0424022b4d430b20a5cc01271cee38bd04240a5dd431db10a5cc0b30c71ac8bd0424005e67c0cb10a5cc082f865d58cd0424000ea61c3ae0a5cc07d27c1768bd04240e2186e65ae0a5cc0e8058eba8cd042400bc0f517b00a5cc05e786f568ed042400b7bdae1af0a5cc087dd770c8fd04240",-112.16703918666667,37.62934241999999)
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
    # curved rough-cut stone west wall exposed beyond other walls/roof
    arc=[(a+2.6-Dp*0.37*math.cos(math.radians(t)),CV+Dp*0.37*math.sin(math.radians(t))) for t in range(-75,76,15)]
    for i in range(len(arc)-1): s.seg(arc[i],arc[i+1],0,EAVE,mat='wall')  # curved stone wall, no cap disc
    s.box(a+1.0,b,c0,d0,0,0.4,mat='trim')
    s.walls(a+1.0,b,c0,d0,0.4,EAVE,sides='NES')
    s.box(a+0.7,b+0.2,c0-0.2,d0+0.2,EAVE,TOTAL,mat='roof')  # reduced flat roof mass
    # glass/wood-panel elevations: picture windows + smaller upper windows
    W(((a+1.0,c0),(b,c0)),[0.22,0.48,0.74],2.3,0.65,2.45,'rect')
    W(((a+1.0,c0),(b,c0)),[0.22,0.48,0.74],2.3,2.6,3.15,'rect')
    W(((a+1.0,d0),(b,d0)),[0.3,0.62],2.0,0.65,2.45,'rect')
    W(((a+1.0,d0),(b,d0)),[0.3,0.62],2.0,2.6,3.15,'rect')
    W(((a+1.0,c0),(b,c0)),[0.92],1.1,0.4,2.6,'door')  # glass-light door
    s.steps(((a+1.0,c0),(b,c0)),0.92,w=1.8,top=0.4,n=2)
    # overhead sliding garage door to lift room, east end
    W(((b,c0),(b,d0)),[0.5],3.6,0.15,2.9,'door')
    for hh in (0.85,1.55,2.25):
        s.seg((b,CV-1.8),(b,CV+1.8),hh,hh+0.09,mat='trim',off=0.1)
    # east canopy on steel posts over former pump island (open, no deck/rail)
    s.box(b,b+4.2,CV-3.2,CV+3.2,3.15,3.32,mat='roof')
    for uu in (b+0.4,b+3.9):
        for vv in (CV-2.9,CV+2.9): s.column(uu,vv,0,3.15,0.07,mat='accent')
    s.chimney(a+2.2,CV,EAVE-0.4,TOTAL+0.55,0.55,mat='wall')  # small stone chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m, total 3.9 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
