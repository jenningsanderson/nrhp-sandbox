#!/usr/bin/env python3
"""Columbus Junction School 1882-1920, 122 E. Maple St., Columbus Junction (73000735).
1882 school (to 1919/20), two-storey brick, one large block with one wing on the south side, broad cornice below hip roof on diagonal brackets, star clamps/tie rods, original sash glass, brick-and-limestone window-arch voussoirs, prominent belfry (non-extant in 1973 nomination; reconstructed since, per secondary summary). Photo 1 (1972, from south and a little west, Maple St foreground): bracketed eaves, tall arched sash in regular bays, projecting south entrance wing, chimney. Match: REASSIGNED: index top candidate 2e8fa944 (33.4 m2, 7.3x6.5 m, score 27.8, 12.2 m) rejected - far too small for a two-storey school/community building. 9056178e-d617-4ef7-828b-f3865fe72fd2 (291 m2, 18.2x20.3 m, Overture height 8.26 m, ~38 m SE of NRHP point, south side to Maple St) fits large-block-plus-south-wing form: main block with SE south projection in outline. Coordinator must update index GERS 2e8fa9
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9056178e-d617-4ef7-828b-f3865fe72fd2', 'version': 4, 'outline': [[-91.3602766, 41.2764465], [-91.360341, 41.2764452], [-91.3603371, 41.2763384], [-91.3602192, 41.2763408], [-91.3602177, 41.2762997], [-91.3601239, 41.2763016], [-91.3601304, 41.2764829], [-91.3602779, 41.2764799], [-91.3602766, 41.2764465]]},
]
import math, sys
from pathlib import Path
REF="73000735"; NAME="Columbus Junction School 1882-1920"; GERS="9056178e-d617-4ef7-828b-f3865fe72fd2"
ANG=0; EAVE=8.3; TOTAL=15.4
WALL=[0.6, 0.36, 0.26, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-91.36024449,41.27639794)
WKB="01030000000100000009000000e7a095c50ed756c0fd4b529962a344401c9ab2d30fd756c06e916a8e62a34440450257c30fd756c08250830e5fa344400bd9d4d40dd756c07646a5225fa344402f3c8ace0dd756c083b2dfc95da3444083401d450cd756c08eeacfd95da34440e89260600cd756c09db3aaca63a344402e7e09cb0ed756c02c4080b163a34440e7a095c50ed756c0fd4b529962a34440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-8.1,9.5,-6.6,9.4,0,EAVE)                       # large main block
    s.roof_hip(-8.1,9.5,-6.6,9.4,EAVE,10.4,7.0,over=0.55)  # stage5: flattened main hip
    s.walls(2.1,10.1,-10.9,-6.3,0,6.4)                      # stage5: south wing lowered to photo proportion
    s.box(1.9,10.3,-11.1,-6.1,6.4,6.68,"roof")              # stage5: flat cap (not own hip)
    s.walls(0.7,4.9,-2.7,1.5,8.6,13.0)                      # stage5: legible reconstructed belfry, raised clear of ridge
    s.pyramid(2.8,-0.6,2.35,2.35,13.0,TOTAL)
    s.chimney(-4.5,4.5,10.2,12.2,w=0.9)
    s.box(4.2,8.0,-12.0,-10.9,0,0.7,"trim")
def openings(s):
    S=((-8.1,-6.6),(2.1,-6.6)); WS=((2.1,-10.9),(10.1,-10.9))
    s.win(WS,0.5,1.8,0.7,3.5,"door"); s.steps(((8.0,-12.0),(4.2,-12.0)),0.5,w=3.4,top=0.7,n=4)
    for u in (-6.2,-3.2,-0.2):                              # stage5: regular rectangular sash (segmental-arch trim in photo), 2 floors
        t=(u+8.1)/10.2; s.win(S,t,1.35,1.3,3.9); s.win(S,t,1.35,4.9,7.5)
    for u in (3.6,8.6):
        t=(u-2.1)/8.0; s.win(WS,t,1.3,1.3,3.7); s.win(WS,t,1.3,4.45,6.0)
    for v in (-3.5,0.5,4.5):                                # west + east elevations
        s.win(((-8.1,5.4),(-8.1,-6.6)),(5.4-v)/12.0,1.35,1.3,3.9)
        s.win(((-8.1,5.4),(-8.1,-6.6)),(5.4-v)/12.0,1.35,4.9,7.5)
        s.win(((9.5,-6.6),(9.5,9.4)),(v+6.6)/16.0,1.35,1.3,3.9)
        s.win(((9.5,-6.6),(9.5,9.4)),(v+6.6)/16.0,1.35,4.9,7.5)
    for u in (-5.0,-1.0,3.0,7.0):                           # north regular
        t=(9.5-u)/17.6; s.win(((9.5,9.4),(-8.1,9.4)),t,1.35,1.3,3.9); s.win(((9.5,9.4),(-8.1,9.4)),t,1.35,4.9,7.5)
    for seg in (((0.7,1.5),(4.9,1.5)),((4.9,-2.7),(4.9,1.5)),((0.7,1.5),(0.7,-2.7)),((4.9,-2.7),(0.7,-2.7))):
        s.win(seg,0.5,1.6,11.3,12.8,"arch")                  # stage5: belfry arches, all faces
def refinement(s):
    s.band(-8.1,9.5,-6.6,9.4,7.75,8.3,mat="trim",off=0.16)  # broad cornice
    s.band(2.1,10.1,-10.9,-6.3,5.95,6.4,mat="trim",off=0.15)  # stage5: wing bracketed cornice
    s.band(0.7,4.9,-2.7,1.5,12.8,13.05,mat="trim",off=0.16)   # belfry cornice
    s.brackets(((-8.1,-6.75),(2.1,-6.75)),7.75,n=9)         # diagonal-bracket row (south)
    s.brackets(((2.1,-11.05),(10.1,-11.05)),5.95,n=7)
    s.band(-8.1,9.5,-6.6,9.4,0,0.8,mat="trim",off=0.09)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Red brick, limestone arch trim, dark hip roof. Eave 8.3 m (Overture height 8.26 m), ridge 10.4 m, south wing 6.4 m flat-capped, belfry cap 15.4 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"Stage-5 fix: south wing lowered/flat-capped with bracketed cornice, legible raised belfry, flattened hip, regular rectangular sash. Still held: reassigned GERS 9056178e needs coordinator index update, anchor unverified; pending independent re-judge.","footprintProblem":"none"}))
