#!/usr/bin/env python3
"""Smith, Jesse N., House (45 W. 100 South, Parowan).
Evidence: Jesse N. Smith House 1856-58, 45 W 100 South, Parowan: 2-story stuccoed adobe I-house facing north to town square, rock basement, 1865 rear lean-to (modified saltbox profile, same roof pitch), symmetrical front: centered door, 2 large flanking lower windows, 3 upper 6/6 double-hung, wood lintels/sills, moulded skirted cornice with slight gable returns, 2 gable-end chimneys, full-length front porch with lathe-turned posts/simple entablature/boxed soffit, exposed adobe lower front wall. Text Section 7 + Photo p.1 (front, looking north to south) viewed.
MATCH: Point-in-footprint top candidate 87b40d7d (score 90, 110 m2, 9.8x11.2 m) rectangle matching I-house+lean-to+porch; margin large.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='75001807'; NAME='Smith, Jesse N., House'; GERS='87b40d7d-db7e-4868-a7ed-2be3ca2b2645'
ANG=0; EAVE=5.6; TOTAL=8.2
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='stucco'
ANCHOR=(-112.82839455, 37.840048124999996)
FOOTPRINTS=[
 {'gersId': '87b40d7d-db7e-4868-a7ed-2be3ca2b2645', 'version': 1, 'outline': [[-112.8284505, 37.8400986], [-112.8284505, 37.8399977], [-112.8283386, 37.8399976], [-112.8283386, 37.8400986], [-112.8284505, 37.8400986]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000005000000b6f63e5505355cc02b35d65988eb4240b6f63e5505355cc08c1b6d0b85eb4240ec40e77f03355cc0f75b960a85eb4240ec40e77f03355cc02b35d65988eb4240b6f63e5505355cc02b35d65988eb4240',-112.82839455,37.840048124999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-5.2,5.2,-5.9,5.9,0,0.55,mat='trim')
    s.walls(-4.9,4.9,-5.6,5.6,0.55,5.6)
    s.roof_gable(-4.9,4.9,-5.6,5.6,5.6,8.2,axis='u',over=0.45)
    s.roof_shed_v(-4.9,4.9,-5.6,-0.5,3.6,6.9,over=0.35)
 
    W((-4.9,5.6),(4.9,5.6),[0.22,0.78],1.25,1.0,3.3)
    W((-4.9,5.6),(4.9,5.6),[0.5],1.15,0.55,3.2,'door')
    W((-4.9,5.6),(4.9,5.6),[0.22,0.5,0.78],1.0,3.8,5.3)
    W((-4.9,-5.6),(4.9,-5.6),[0.3,0.7],1.0,1.0,3.1)
    W((4.9,-5.6),(4.9,5.6),[0.35,0.7],0.95,1.1,3.2)
    W((-4.9,-5.6),(-4.9,5.6),[0.35,0.7],0.95,1.1,3.2)
    s.roof_hip(-4.9,4.9,5.6,7.4,3.55,4.15,0.7,over=0.25)
    for u in (-4.5,-2.25,0,2.25,4.5): s.column(u,7.15,0.55,3.55,0.12)
    s.box(-4.9,4.9,5.6,7.4,0.3,0.57,mat='trim')
    s.steps(((-4.9,5.6),(4.9,5.6)),0.5,w=1.8,top=0.55,n=3)
 
    s.band(-4.9,4.9,-5.6,5.6,5.3,5.62,mat='trim',off=0.09)
    s.chimney(-4.7,0,6.8,8.7,0.8,mat='wall'); s.chimney(4.7,0,6.8,8.7,0.8,mat='wall')
    s.brackets(((-4.9,7.3),(4.9,7.3)),3.5,n=10)

    # stage-5: exposed adobe only as a low front band (was a panel covering the whole facade)
    s.seg((-4.9,5.6),(4.9,5.6),0.55,1.02,'wall',0.04); s.band(-4.9,4.9,-5.6,5.6,0.55,0.9,mat='trim',off=0.07)
    # symmetrical north front: wood lintels/sills, skirted cornice returns
    for u in (-2.74,0,2.74):
        s.box(u-0.72,u+0.72,5.58,5.82,3.32,3.56,mat='trim'); s.box(u-0.72,u+0.72,5.58,5.82,0.82,1.02,mat='trim')
    for u in (-2.74,0,2.74): s.box(u-0.62,u+0.62,5.58,5.82,5.32,5.56,mat='trim')
    for u in (-4.9,4.9): s.box(u-0.16,u+0.16,4.7,5.75,5.28,5.64,mat='trim')
    # full-length porch: entablature, boxed soffit, extra lathe posts, rail
    s.box(-4.9,4.9,7.02,7.34,3.22,3.56,mat='trim'); s.box(-4.9,4.9,5.6,7.4,3.42,3.58,mat='trim')
    for u in (-3.38,-1.12,1.12,3.38): s.column(u,7.15,0.57,3.55,0.11)
    s.rail(((-4.7,7.18),(4.7,7.18)),0.57,1.45,n=22)
    # regular sash on side/rear elevations + gable discs; saltbox lean-to door/windows
    W((4.9,-5.6),(4.9,5.6),[0.52],0.95,3.8,5.3); W((-4.9,-5.6),(-4.9,5.6),[0.52],0.95,3.8,5.3)
    W((-4.9,-5.6),(4.9,-5.6),[0.5],1.05,0.55,3.0,'door'); W((-4.9,-5.6),(4.9,-5.6),[0.5],0.9,3.8,5.0)
    s.win(((4.9,-5.6),(4.9,5.6)),0.5,0.75,6.2,7.0,'disc'); s.win(((-4.9,-5.6),(-4.9,5.6)),0.5,0.75,6.2,7.0,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 8.2 m from photo (2-story I-house, saltbox lean-to); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
