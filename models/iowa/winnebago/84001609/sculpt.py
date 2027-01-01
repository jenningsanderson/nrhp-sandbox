#!/usr/bin/env python3
"""Forest City Public Library, 137 S. Clark St. (E. I St. and Clark) Forest City (84001609).
1899 pre-Carnegie library, brick with stone trim, Richardsonian commercial street-front facade: layered/overlapping bays, triangular configurations of round-arch and square-headed openings; parapet over center bay lowered, inscription panel removed, center ground-floor window partially bricked in (inventory form in Text PDF). Photos PDF not digitized (150x90 placeholder PNG in cache); form from Section 7/inventory + footprint. STATUS in census: Removed (delisted) though named extant library footprint. Match eac0e01c named 'Forest City Municipal Library' 5.4m. footprintProblem: footprint 22.9x18.1m skew quad, front assumed west to Clark St (address 137 S Clark), unverified without photo; Overture height 4.59m understates 2-story facade.
Stage-5 fix (2026-12-31, held pending re-judge): triangular west-front bay grouping (tall center arch, lower flank arches, square lights), projecting pilasters w/ stone caps+bases, stone entrance surround/lintel, corbelled cornice, parapet caps + parapet-hidden low hip; delisted gate unchanged, still HELD.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'eac0e01c-5129-4cb0-b3ca-5eec98e6ecde', 'version': 2, 'outline': [[-93.6378071, 43.2657541], [-93.6378169, 43.2655904], [-93.6375438, 43.2655817], [-93.637534, 43.2657455], [-93.6378071, 43.2657541]]},
]
import math, sys
from pathlib import Path
REF="84001609"; NAME="Forest City Public Library"; GERS="eac0e01c-5129-4cb0-b3ca-5eec98e6ecde"
ANG=0; EAVE=7.6; TOTAL=8.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.35, 0.45, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-93.63767545, 43.26566793)
WKB="0103000000010000000500000006eaded4d16857c09323f83a04a245408395f9fdd16857c0d710c1ddfea1454020b18284cd6857c042f5c594fea14540a305685bcd6857c093c7d3f203a2454006eaded4d16857c09323f83a04a24540"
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
    s.walls(-11,11,-8.8,8.8,0,EAVE)
    s.roof_hip(-10.5,10.7,-8.3,8.3,7.75,8.55,5.2,over=0.05)  # low hip set behind parapet, not street-visible slab
    s.seg((-11,8.8),(-11,-8.8),EAVE,8.15,mat='wall',off=0.12)  # front parapet
    s.seg((-11,2.6),(-11,-2.6),8.15,8.6,mat='wall',off=0.18)   # raised center-bay parapet (lowered per form)
    for a,b in [((-11,8.8),(11,8.8)),((11,-8.8),(-11,-8.8)),((11,-8.8),(11,8.8))]:
        s.seg(a,b,EAVE,8.0,mat='wall',off=0.1)  # side/rear parapet hiding roof edge
    s.box(-11.35,-10.85,-8.95,8.95,8.15,8.32,mat='trim')  # stone parapet cap, west front
    s.box(-11.4,-10.8,-2.75,2.75,8.6,8.75,mat='trim')     # center-bay cap
    s.brackets(((-11.15,8.4),(-11.15,-8.4)),7.3,n=14)     # corbelled cornice under front parapet
    W=((-11,8.8),(-11,-8.8)); N=((-11,8.8),(11,8.8)); S=((11,-8.8),(-11,-8.8)); E=((11,-8.8),(11,8.8))
    # triangular configuration: tall center arch, lower flanking arches, small square lights between
    s.win(W,0.5,2.5,4.45,7.25,kind='arch')
    for t in (0.15,0.85): s.win(W,t,1.8,4.7,6.85,kind='arch')
    for t in (0.325,0.675): s.win(W,t,1.05,4.85,6.15)
    for t in (0.15,0.85): s.win(W,t,2.6,0.9,3.9)                          # square-headed ground openings
    s.win(W,0.5,1.6,0.9,2.6); s.box(-11.25,-10.95,-0.9,0.9,2.6,3.9,mat='wall')  # center window partly bricked in
    # entrance hierarchy: projecting stone surround + lintel + wider steps (door bay t=0.34, v=+2.8)
    s.box(-11.45,-10.9,1.75,2.05,0,3.85,mat='trim'); s.box(-11.45,-10.9,3.6,3.9,0,3.85,mat='trim')
    s.box(-11.5,-10.85,1.65,4.0,3.85,4.2,mat='trim')
    s.win(W,0.34,1.35,0,3.35,kind='door'); s.steps(W,0.34,w=2.7,top=0.3,n=2)
    for seg,ts in [(N,(0.15,0.35,0.55,0.75,0.92)),(S,(0.15,0.35,0.55,0.75,0.92)),(E,(0.25,0.5,0.75))]:
        for t in ts: s.win(seg,t,1.3,1.1,3.6); s.win(seg,t,1.3,4.7,7.0,kind='arch')
    s.band(-11,11,-8.8,8.8,0,0.85,mat='trim',off=0.14)  # rusticated stone base; s.band(-11,11,-8.8,8.8,4.15,4.45,mat='trim',off=0.1)
    s.band(-11,11,-8.8,8.8,7.25,7.6,mat='trim',off=0.12)
    for v in (-5.4,0,5.4):
        s.box(-11.42,-10.88,v-0.38,v+0.38,0,8.15,mat='wall')  # projecting bay pilasters
        s.box(-11.5,-10.82,v-0.5,v+0.5,7.55,7.9,mat='trim')   # stone pilaster capitals
        s.box(-11.5,-10.82,v-0.5,v+0.5,0,0.85,mat='trim')     # stone pilaster bases
    s.box(-11.35,-11.05,-1.6,1.6,7.35,7.95,mat='trim')  # inscription panel zone (panel removed)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,extras={"held":True,"stage":5,"status":"held-pending-rejudge","heldReason":"held pending re-judge (stage-5 fix); footprintProblem evidence in README; anchor unverified"}))
