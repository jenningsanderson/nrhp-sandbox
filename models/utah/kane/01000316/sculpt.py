#!/usr/bin/env python3
"""Rider--Pugh House (17 W 100 S, Kanab).
Evidence: Rider-Pugh House 1892-94, 17 W 100 S, Kanab: 1.5-story red brick central-block-with-projecting-bays, sandstone foundation/water table, asphalt shingle roof originally striped alternating painted shingles (now two colors), pedimented sandstone lintels, date 1894 central front bay, scrolled brackets/paterae, dark/light blue and maroon painted wood cornice/gable trim, north/east/west porches rebuilt/restored, 2 brick chimneys. Text Section 7 + site plan + Photos pp.1-8 and c.1899 photo viewed.
MATCH: DUPLICATE POINT with Johnson (identical NRHP point/candidates): top GERS assigned to Johnson; Rider reassigned to next candidate e6558962 (52.7 m, 142 m2) by size convergence (c.3,000 sq ft over 3 floors implies c.140 m2 footprint vs Johnson larger cross-wing+box) and L/bay outline. Identity held pending address-level verification; duplicate-GERS avoided.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='01000316'; NAME='Rider--Pugh House'; GERS='e6558962-49ee-4680-985b-de61351cd216'
ANG=0; EAVE=4.6; TOTAL=7.4
WALL=[0.62, 0.32, 0.26, 1]; ROOF=[0.4, 0.35, 0.33, 1]; ACCENT=[0.15, 0.19, 0.28, 1]; TEXTURE='brick'
ANCHOR=(-112.52887873333333, 37.04736783333333)
FOOTPRINTS=[
 {'gersId': 'e6558962-49ee-4680-985b-de61351cd216', 'version': 2, 'outline': [[-112.5287963, 37.0473616], [-112.5287965, 37.0474151], [-112.528984, 37.0474151], [-112.5289838, 37.047327], [-112.5288561, 37.0473268], [-112.5288557, 37.0473614], [-112.5287963, 37.0473616]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000007000000bbaf6fccd7215cc00a8be5f10f864240506f46cdd7215cc015ebafb211864240dd06b5dfda215cc015ebafb2118642404947dededa215cc0e19ba6cf0e864240917241c7d8215cc0b71cf9cd0e86424067f393c5d8215cc0e00b38f00f864240bbaf6fccd7215cc00a8be5f10f864240',-112.52887873333333,37.04736783333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-9.7,7.6,-4.8,5.5,0,0.65,mat='trim')
    s.walls(-9.4,7.3,-0.7,5.2,0.65,4.6)
    s.walls(-9.3,2.0,-4.5,-0.7,0.65,4.6)
    s.roof_hip(-9.4,7.3,-4.5,5.2,4.6,7.4,4.2,over=0.5)
    s.roof_gable(-4.5,1.5,-4.5,0.5,4.6,6.9,axis='v',over=0.4)
    s.box(2.0,5.2,-5.4,-4.5,0.65,3.5,mat='wall')
    s.roof_gable(2.0,5.2,-5.4,-4.5,3.5,4.6,axis='v',over=0.25)
 
    W((-9.4,5.2),(7.3,5.2),[0.2,0.45,0.72],1.05,1.1,3.5)
    W((-9.4,5.2),(7.3,5.2),[0.58],1.15,0.65,3.3,'door')
    W((-9.3,-4.5),(2.0,-4.5),[0.3,0.68],1.05,1.1,3.5)
    W((7.3,-0.7),(7.3,5.2),[0.5],1.05,1.1,3.5)
    W((-9.4,-4.5),(-9.4,5.2),[0.35,0.7],1.0,1.1,3.4)
    for u in (-6.5,3.6): s.dormer(u,4.4,'N',4.35,w=1.5,h=1.6,depth=1.6)
    s.roof_hip(-6.0,2.0,5.2,7.0,3.3,3.95,0.7,over=0.25)
    for u in (-5.6,-2.0,1.6): s.column(u,6.75,0.65,3.3,0.14)
    s.roof_hip(7.3,9.0,-0.5,4.5,3.3,3.95,0.6,over=0.25)
    for v in (-0.1,2.0,4.1): s.column(8.75,v,0.65,3.3,0.14)
    s.rail(((-5.8,6.75),(1.8,6.75)),0.65,1.55,n=12)
 
    s.band(-9.4,7.3,-0.7,5.2,4.3,4.62,mat='accent',off=0.1)
    s.chimney(-5.5,2.2,6.3,7.8,0.75,mat='wall'); s.chimney(3.5,2.2,6.3,7.8,0.75,mat='wall')
    s.brackets(((-9.4,5.35),(7.3,5.35)),4.25,n=12)
    for u in (-7.5,-3.5,0.5,4.5): s.box(u-0.5,u+0.5,5.18,5.34,3.55,3.85,mat='trim')
    s.steps(((-9.4,5.2),(7.3,5.2)),0.58,w=1.8,top=0.65,n=3)

    # stage-5: projecting front (north) bay with pedimented lintels + 1894 date panel, through the porch
    s.box(-1.6,1.6,5.2,6.15,0.65,4.6,mat='wall'); s.roof_gable(-1.6,1.6,5.2,6.15,4.6,6.25,axis='v',over=0.22)
    W((-1.6,6.15),(1.6,6.15),[0.5],1.15,1.1,3.5); W((-1.6,6.15),(1.6,6.15),[0.5],0.85,3.85,4.45)
    s.box(-0.75,0.75,6.13,6.32,4.62,5.15,mat='trim')
    for u in (-6.06,-1.88,2.9):
        s.box(u-0.72,u+0.72,5.18,5.4,3.52,3.82,mat='trim'); s.box(u-0.5,u+0.5,5.18,5.36,3.82,4.02,mat='trim')
    # cross-gables over projecting end bays break the one long low roof
    s.roof_gable(2.0,7.3,-0.7,5.2,4.6,6.75,axis='v',over=0.35)
    s.roof_gable(-9.4,-4.4,-4.5,5.2,4.6,6.75,axis='v',over=0.35)
    W((7.3,-0.7),(7.3,5.2),[0.5],0.95,3.75,4.5); W((-9.4,-4.5),(-9.4,5.2),[0.5],0.95,3.75,4.5)
    # north/east porches get decks, entablatures, rails; west porch added
    s.box(-6.0,2.0,5.2,7.0,0.4,0.67,mat='trim'); s.box(-6.0,2.0,6.62,6.9,3.02,3.32,mat='trim')
    s.box(7.3,9.0,-0.5,4.5,0.4,0.67,mat='trim'); s.rail(((8.78,-0.3),(8.78,4.3)),0.67,1.55,n=11)
    s.box(-11.1,-9.4,-1.0,4.5,0.4,0.67,mat='trim'); s.roof_hip(-11.1,-9.4,-1.0,4.5,3.3,3.95,0.6,over=0.22)
    for v in (-0.6,1.75,4.1): s.column(-10.85,v,0.67,3.3,0.15)
    s.rail(((-10.88,-0.8),(-10.88,4.3)),0.67,1.55,n=12)
    # scrolled-bracket rows + paterae discs; regular sash on south/east/west
    s.brackets(((7.45,-0.7),(7.45,5.2)),4.25,n=7); s.brackets(((-9.55,-4.5),(-9.55,5.2)),4.25,n=9)
    for u in (-4.0,0.6,5.0): s.win(((-9.4,5.2),(7.3,5.2)),(u+9.4)/16.7,0.42,3.95,4.4,'disc')
    W((-9.3,-4.5),(2.0,-4.5),[0.5],1.05,1.1,3.5); W((2.0,-5.4),(5.2,-5.4),[0.5],1.0,1.1,3.0)
    W((7.3,-0.7),(7.3,5.2),[0.18,0.82],1.0,1.1,3.5); W((-9.4,-4.5),(-9.4,5.2),[0.52],1.0,1.1,3.4)
    s.band(-9.4,7.3,-4.5,5.2,0.65,1.0,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.4 m from photos (1.5 story, steep roof); Overture height 3.8 m rejected as ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
