#!/usr/bin/env python3
"""Taft, Stephen Harris, House (02001601). 1864, 2.5-storey gable-front house approx 38x40 ft, north wing 22x24 ft (summer kitchen), open south front porch, cedar clapboard south facade, coursed irregular limestone other sides+wing, 9 curved-top south windows (4+4+1 under peak), 9-ft curved-top centred door, east 4+1 rectangular windows, west 1+2 plus enclosed entry, north 6, wing windows/doors, cedar shingle roof, 3 remaining brick chimneys, 3-window shed dormer west third floor. Photos confirm white gable front, porch, stone sides.
Match: Top candidate kept with flag: 9.4x12.2 m vs documented 11.6x12.2 m main block (depth exact, width ML-narrow), 20.4 m from NRHP point, south-front axis correct; north wing absent from outline so footprint too-small. Neighbouring candidates are other houses / merged L shapes not matching 38x40 + wing.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'fcbb526f-5b93-4aea-b211-9fd6b5954092', 'version': 4, 'outline': [[-94.2198823, 42.7218534], [-94.2197671, 42.7218556], [-94.2197709, 42.7219639], [-94.2198861, 42.7219617], [-94.2198823, 42.7218534]]},
]
import math, sys
from pathlib import Path
REF = "02001601"; NAME = 'Taft, Stephen Harris, House'
GERS = "fcbb526f-5b93-4aea-b211-9fd6b5954092"
ANG = 0; EAVE = 6.9; TOTAL = 10.2
WALL = [0.78, 0.72, 0.62, 1]; ROOF = [0.42, 0.34, 0.26, 1]
ACCENT = [0.2, 0.24, 0.28, 1]; TEXTURE = "stone"
ANCHOR = (-94.2198266, 42.72190865)
WKB = "0103000000010000000500000008de358d128e57c0d2c034b1655c454027cf06aa108e57c09c37a9c3655c45403307f7b9108e57c041b22550695c45401416269d128e57c0773bb13d695c454008de358d128e57c0d2c034b1655c4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    return s
def massing(s):
    s.walls(-4.7,4.7,-6.0,6.0,0,EAVE)
    s.roof_gable(-4.7,4.7,-6.0,6.0,EAVE,10.2,axis="v",over=0.4)
    s.walls(-3.35,3.35,6.0,13.3,0,4.6)               # documented north kitchen wing, outside outline
    s.roof_gable(-3.35,3.35,6.0,13.3,4.6,6.6,axis="v",over=0.3)
    s.box(-3.6,3.6,-7.6,-6.0,0,0.55,"trim")          # open front porch deck
    s.seg((4.7,-6.0),(-4.7,-6.0),0,EAVE,"trim",off=0.04)  # white cedar-clapboard south front
    s.B.g.triangle("trim",P(s.T(-4.7,-6.05),EAVE),P(s.T(4.7,-6.05),EAVE),P(s.T(0,-6.05),10.2))
    s.roof_hip(-3.8,3.8,-7.8,-5.9,3.35,4.15,inset=1.2)  # hipped porch roof (judge fix)

def openings(s):
    S=((-4.7,-6.0),(4.7,-6.0)); E=((4.7,-6.0),(4.7,6.0)); W=((-4.7,6.0),(-4.7,-6.0)); N=((4.7,6.0),(-4.7,6.0))
    for u in (-3.4,-1.7,1.7,3.4):
        tt=(u+4.7)/9.4; s.win(S,tt,0.9,4.0,6.3,"arch")   # upper 4
    for u in (-3.4,3.4): s.win(S,(u+4.7)/9.4,0.9,1.0,3.1,"arch")  # outer ground pair
    for uc in (-2.0,2.0):                            # angled bay windows flanking door
        pts=[(uc-1.05,-6.0),(uc+1.05,-6.0),(uc+0.65,-6.95),(uc-0.65,-6.95)]
        s.prism(pts,0.55,3.3,mat="trim",cap="roof")
        s.win(((uc-0.65,-6.95),(uc+0.65,-6.95)),0.5,0.95,1.0,3.0,"arch")
        s.win(((uc-1.05,-6.0),(uc-0.65,-6.95)),0.5,0.55,1.0,3.0)
        s.win(((uc+0.65,-6.95),(uc+1.05,-6.0)),0.5,0.55,1.0,3.0)
    s.win(S,0.5,1.15,0.55,3.3,"door"); s.steps(S,0.5,w=1.9,top=0.55,n=3)
    s.win(S,0.5,0.9,7.3,9.3,"arch")                  # third-floor window under peak
    for v in (-2.5,2.5):
        s.win(E,(v+6)/12.0,0.9,1.0,3.0); s.win(E,(v+6)/12.0,0.9,4.0,6.2)
    s.win(E,0.5,0.65,1.4,2.8)
    s.win(W,0.72,0.9,1.0,3.0)
    for v in (-2.5,2.5): s.win(W,(6-v)/12.0,0.9,4.0,6.2)
    for u in (-3.3,3.3): s.column(u,-7.35,0.55,3.35,r=0.11)
    s.rail(((-3.6,-7.55),(3.6,-7.55)),0.55,1.45,n=13)
    # wing openings per text
    for v in (8.0,10.0,12.0): s.win(((-3.35,13.3),(-3.35,6.0)),(13.3-v)/7.3,0.8,1.0,2.9)
    for v in (7.8,9.3,10.8,12.3): s.win(((3.35,6.0),(3.35,13.3)),(v-6)/7.3,0.8,1.0,2.9)
    s.win(((-3.35,13.3),(3.35,13.3)),0.5,1.0,0.2,2.5,"door")

def refinement(s):
    s.band(-4.7,4.7,-6.0,6.0,0,0.6,mat="accent",off=0.07)
    s.band(-4.7,4.7,-6.0,6.0,6.55,6.9,off=0.12)
    s.dormer(-2.6,0.0,"W",7.2,w=2.6,h=1.35,depth=1.5)  # 3-window shed dormer, west
    # Brick chimneys seated into roof slopes (stage-5; wing chimney was floating)
    s.chimney(-2.2,-2.0,7.8,10.6,w=0.6,mat="roof")   # main slope z~8.7 at |u|=2.2
    s.chimney(2.2,1.5,7.8,10.6,w=0.6,mat="roof")
    s.chimney(-1.5,9.5,4.9,7.4,w=0.6,mat="roof")     # wing slope z~5.7 at |u|=1.5

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Taft, Stephen Harris, House: eave 6.9 m, total 10.2 m; held pending re-judge (stage-5 fix); footprint_problem too-small.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-rejudge"}))
