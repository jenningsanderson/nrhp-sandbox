#!/usr/bin/env python3
"""Christ Episcopal Church and Rectory, 4th and Center Sts., Douglas (80004046).
Evidence read/seen: NPS nomination Section 7 + Photos (digitized Text+Photos,
fetched to shared Wyoming NPS cache 2026-12-30; photos viewed as contact sheet).
1898 Gothic Revival wood church: steep gable nave, battlemented bell tower with 4 corner pinnacles/crosses and arched louvers, lancet stained glass, buttresses, vertical siding, lower side addition with lancets. Boundary excludes rectory/other structure, so church only. REASSIGNED from top unnamed rectangle to Overture-named 'Christ Episcopal Church' footprint (name+form convergence); orientation/massing within footprint provisional.
Local frame u east / v north (angle 0 deg); origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures. HELD at stage 3 (mean 2.5); stage 5 fix PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '6f6e9457-2fd7-4b3e-b45f-ecba9ec21122', 'version': 1, 'outline': [[-105.3822706, 42.7590909], [-105.3822712, 42.7593675], [-105.3823561, 42.7593674], [-105.382356, 42.7593409], [-105.3824963, 42.7593407], [-105.3824961, 42.7592265], [-105.3824186, 42.7592266], [-105.3824183, 42.7590907], [-105.3822706, 42.7590909]]},
]
import math, sys
from pathlib import Path
REF="80004046"; NAME="Christ Episcopal Church and Rectory"
GERS="6f6e9457-2fd7-4b3e-b45f-ecba9ec21122"
ANG=0; EAVE=5.5; TOTAL=21.3
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.34, 0.44, 0.54, 1]; TEXTURE="clapboard"
ANCHOR=(-105.3823854,42.7592564)
WKB="010300000001000000090000003a4e1b1f77585ac07918ffe329614540f98c9f2177585ac0991249f432614540453bb88578585ac0045372f3326145407bdb4c8578585ac0f201261532614540d3d5c2d17a585ac0c9827813326145403e16ecd07a585ac0d6e07d552e6145407418dd8b79585ac06ba054562e61454015f99a8a79585ac0509951e2296145403a4e1b1f77585ac07918ffe329614540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint bounds in local u/v (m about anchor): u -9.06..9.38, v -18.32..12.28
U0,U1,V0,V1=-9.06,9.38,-18.32,12.28
X0,X1,Y0,Y1=U0,U1,V0,V1
OUTLINE_UV=[(9.38, -18.29), (9.33, 12.28), (2.39, 12.27), (2.4, 9.34), (-9.06, 9.32), (-9.05, -3.31), (-2.71, -3.29), (-2.69, -18.32)]

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 5 (HELD stage-3 mean 2.5, footprintProblem one-of-several):
    # footprint decomposition read against Section 7 + photos -- E-W nave in
    # the middle block, slender tower at its NE corner protruding north,
    # lower addition on the documented SOUTH side (southern footprint block).
    # Orientation remains provisional (inferred, not documented); rectory is
    # excluded by the quoted verbal boundary (see README), not modelled.
    # Nave: x -9.06..9.38, v -3.31..9.32; steep gable, ridge along u.
    s.walls(X0,X1,-3.31,9.32,0,5.5)
    s.roof_gable(X0,X1,-3.31,9.32,5.5,10.3,axis="u",over=0.35)
    # South addition: x -2.71..9.38, v -18.32..-3.31; lower, no buttresses.
    s.walls(-2.71,X1,Y0,-3.31,0,3.6)
    s.roof_gable(-2.71,X1,Y0,-3.31,3.6,5.7,axis="v",over=0.3)
    # Slender NE bell tower 4.4x4.4 (was 7x7 keep), battlement cap slab.
    TX0,TX1,TV0,TV1=X1-4.4,X1,Y1-4.4,Y1
    s.walls(TX0,TX1,TV0,TV1,0,16.2)
    s.box(TX0-0.18,TX1+0.18,TV0-0.18,TV1+0.18,16.2,16.95,"wall")
    # Openings, regular rhythms, no overlaps. North nave lancets x4.
    for u in (-7.2,-4.2,-1.2,1.8):
        s.win(((u-1.5,9.32),(u+1.5,9.32)),0.5,1.25,1.7,4.7,"gothic")
        s.box(u-0.62,u+0.62,9.30,9.42,3.55,3.68,"trim")  # tracery transom
    # South nave lancets west of the addition x2.
    for u in (-7.2,-4.6):
        s.win(((u+1.5,-3.31),(u-1.5,-3.31)),0.5,1.25,1.7,4.7,"gothic")
        s.box(u-0.62,u+0.62,-3.43,-3.29,3.55,3.68,"trim")
    # West gable front (photo 1): entry centre, lancets flanking, rose above.
    s.win(((X0,-0.5),(X0,6.5)),0.5,1.7,0,3.1,"door")
    for v in (-1.6,7.6):
        s.win(((X0,v+1.4),(X0,v-1.4)),0.5,1.1,1.7,4.5,"gothic")
    s.win(((X0,-0.5),(X0,6.5)),0.5,1.7,6.2,7.9,"disc")
    s.steps(((X0,-0.5),(X0,6.5)),0.5,w=2.6,top=0.55,n=3)
    # East gable altar window + rose inset (Section 7), tracery divisions.
    s.win(((X1,-2.0),(X1,6.0)),0.5,2.7,1.9,5.4,"gothic")
    s.box(X1-0.02,X1+0.10,0.65,3.35,3.9,4.03,"trim")
    s.box(X1-0.02,X1+0.10,1.93,2.07,2.0,5.2,"trim")
    s.win(((X1,-2.0),(X1,6.0)),0.5,1.9,6.3,8.2,"disc")
    # Addition lancets: east x4, west x4, south gable x2 (regular).
    for v in (-15.8,-12.6,-9.4,-6.2):
        s.win(((X1,v-1.4),(X1,v+1.4)),0.5,1.05,1.25,3.25,"gothic")
        s.win(((-2.71,v+1.4),(-2.71,v-1.4)),0.5,1.05,1.25,3.25,"gothic")
    for u in (0.8,5.9):
        s.win(((u+1.4,Y0),(u-1.4,Y0)),0.5,1.05,1.25,3.25,"gothic")
    # Tower: entry + shed awning on east face (photo 2), lancet above,
    # four arched louvers per exposed face (N/E), west louvers as panels.
    s.win(((TX1,TV0),(TX1,TV1)),0.5,1.5,0,2.9,"door")
    s.roof_shed_u(TX1,TX1+1.15,TV0+0.7,TV1-0.7,3.55,3.15,over=0.08)
    s.steps(((TX1,TV0),(TX1,TV1)),0.5,w=2.2,top=0.55,n=3)
    s.win(((TX1,TV0),(TX1,TV1)),0.5,1.15,4.4,7.4,"gothic")
    s.win(((TX0,TV1),(TX1,TV1)),0.5,1.15,4.4,7.4,"gothic")
    for t in (0.20,0.40,0.60,0.80):
        s.win(((TX0,TV1),(TX1,TV1)),t,0.62,12.7,15.5,"gothic")
        s.win(((TX1,TV0),(TX1,TV1)),t,0.62,12.7,15.5,"gothic")
        v=TV0+4.4*t
        s.box(TX0-0.10,TX0+0.02,v-0.31,v+0.31,12.7,15.5,"accent")
    # Buttresses both nave sides (not on addition, per Section 7).
    for u in (-5.7,-2.7,0.3):
        s.box(u-0.35,u+0.35,9.32,9.90,0,3.7,"wall")
        s.box(u-0.30,u+0.30,9.32,9.72,3.7,4.5,"wall")
    for u in (-5.9,):
        s.box(u-0.35,u+0.35,-3.89,-3.31,0,3.7,"wall")
        s.box(u-0.30,u+0.30,-3.71,-3.31,3.7,4.5,"wall")
    # Shingled tower bands: light trim bands with thin dark courses,
    # segmented -- not the stage-3 black slabs.
    for h0,h1 in ((9.6,11.3),(15.55,16.2)):
        s.band(TX0,TX1,TV0,TV1,h0,h1,mat="trim",off=0.08)
        hh=h0+0.28
        while hh<h1-0.1:
            s.band(TX0,TX1,TV0,TV1,hh,hh+0.07,mat="roof",off=0.10)
            hh+=0.34
    # Battlements on all four tower faces.
    for i in range(5):
        u=TX0+0.25+i*0.88
        s.box(u,u+0.48,TV1-0.22,TV1+0.14,16.95,17.6,"wall")
        s.box(u,u+0.48,TV0-0.14,TV0+0.22,16.95,17.6,"wall")
        v=TV0+0.25+i*0.88
        s.box(TX1-0.22,TX1+0.14,v,v+0.48,16.95,17.6,"wall")
        s.box(TX0-0.14,TX0+0.22,v,v+0.48,16.95,17.6,"wall")
    # Corner pinnacles with proper crosses (vertical + crossbar).
    for u,v in ((TX0+0.38,TV0+0.38),(TX1-0.38,TV0+0.38),(TX0+0.38,TV1-0.38),(TX1-0.38,TV1-0.38)):
        s.cone(u,v,0.34,16.95,20.35,mat="roof",seg=6)
        s.box(u-0.045,u+0.045,v-0.045,v+0.045,20.35,21.3,"trim")
        s.box(u-0.30,u+0.30,v-0.045,v+0.045,20.78,20.90,"trim")
    # Water tables + west gable cross finial.
    s.band(X0,X1,-3.31,9.32,0,0.5,mat="trim",off=0.07)
    s.band(-2.71,X1,Y0,-3.31,0,0.45,mat="trim",off=0.07)
    s.box(X0-0.05,X0+0.05,2.95,3.05,10.3,11.25,"trim")
    s.box(X0-0.05,X0+0.05,2.72,3.28,10.78,10.90,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions / documented features; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"HELD stage3 mean 2.5 footprintProblem one-of-several; stage5 pending-rejudge; rectory excluded by boundary; orientation provisional"}))
