#!/usr/bin/env python3
"""Carskadon, Thomas R., House (Carskadon Rd., Keyser).
Evidence: Italianate/Second Empire brick house c.1866, 2.5-story five-bay main block plus 1-story northwest ell, painted white brick, hip-on-mansard roof, box cornice with curved brackets, segmental dormers (3 each NE/SW/SE, 1 NW), 6/6 sash, arched centre second-floor window, polygonal 1-story bays, centre entrance with sidelights/transom and pilasters, SW flat-roof porch. Photo: white 5-bay front, dark mansard with 3 dormers, arched centre window.
MATCH: Dist 0.6 m score 39.4, 161.7 m2 rectangle = main block; ell/bays/porch not separately traced, modelled at edges, flagged fragmented.
Frame u at 58 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000900"; NAME='Carskadon, Thomas R., House'; GERS="d5fa1f5b-c58b-427a-8f69-a970b9ccc9ff"
ANG=58; EAVE=7.2; TOTAL=10.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-78.98766610000001, 39.4314958)
FOOTPRINTS=[
 {'gersId': 'd5fa1f5b-c58b-427a-8f69-a970b9ccc9ff', 'version': 4, 'outline': [[-78.9877665, 39.4314706], [-78.9876492, 39.4314153], [-78.9875657, 39.431521], [-78.987683, 39.4315763], [-78.9877665, 39.4314706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006765fb9037bf53c0be17ba6d3ab74340eb7afda435bf53c03c3fd69d38b74340b009c44634bf53c0c34483143cb743402cf4c13236bf53c0461d67e43db743406765fb9037bf53c0be17ba6d3ab74340",-78.98766610000001,39.4314958)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: polygonal bays glazed (2 SW front + 1 NE rear per text,
    # two sash each, bracketed cornices), remaining dormers added
    # (3 SE + 1 NW; NE/SW 3 each verified), SW flat-roof entrance porch,
    # ell openings + screened porch, brackets all round, entrance
    # pilasters/sidelights/transom.
    s.box(-6.9,6.9,-5.9,5.9,0,0.8,mat='trim')
    s.walls(-6.9,6.9,-5.9,5.9,0.8,7.2)
    s.roof_hip(-6.9,6.9,-5.9,5.9,7.2,9.2,inset=1.1,over=0.45)
    s.roof_hip(-5.8,5.8,-4.8,4.8,9.2,10.4,inset=2.6,over=0.1)
    s.walls(-9.2,-6.9,-2.5,2.5,0.8,3.8); s.box(-9.4,-6.8,-2.7,2.7,3.8,4.05,mat='roof')
    W(((-9.2,-2.5),(-9.2,2.5)),[0.3,0.7],0.85,1.4,3.3)
    W(((-9.2,2.5),(-6.9,2.5)),[0.5],0.85,1.4,3.3); W(((-6.9,-2.5),(-9.2,-2.5)),[0.5],0.9,0.8,3.2,'door')
    # screened porch at ell north corner, brick half-wall
    s.box(-9.2,-6.9,2.5,4.3,0.8,1.7,mat='wall'); s.box(-9.35,-6.75,2.4,4.45,3.55,3.8,mat='roof')
    for u in (-9.0,-7.1): s.column(u,4.15,1.7,3.55,r=0.09)
    W(((-9.2,4.3),(-6.9,4.3)),[0.3,0.7],0.8,1.8,3.4)
    # polygonal bays: two front (SW), one rear (NE), glazed
    for cu,cv,sgn in ((-3.5,6.1,1),(3.5,6.1,1),(0,-6.1,-1)):
        s.cyl(cu,cv,1.5,0.8,4.0,seg=6)
        s.cyl(cu,cv,1.62,4.0,4.22,mat='trim',seg=6); s.cyl(cu,cv,1.55,4.22,4.38,mat='roof',seg=6)
        vf=cv+sgn*1.42
        W(((cu-1.1,vf),(cu+1.1,vf)),[0.3,0.7],0.68,1.5,3.6)
        W(((cu-1.42,cv),(cu-0.75,vf)),[0.5],0.55,1.5,3.6)
        W(((cu+0.75,vf),(cu+1.42,cv)),[0.5],0.55,1.5,3.6)
    # SW flat-roof entrance porch on brick piers, chamfered posts
    s.box(-1.5,1.5,5.9,7.9,0.8,1.15,mat='trim'); s.box(-1.65,1.65,5.85,8.05,4.15,4.42,mat='roof')
    for u in (-1.3,1.3):
        s.box(u-0.22,u+0.22,7.55,7.95,1.15,2.0,mat='wall'); s.column(u,7.75,2.0,4.15,r=0.11)
    s.rail(((-1.45,7.9),(-0.55,7.9)),1.15,2.0,n=4); s.rail(((0.55,7.9),(1.45,7.9)),1.15,2.0,n=4)
    W(((-6.9,5.9),(6.9,5.9)),[0.14,0.86],0.95,1.5,4.1); W(((-6.9,5.9),(6.9,5.9)),[0.14,0.32,0.68,0.86],0.9,4.9,6.9)
    W(((-6.9,5.9),(6.9,5.9)),[0.5],1.3,0.8,3.7,'door'); W(((-6.9,5.9),(6.9,5.9)),[0.5],0.95,5.0,6.8,'arch')
    W(((-6.9,5.9),(6.9,5.9)),[0.425,0.575],0.42,1.2,3.7)  # sidelights
    W(((-6.9,5.9),(6.9,5.9)),[0.5],1.5,3.75,4.1)  # transom
    for du in (-0.95,0.95): s.box(du-0.13,du+0.13,5.9,6.06,0.8,4.2,mat='trim')  # pilasters
    W(((6.9,-5.9),(6.9,5.9)),[0.3,0.7],0.95,1.5,4.1); W(((6.9,-5.9),(6.9,5.9)),[0.3,0.7],0.9,4.9,6.9)
    W(((-6.9,5.9),(-6.9,-5.9)),[0.3,0.7],0.95,4.9,6.9)
    W(((6.9,-5.9),(-6.9,-5.9)),[0.16,0.84],0.95,1.5,4.1); W(((6.9,-5.9),(-6.9,-5.9)),[0.2,0.5,0.8],0.9,4.9,6.9)
    for u in (-4.2,0,4.2): s.dormer(u,5.2,'N',7.5,w=1.15,h=1.45,depth=1.1)
    for u in (-4.2,0,4.2): s.dormer(u,-5.2,'S',7.5,w=1.15,h=1.45,depth=1.1)
    for v in (-3.6,0,3.6): s.dormer(6.2,v,'E',7.5,w=1.15,h=1.45,depth=1.1)
    s.dormer(-6.2,0,'W',7.5,w=1.15,h=1.45,depth=1.1)
    s.band(-6.9,6.9,-5.9,5.9,6.85,7.2,mat='trim',off=0.09)
    s.brackets(((-6.9,6.0),(6.9,6.0)),6.85,n=14); s.brackets(((6.9,-6.0),(-6.9,-6.0)),6.85,n=14)
    s.brackets(((7.0,-5.9),(7.0,5.9)),6.85,n=12); s.brackets(((-7.0,5.9),(-7.0,-5.9)),6.85,n=12)
    s.chimney(-3.8,0,8.6,11.0,w=0.9); s.chimney(3.8,0,8.6,11.0,w=0.9)
    s.steps(((-1.5,7.9),(1.5,7.9)),0.5,w=1.9,top=1.15,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m / total 10.4 m from nomination description + photo proportion; Overture height 5.366873741149902 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
