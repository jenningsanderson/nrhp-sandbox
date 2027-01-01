#!/usr/bin/env python3
"""Bedford House (77000560). Hotel Garland/Bedford House: three phases 1857 (2-storey rear, stuccoed), 1877 (3-storey front on Main St), 1910 (3-storey rear); locally made brick, flat roofs, segmental-arched windows, front symmetrical 7 bays, centre door with fanlight/sidelight, five-bay wooden porch on six round columns, 2/2 windows with flat concrete hoods, pressed-tin cornice on brackets with central panel and low ornamental balustrade. Photos confirm 3-storey brick front, porch, cornice.
Match: Top candidate kept as front block: 2.0 m from NRHP point, 15.5x8.7 m matching 7-bay front; rear wings are separate/absent footprints south, hence one-of-several. Southern candidate a9f5da2f is a rear wing, not the Main-St front.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'a29f8ce7-4dbb-4337-8dd8-12241f4bae8a', 'version': 4, 'outline': [[-94.7205147, 40.6678421], [-94.720516, 40.6677648], [-94.7203337, 40.667763], [-94.7203325, 40.6678281], [-94.7203969, 40.6678287], [-94.7203967, 40.6678409], [-94.7205147, 40.6678421]]},
]
import math, sys
from pathlib import Path
REF = "77000560"; NAME = 'Bedford House'
GERS = "a29f8ce7-4dbb-4337-8dd8-12241f4bae8a"
ANG = 0; EAVE = 10.6; TOTAL = 11.3
WALL = [0.6, 0.36, 0.27, 1]; ROOF = [0.31, 0.3, 0.29, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-94.72041508, 40.66781127)
WKB = "010300000001000000070000006232b0e91cae57c02c3295d97b554440aa0f24ef1cae57c0c2b52451795544403aed84f219ae57c04b3d0b4279554440bd6f7ced19ae57c0c76c24647b554440f26899fb1aae57c044ea2c697b5544405da9c2fa1aae57c0323784cf7b5544406232b0e91cae57c02c3295d97b554440"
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
    # Stage-5: axis reversed per judge - 1877 front/porch SOUTH to Main St,
    # 1857/1910 rear wings NORTH; north-photo order kept (1857 left=east,
    # 1910 right=west when viewed from north).
    s.walls(-8.5,6.9,-5.2,3.4,0,EAVE)                # 1877 front block (footprint)
    s.box(-8.5,6.9,-5.2,3.4,EAVE-0.2,EAVE,"roof")
    s.walls(-8.1,-1.1,3.4,10.7,0,10.2)               # 1910 rear wing, 3 storeys, west
    s.box(-8.1,-1.1,3.4,10.7,10.2,10.45,"roof")
    s.walls(-1.1,6.4,3.4,10.7,0,7.0)                 # 1857 rear wing, 2 storeys, east
    s.box(-1.1,6.4,3.4,10.7,7.0,7.25,"roof")
    s.seg((-1.1,10.7),(6.4,10.7),0,7.0,"trim",off=0.04)   # 1857 stucco, north face
    s.seg((6.4,3.4),(6.4,10.7),0,7.0,"trim",off=0.04)     # 1857 stucco, east face
    s.box(-6.4,4.8,-7.4,-5.2,0,0.65,"trim")          # five-bay porch deck (south)
    s.box(-6.6,5.0,-7.8,-5.2,3.85,4.1,"roof")        # porch flat roof

def openings(s):
    S=((-8.5,-5.2),(6.9,-5.2)); W=((-8.5,3.4),(-8.5,-5.2)); E=((6.9,-5.2),(6.9,3.4))
    for i in range(7):                               # regular 7-bay south front
        u=-7.4+i*2.2; tt=(u+8.5)/15.4
        if i!=3: s.win(S,tt,1.05,1.1,3.5,"arch")
        s.win(S,tt,1.05,4.6,7.2,"arch"); s.win(S,tt,1.05,7.9,10.1,"arch")
    s.win(S,0.5,1.25,0.65,3.5,"door")                # centre door (u=-0.8)
    s.win(S,0.5,0.8,3.55,4.15,"disc")                # fanlight
    s.steps(S,0.5,w=2.2,top=0.65,n=4)
    for u in (-6.4,-4.16,-1.92,0.32,2.56,4.8): s.column(u,-7.15,0.65,3.85,r=0.14)
    for v in (-3.5,0.0):
        s.win(W,(3.4-v)/8.6,1.0,4.6,7.2,"arch"); s.win(W,(3.4-v)/8.6,1.0,7.9,10.1,"arch")
        s.win(E,(v+5.2)/8.6,1.0,4.6,7.2,"arch"); s.win(E,(v+5.2)/8.6,1.0,7.9,10.1,"arch")
    for u in (-6.3,-3.9):                           # 1910 wing north face, 3 floors
        tt=(u+8.1)/7.0
        for h0,h1 in ((1.1,3.4),(4.4,6.6),(7.6,9.8)): s.win(((-8.1,10.7),(-1.1,10.7)),tt,1.0,h0,h1,"arch")
    for u in (0.9,3.4):                             # 1857 stucco wing north face, 2 floors
        tt=(u+1.1)/7.5
        for h0,h1 in ((1.1,3.4),(4.4,6.6)): s.win(((-1.1,10.7),(6.4,10.7)),tt,1.0,h0,h1,"arch")

def refinement(s):
    for h in (4.25,7.5): s.band(-8.5,6.9,-5.2,3.4,h,h+0.28,off=0.09)
    s.band(-8.5,6.9,-5.2,3.4,10.15,10.6,off=0.18)    # pressed-tin cornice
    s.brackets(((-8.5,-5.2),(6.9,-5.2)),10.15,n=12)
    s.box(-2.2,0.6,-5.45,-5.05,10.6,11.3,"trim")     # central cornice panel (south)
    s.rail(((-8.5,-5.35),(6.9,-5.35)),10.6,11.15,n=17)  # low ornamental balustrade
    s.chimney(2.6,7.0,6.4,8.0,w=0.7,mat="wall"); s.chimney(-4.6,7.0,9.6,11.2,w=0.7,mat="wall")

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Bedford House: eave 10.6 m, total 11.3 m; held pending re-judge (stage-5 fix); footprint_problem one-of-several.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-rejudge"}))
