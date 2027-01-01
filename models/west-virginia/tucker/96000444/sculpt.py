#!/usr/bin/env python3
"""Western Maryland Depot (166 1/2 Main St., Parsons).
Evidence: Western Maryland/Parsons Depot 70x24 ft rectangle, 12-ft 3-sided bay track/east side projecting 4 ft, 1-story German novelty siding Stick, intersecting gable metal batten-seam roof overhang shelter platform, exposed rafter tails large brackets, cupola removed, 2/2 sash wood hoods 3 bays sides, paired 1/1 bay front, freight doors 6 ft 4-panel diagonal each east/west x2, entrance doors transoms hoods, king-post gable trusses dropped finials, freight room south 42 ft. Photo viewed west elevation.
MATCH: Top score 90 point-in-footprint name 'Parson\'s Station', 292.0 m2, 12.6x23.6 m frame vs 21.3x7.3+bay - converges. Accepted.
Frame u at 161 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="96000444"; NAME='Western Maryland Depot'; GERS="cec47d82-ebcf-414d-85e2-17baae9066d3"
ANG=161; EAVE=3.9; TOTAL=6.4
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-79.680380825, 39.09568315)
FOOTPRINTS=[
 {'gersId': 'cec47d82-ebcf-414d-85e2-17baae9066d3', 'version': 2, 'outline': [[-79.6804057, 39.0958017], [-79.6804923, 39.0955999], [-79.680356, 39.0955646], [-79.6802693, 39.0957664], [-79.6804057, 39.0958017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c46059c48beb53c05b33e83a438c4340826b932f8deb53c01d00169e3c8c4340cb68e4f38aeb53c0e2d3f7753b8c434043fe3e8889eb53c02007ca12428c4340c46059c48beb53c05b33e83a438c4340",-79.680380825,39.09568315)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: long axis v, track bay +u
    s.box(-3.65,3.65,-10.65,10.65,0,0.5,mat='trim')
    s.walls(-3.65,3.65,-10.65,10.65,0.5,3.9)
    s.roof_gable(-3.65,3.65,-10.65,10.65,3.9,6.4,axis='v',over=0.55)
    # Stage-5: track bay shortened to documented 12 ft (3.66 m) long, projecting 4 ft (1.22 m)
    s.prism([(3.65,-0.93),(4.87,-0.2),(4.87,2.0),(3.65,2.73)],0.5,3.9,mat='wall')  # 3-sided track bay
    s.roof_gable(3.65,4.87,-0.93,2.73,3.9,5.3,axis='u',over=0.5)  # central cross gable over bay
    # shelter platform to footprint width (frame 12.6 m): deck + sloped canopy on posts, track side;
    # narrower west platform. Footprint evidently includes platform - now modelled, not just flagged.
    s.box(3.65,6.15,-10.65,10.65,0,0.5,mat='trim')  # east platform deck
    s.roof_shed_u(3.65,6.05,-10.65,10.65,3.95,3.15,over=0.2,mat='roof')  # shelter canopy
    for v in (-10.2,-6.8,-3.4,0.0,3.4,6.8,10.2): s.column(5.85,v,0.5,3.2,r=0.11)
    s.box(-5.55,-3.65,-10.65,10.65,0,0.5,mat='trim')  # west platform deck
    s.roof_shed_u(-5.45,-3.65,-10.65,10.65,3.15,3.95,over=0.2,mat='roof')
    for v in (-10.2,-6.8,-3.4,0.0,3.4,6.8,10.2): s.column(-5.3,v,0.5,3.2,r=0.11)
    # openings/features
    # 6-ft diagonal-panel freight doors x2 each east/west, distinct from sash
    def freight(u,v,side):
        seg=((u,v-1.6),(u,v+1.6)) if side>0 else ((u,v+1.6),(u,v-1.6))
        W(seg,[0.5],1.83,0.5,3.3,'door')
        for i in range(4):  # diagonal panel read: stepped trim across door face
            s.box(u+side*0.02,u+side*0.14,v-0.8+i*0.42,v-0.38+i*0.42,0.75+i*0.55,1.15+i*0.55,mat='trim')
        s.box(u+side*0.02,u+side*0.2,v-1.05,v+1.05,3.3,3.52,mat='trim')  # hood
    freight(3.65,-7.6,1); freight(3.65,-3.6,1); freight(-3.65,7.0,-1); freight(-3.65,-7.0,-1)
    W(((3.65,2.73),(3.65,10.65)),[0.35,0.75],1.05,1.2,3.2)
    W(((4.87,-0.2),(4.87,2.0)),[0.28,0.72],0.85,1.2,3.2)  # paired bay windows
    W(((-3.65,10.65),(-3.65,-10.65)),[0.383,0.617],1.05,1.2,3.2)  # west sash v=+/-2.5, clear of freight
    W(((-3.65,10.65),(-3.65,-10.65)),[0.5],1.15,0.5,3.3,'door')  # west entrance
    # wood hoods over sash/entrance
    for (u,v,side) in [(3.65,5.5,1),(3.65,8.67,1),(-3.65,2.5,-1),(-3.65,-2.5,-1),(-3.65,0,-1)]:
        s.box(u+side*0.02,u+side*0.22,v-0.72,v+0.72,3.22,3.45,mat='trim')
    W(((-3.65,-10.65),(3.65,-10.65)),[0.3,0.7],1.05,1.2,3.2)
    W(((3.65,10.65),(-3.65,10.65)),[0.25,0.5,0.75],1.05,1.2,3.2)
    W(((3.65,-10.65),(3.65,10.65)),[0.82],1.15,0.5,3.35,'door')
    # materials/refinement
    s.brackets(((4.55,-10.65),(4.55,10.65)),3.75,n=12); s.brackets(((-4.55,10.65),(-4.55,-10.65)),3.75,n=12)
    s.band(-3.65,3.65,-10.65,10.65,3.55,3.9,mat='trim',off=0.07)
    s.box(-0.09,0.09,10.55,10.75,5.5,6.55,mat='trim'); s.box(-0.09,0.09,-10.75,-10.55,5.5,6.55,mat='trim')  # dropped finials
    # king-post gable trusses both ends: tie beam, king post, stepped diagonal struts
    for v in (10.68,-10.68):
        s.box(-3.4,3.4,v-0.09,v+0.09,3.95,4.18,mat='trim')
        s.box(-0.11,0.11,v-0.09,v+0.09,4.18,6.25,mat='trim')
        for sx in (-1,1):
            for i in range(3):
                s.box(sx*(0.3+i*0.95),sx*(1.25+i*0.95),v-0.08,v+0.08,5.75-i*0.55,5.98-i*0.55,mat='trim')
    # chimney removed stage-5: unevidenced (cupola was removed, not modelled)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9/total 6.4 from 1-story depot+gable/photo; Overture height 4.09 close to eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
