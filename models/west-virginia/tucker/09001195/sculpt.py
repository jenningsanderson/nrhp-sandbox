#!/usr/bin/env python3
"""Meyer, Herman August, House (287 Thomas Ave., Davis).
Evidence: c.1891 Italianate 2.75-story 5-bay central-passage I-house, T-plan rear wing, coursed rubble stone foundation, asbestos shingles over German siding, intersecting gable asphalt roof, pair interior facade gables semicircular windows, 1-story hip front porch c.8 ft enclosed sash (orig open sawn/turned), flat-topped 1/1 sash molded surrounds, French windows+shutters facade 1st, 2-story bay windows E/W gable ends, rear deck/enclosed side porch. Photos embedded in Text viewed: white house, steep gables, bay windows, enclosed porch.
MATCH: Top score 90 point-in-footprint, 120.9 m2, 10.4x12.5 m frame. Accepted. Photos PDF placeholder; photos embedded in Text PDF viewed.
Frame u at 13 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="09001195"; NAME='Meyer, Herman August, House'; GERS="59f192b7-ce19-4b82-a99a-d605c5342a4d"
ANG=13; EAVE=7.6; TOTAL=11.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="siding"
ANCHOR=(-79.46296431666667, 39.129809533333336)
FOOTPRINTS=[
 {'gersId': '59f192b7-ce19-4b82-a99a-d605c5342a4d', 'version': 2, 'outline': [[-79.462992, 39.1297511], [-79.4628752, 39.129772], [-79.4629078, 39.1298816], [-79.463013, 39.1298628], [-79.4629932, 39.1297959], [-79.4630047, 39.1297938], [-79.462992, 39.1297511]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d19332a9a1dd53c05d8f1daf9b90434049884dbf9fdd53c0e0f76f5e9c9043400d840948a0dd53c0132dd4f59f904340dd274701a2dd53c0c67b1f589f9043404e113baea1dd53c0d3d3ec269d9043403c1977dea1dd53c09e1c4f159d904340d19332a9a1dd53c05d8f1daf9b904340",-79.46296431666667,39.129809533333336)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: front +v
    s.box(-5.2,5.2,-2.6,4.6,0,0.65,mat='trim')
    s.walls(-5.0,5.0,-2.4,4.4,0.65,7.6)
    s.roof_gable(-5.0,5.0,-2.4,4.4,7.6,10.6,axis='u',over=0.45)
    s.walls(-2.8,2.8,-5.8,-2.4,0.65,6.8)  # rear T wing
    s.roof_gable(-2.8,2.8,-5.8,-2.4,6.8,9.4,axis='v',over=0.35)
    # Stage-5: 2-storey end bays as faceted prisms INSIDE footprint frame
    # (outer face |u|=5.15 <= 5.2 half-frame; was cyl extent 6.95)
    BAYS=[]
    for sx in (-1,1):
        pts=[(sx*4.6,-0.6),(sx*5.15,0.0),(sx*5.15,2.0),(sx*4.6,2.6)]
        if sx<0: pts=pts[::-1]
        s.prism(pts,0.65,6.9,mat='wall')
        cap=[(sx*4.55,-0.7),(sx*5.2,-0.05),(sx*5.2,2.05),(sx*4.55,2.7)]
        if sx<0: cap=cap[::-1]
        s.prism(cap,6.9,7.15,mat='trim',cap='roof')  # bay cornice cap
        BAYS.append(pts)
    s.walls(-5.0,5.0,4.4,6.7,0.65,3.55)  # enclosed hip front porch
    s.roof_hip(-5.0,5.0,4.4,6.7,3.55,4.55,inset=2.2)
    s.walls(-2.6,-0.4,2.2,4.4,7.6,9.6,sides="EW"); s.roof_gable(-2.6,-0.4,2.2,4.4,9.6,11.0,axis='v',over=0.2)  # facade interior gable
    s.walls(0.4,2.6,2.2,4.4,7.6,9.6,sides="EW"); s.roof_gable(0.4,2.6,2.2,4.4,9.6,11.0,axis='v',over=0.2)
    # openings/features
    W(((-5.0,6.7),(5.0,6.7)),[0.14,0.32,0.68,0.86],1.25,1.0,3.25)
    W(((-5.0,6.7),(5.0,6.7)),[0.5],1.25,0.65,3.25,'door')
    W(((-5.0,4.4),(5.0,4.4)),[0.1,0.3,0.5,0.7,0.9],0.95,4.6,7.0)  # restored 5-bay upper front incl. centre
    W(((-2.6,4.4),(-0.4,4.4)),[0.5],0.85,8.35,9.25,'disc'); W(((0.4,4.4),(2.6,4.4)),[0.5],0.85,8.35,9.25,'disc')
    for pts in BAYS:  # window on each exposed bay facet, both floors
        for i in range(3):
            seg=(pts[i],pts[i+1]) if pts[0][0]>0 else (pts[i+1],pts[i])
            W(seg,[0.5],0.72,1.3,3.4); W(seg,[0.5],0.72,4.5,6.6)
    W(((2.8,-5.8),(-2.8,-5.8)),[0.3,0.7],1.0,1.3,3.3); W(((2.8,-5.8),(-2.8,-5.8)),[0.3,0.7],1.0,4.4,6.4)
    # materials/refinement
    s.band(-5.0,5.0,-2.4,4.4,7.25,7.6,mat='trim',off=0.08)
    s.brackets(((-5.0,4.45),(5.0,4.45)),7.25,n=10)
    s.chimney(0,-1.2,9.6,11.4,w=0.75)
    s.steps(((-5.0,6.7),(5.0,6.7)),0.5,w=1.9,top=0.65,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/total 11.0 from 2.75 stories+steep gables/photo; Overture height 3.35 not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
