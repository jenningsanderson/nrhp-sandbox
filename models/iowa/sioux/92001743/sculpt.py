#!/usr/bin/env python3
"""Fleshman, Charles M. and Emma M. Fischer, House, 919 9th St. Hawarden (92001743).
1889 balloon-frame 1.5-story cross-gabled upright-and-wing, about 45x40 ft, faces S (9th St) at NW corner 9th/K: S asymmetrical facade side-gable + 2 front gables (over bay window; over 2nd-story door in recessed W wing), narrow flat-roofed W porch balustrade/columns/fretwork, weatherboard/cornerboards, narrow 1/1 windows gabled cornices, bay paired Italianate brackets/panelled spandrel; ca.1897-1905 E Queen Anne 1-story porch full E facade slightly hipped, spindlework/turned columns/balustrade, small N kitchen wing+porch, red brick chimneys (pots missing). Photo 1 confirms S/W porch+balustrade, bay right. Footprint point-in 136m2 14.9x9.6m. footprintProblem: depth 9.6m vs nomination 40ft/12.2m - porches/kitchen wing outside ML outline; modelled within outline, E porch compressed.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '27c2e789-dba4-482e-90ee-532ea6902e72', 'version': 4, 'outline': [[-96.4813073, 42.9958596], [-96.4813104, 42.995776], [-96.4811309, 42.9957724], [-96.4811277, 42.9958559], [-96.4813073, 42.9958596]]},
]
import math, sys
from pathlib import Path
REF="92001743"; NAME="Fleshman, Charles M. and Emma M. Fischer, House"; GERS="27c2e789-dba4-482e-90ee-532ea6902e72"
ANG=0; EAVE=5.6; TOTAL=8.8
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.42, 0.38, 0.36, 1]; ACCENT=[0.32, 0.4, 0.46, 1]; TEXTURE="siding"
ANCHOR=(-96.48121907, 42.99581597)
WKB="01030000000100000005000000de3422bdcd1e58c02eb4ce53787f454061ce22cacd1e58c023128596757f4540152642d9ca1e58c035215278757f4540c82cd6cbca1e58c0ab03c534787f4540de3422bdcd1e58c02eb4ce53787f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    s.walls(-7.2,2,-4.6,4.6,0,EAVE); s.roof_gable(-7.2,2,-4.6,4.6,EAVE,8.8,axis='u',over=0.45)
    s.walls(2,7.2,-4.6,4.6,0,5.0,sides='NES'); s.roof_gable(2,7.2,-4.6,4.6,5.0,7.9,axis='v',over=0.4)  # cross gable
    s.box(-1,3.4,4.6,6.2,0,3.6,mat='wall'); s.box(-1.2,3.6,4.4,6.4,3.6,3.95,mat='roof')  # N kitchen wing (outside outline)
    S=((7.2,-4.6),(-7.2,-4.6)); W=((-7.2,4.6),(-7.2,-4.6)); E=((7.2,-4.6),(7.2,4.6)); N=((-7.2,4.6),(7.2,4.6))
    s.box(3.4,6.6,-5.5,-4.6,0.5,4.3,mat='wall'); s.roof_hip(3.4,6.6,-5.5,-4.6,4.3,5.1,0.5,over=0.2)  # S bay window
    for t in (0.3,0.5,0.7): s.win(((6.6,-5.5),(3.4,-5.5)),t,0.95,1.1,3.7)
    s.win(S,0.62,1.15,0.4,3.1,kind='door'); s.win(S,0.45,1.0,0.9,3.3); s.win(S,0.82,1.0,4.0,5.9)
    s.dormer(5,-4.6,'S',5.0,w=2.4,h=1.9,depth=1.8); s.dormer(-4.5,-4.6,'S',EAVE-0.3,w=2.0,h=1.8,depth=1.6)  # front gables
    for seg,ts in [(W,(0.3,0.65)),(N,(0.2,0.45,0.8)),(E,(0.35,0.7))]:
        for t in ts: s.win(seg,t,0.95,1.0,3.3); s.win(seg,t,0.9,4.1,5.7)
    # W flat-roof porch + balustrade; E Queen Anne porch (compressed in outline)
    s.box(-7.2,-1.5,-6.0,-4.6,3.55,3.85,mat='roof')
    for u in (-6.9,-4.4,-1.9): s.column(u,-5.8,0.4,3.55,r=0.11)
    s.rail(((-7.0,-5.85),(-1.7,-5.85)),3.85,4.75,n=16); s.steps(((-1.5,-6.0),(-7.2,-6.0)),0.45,w=1.8,top=0.4,n=3)
    s.box(6.2,7.45,-4.6,4.6,3.3,3.6,mat='roof')
    for v in (-4.2,-1.5,1.5,4.2): s.column(7.3,v,0.3,3.3,r=0.11)
    s.rail(((7.38,-4.4),(7.38,4.4)),0.45,1.25,n=18)
    s.band(-7.2,7.2,-4.6,4.6,0,0.55,mat='trim',off=0.07); s.chimney(-3,0,7.6,9.6,w=0.85,mat='wall'); s.chimney(4.6,1.5,6.8,8.9,w=0.8,mat='wall')
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":3,"status":"pending-judge","heldReason":"pending-judge; footprintProblem evidence in README; anchor unverified"}))
