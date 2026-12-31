#!/usr/bin/env python3
"""Manina, Camillo, House (Approx. 1756 W 400 N, Spring Glenn).
Evidence: Two-story stone (lower) + brick (upper, salvaged roundhouse brick) house built into hillside, asphalt hipped roof, full-width two-story front (south) porch with pitched roof, 4 heavy posts main level + 8 posts upper, balustrades both levels, 3-bay symmetrical lower front, 4-bay upper front, wood-frame mule stall attached east, no rear fenestration. Photos pp.1-4 viewed (porch front, stone sides, hip roof).
MATCH: Nearest candidate 17.8 m, score 22.2, 232.3 m2 27.5x12.8 m angled trace incl porch/stall; address approximate, size/orientation converge. Identity held.
Frame u at -9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="99000618"; NAME='Manina, Camillo, House'; GERS="7d4d149f-f885-4fc5-8a82-f681caed0e3c"
ANG=-9; EAVE=6.8; TOTAL=9.6
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.5, 0.32, 0.24, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-110.84878385, 39.65940195)
FOOTPRINTS=[
 {'gersId': '7d4d149f-f885-4fc5-8a82-f681caed0e3c', 'version': 4, 'outline': [[-110.8486234, 39.6594225], [-110.848928, 39.6594599], [-110.8489443, 39.6593814], [-110.8486397, 39.659344], [-110.8486234, 39.6594225]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b36785d84fb65bc08fdfdbf467d44340282a1bd654b65bc000c3972e69d443400a28791a55b65bc09c4b169c66d443409665e31c50b65bc02b685a6265d44340b36785d84fb65bc08fdfdbf467d44340",-110.84878385,39.65940195)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(U0+3,U1-3,V0+2.2,V1,0,3.4)  # stone lower story
    s.walls(U0+3,U1-3,V0+2.2,V1,3.4,6.8)  # brick upper story
    s.roof_hip(U0+3,U1-3,V0+2.2,V1,6.8,9.6,4.5,over=0.55)
    s.roof_gable(U0+3,U1-3,V0,V0+2.6,6.8,8.0,axis='u',over=0.4)  # two-story porch pitched roof
    s.box(U0+3,U1-3,V0,V0+2.4,3.25,3.5,mat='trim')  # porch upper deck
    s.box(U0+3,U1-3,V0,V0+2.4,0,0.35,mat='trim')
    s.walls(U1-3,U1,V0+2.2,V1-1,0,3.0)  # east mule stall
    s.roof_shed_v(U1-3,U1,V0+2.2,V1-1,2.8,3.6)
    for t in (0.2,0.5,0.8): W((U0+3,V0+2.2),(U1-3,V0+2.2),[t],1.0,0.9,2.9)
    for t in (0.15,0.42,0.62,0.85): W((U0+3,V0+2.2),(U1-3,V0+2.2),[t],1.0,4.0,6.1)
    W((U0+3,V0+2.2),(U1-3,V0+2.2),[0.5],1.15,0.2,2.8,'door')
    W((U0+3,V0+2.2),(U0+3,V1),[0.5],0.9,0.9,2.7); W((U0+3,V0+2.2),(U0+3,V1),[0.5],0.9,4.0,6.0)
    for i in range(4): s.box(U0+3.6+i*(Wd-7.2)/3-0.14,U0+3.6+i*(Wd-7.2)/3+0.14,V0+0.1,V0+0.38,0.35,3.25,mat='trim')
    for i in range(8): s.column(U0+3.6+i*(Wd-7.2)/7,V0+0.25,3.5,6.8,0.09)
    s.rail(((U0+3.4,V0+0.25),(U1-3.4,V0+0.25)),3.5,4.45,n=16)
    s.rail(((U0+3.4,V0+0.25),(U1-3.4,V0+0.25)),0.35,1.3,n=16)
    s.band(U0+3,U1-3,V0+2.2,V1,3.3,3.55,mat='trim',off=0.08)  # stone/brick break
    s.chimney(CU+4,CV+1,8.2,10.1,0.75,mat='wall')
    # stage-5 fix: stone lower / brick upper, posts, balustrades, stall
    s.walls(U0+3,U1-3,V0+2.2,V1,3.4,6.8,mat='roof')
    for h in (0.7,1.4,2.1,2.8): s.band(U0+3,U1-3,V0+2.2,V1,h,h+0.1,mat='trim',off=0.05)
    for t in (0.2,0.5,0.8): W((U0+3,V0+2.15),(U1-3,V0+2.15),[t],1.15,0.85,3.0)
    for t in (0.14,0.4,0.63,0.86): W((U0+3,V0+2.15),(U1-3,V0+2.15),[t],1.15,3.95,6.2)
    for i in range(4): s.box(U0+3.6+i*(Wd-7.2)/3-0.2,U0+3.6+i*(Wd-7.2)/3+0.2,V0+0.05,V0+0.45,0.35,3.25,mat='trim')
    for i in range(8): s.column(U0+3.6+i*(Wd-7.2)/7,V0+0.25,3.5,6.8,0.12)
    s.rail(((U0+3.4,V0+0.25),(U1-3.4,V0+0.25)),3.5,4.5,n=20)
    s.rail(((U0+3.4,V0+0.25),(U1-3.4,V0+0.25)),0.35,1.35,n=20)
    W((U1-3,V0+2.2),(U1,V0+2.2),[0.5],1.6,0.15,2.6,'door')
    s.band(U1-3,U1,V0+2.2,V1-1,2.55,2.85,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8/hip top 9.6 m two stories + porch from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
