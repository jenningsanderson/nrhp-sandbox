#!/usr/bin/env python3
"""Peter Lofland House (417 N. Walnut St., Milford).
Evidence: NPS Text K-239 + Photo viewed (front/south). L-shaped 2-story 5-bay center-hall brick house c.1880 painted yellow, mansard roof with dormers (3 front, 2 each side), box cornice with ornate brackets, 2/2 windows with lintels+louvered shutters, porch over center 3 bays on turned posts with half-hip roof, south side projecting bay with half-hip roof+brackets, 2-story rear wing also mansard with 1 dormer each side, 1-story wing added inside L (not in footprint, omitted), elevated lot/retaining wall.
MATCH: top candidate score 39.7, dist 0.3m, area 198.5m2; plan reads main block west + rear wing east. Southern candidate abf11025 (140m2) is neighbouring house. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002321"; NAME="Peter Lofland House"; GERS="352be199-0442-483f-a457-cf2010f324bc"
ANG=0; EAVE=6.2; TOTAL=10.0
WALL=[0.86, 0.73, 0.47, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.14, 0.16, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-75.42836764285714, 38.9175844)
FOOTPRINTS=[
 {'gersId': '352be199-0442-483f-a457-cf2010f324bc', 'version': 4, 'outline': [[-75.4284639, 38.9176177], [-75.4284611, 38.9175144], [-75.4282412, 38.917518], [-75.4282435, 38.9176026], [-75.4283497, 38.9176008], [-75.4283502, 38.9176196], [-75.4284639, 38.9176177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000001081d9f36bdb52c089dd2d7f74754340ed061be86bdb52c0f6cda21c717543403033c74d68db52c0e4bed53a717543405fce6c5768db52c0bfdc8200747543401730dc146adb52c0486469f1737543400b0ff5166adb52c095151e8f747543401081d9f36bdb52c089dd2d7f74754340",-75.42836764285714,38.9175844)
T,_th=uv_transform(ANG)
def mansard(s,u0,u1,v0,v1,eave,brk,top):
    # Stage 5: true two-slope mansard (judge: was a straight steep hip with a
    # flat top box). Steep near-vertical lower slope pierced by the dormers,
    # a visible break/curb at `brk`, then a shallow upper slope to a small cap.
    s.roof_hip(u0,u1,v0,v1,eave,brk,inset=1.05,over=0.38)          # steep lower slope
    s.band(u0+0.95,u1-0.95,v0+0.95,v1-0.95,brk-0.12,brk+0.05,mat='trim',off=0.10)  # curb at break
    s.roof_hip(u0+1.0,u1-1.0,v0+1.0,v1-1.0,brk,top,inset=2.1,over=0.12)  # shallow upper slope
    cu,cv=(u0+u1)/2,(v0+v1)/2
    s.box(cu-1.15,cu+1.15,cv-1.9,cv+1.9,top-0.18,top,mat='roof')  # small flat cap only

def massing(s):
    s.box(-8.4,11.0,-7.8,4.0,0,0.5,mat='trim')  # raised foundation / elevated lot plinth
    s.walls(-8.2,1.5,-7.6,3.8,0,6.2)  # main block, facade west
    mansard(s,-8.2,1.5,-7.6,3.8,6.2,8.35,9.7)
    s.walls(1.5,10.9,-6.5,1.9,0,6.0)  # two-story rear wing
    mansard(s,1.5,10.9,-6.5,1.9,6.0,7.95,9.2)
    s.walls(-5.2,-1.4,-8.45,-7.6,0,5.4)  # south projecting bay
    s.roof_hip(-5.2,-1.4,-8.45,-7.6,5.4,6.3,inset=0.45,over=0.15)  # bay half-hip
    s.box(-9.7,-8.2,-5.2,1.4,0,0.5,mat='trim')  # porch deck, center 3 bays
    s.roof_hip(-9.8,-8.1,-5.3,1.5,3.6,4.35,inset=0.85,over=0.12)  # porch half-hip roof

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-8.2,-7.6),(-8.2,3.8),[0.12,0.31,0.69,0.88],0.95,1.0,2.85); W((-8.2,-7.6),(-8.2,3.8),[0.12,0.31,0.5,0.69,0.88],0.95,3.9,5.7)  # 5-bay facade
    W((-8.2,-7.6),(-8.2,3.8),[0.5],1.15,0.5,2.95,"door")  # center-hall door
    W((-5.2,-8.45),(-1.4,-8.45),[0.25,0.5,0.75],0.85,1.0,2.8); W((-5.2,-8.45),(-1.4,-8.45),[0.25,0.5,0.75],0.85,3.8,5.2)  # south bay windows
    W((-8.2,3.8),(1.5,3.8),[0.3,0.7],0.9,1.0,2.85); W((-8.2,3.8),(1.5,3.8),[0.3,0.7],0.9,3.9,5.7)  # north side
    W((1.5,-6.5),(10.9,-6.5),[0.3,0.7],0.9,1.0,2.8); W((1.5,-6.5),(10.9,-6.5),[0.3,0.7],0.9,3.85,5.6)
    W((1.5,1.9),(10.9,1.9),[0.35,0.75],0.9,1.0,2.8); W((10.9,-6.5),(10.9,1.9),[0.35,0.65],0.9,1.0,2.8)  # rear wing N/E
    for v in (-5.3,-1.9,1.5): s.dormer(-7.7,v,"W",6.35,w=1.0,h=1.5,depth=1.25)  # 3 front dormers
    for u in (-5.8,-1.0):
        s.dormer(u,-7.1,"S",6.35,w=1.0,h=1.5,depth=1.25); s.dormer(u,3.3,"N",6.35,w=1.0,h=1.5,depth=1.25)  # 2 dormers each side
    s.dormer(6.2,-6.0,"S",6.15,w=1.0,h=1.3,depth=1.2); s.dormer(6.2,1.4,"N",6.15,w=1.0,h=1.3,depth=1.2)  # rear wing dormers, heads below mansard break

def refine(s):
    s.band(-8.2,1.5,-7.6,3.8,5.85,6.2,mat='trim',off=0.13)  # bracketed box cornice
    s.brackets(((-8.35,-7.4),(-8.35,3.6)),5.85,n=12)
    for v in (-4.9,-1.9,1.1): s.column(-9.5,v,0.5,3.6,0.1)  # turned porch posts
    s.brackets(((-9.5,-5.0),(-9.5,1.2)),3.6,n=7)
    for v in (-6.23,-4.07,0.27,2.43):  # louvered shutters, facade
        for dv in (-0.72,0.72): s.box(-8.34,-8.2,v+dv-0.2,v+dv+0.2,1.0,2.85,mat='accent')
    s.chimney(-3.4,-1.9,8.6,10.0,w=0.85,mat='wall')
    s.steps(((-8.2,-7.6),(-8.2,3.8)),0.5,w=2.0,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2 m, mansard top 10.0 m from Photo (2-story + dormered mansard); Overture height 4.68 m is not total, unused.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
