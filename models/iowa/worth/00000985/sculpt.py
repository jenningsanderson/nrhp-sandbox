#!/usr/bin/env python3
"""First Methodist Episcopal Church (00000985). 1899 Late Victorian/Gothic, wood frame, white horizontal drop siding, limestone foundation, asphalt roof, open eaves. Gable roof N-S, two transepts near north/back ending hip roofs, open bell tower with pyramidal hipped roof atop main gable at front (south), circular window near each gable peak, south entrance porch gabled facing 2nd St with concrete steps, east wing aux entrance + Gothic window above + 2 large Gothic east windows, west wing 2 large Gothic west + 1 north, north apse projecting with small rectangular side windows. Nave 26x40 ft, wings 11x14 / 11x18 ft, porch 5x9 ft. Photo: white church, steep gable, bell tower, Gothic side windows, south porch.
Match: Top candidate kept: 1.3 m from NRHP point, cruciform outline 17.1x16.1 m matching nave+transepts+apse, N-S gable axis, south porch to 2nd St. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '99a3bf46-94b4-4793-a373-afb2e0a3c89a', 'version': 4, 'outline': [[-93.2113779, 43.3519217], [-93.2115441, 43.3519241], [-93.2115463, 43.3518461], [-93.2115007, 43.3518455], [-93.2115025, 43.3517801], [-93.2113845, 43.3517784], [-93.2113826, 43.3518477], [-93.211337, 43.351847], [-93.2113354, 43.3519075], [-93.2113783, 43.3519081], [-93.2113779, 43.3519217]]},
]
import math, sys
from pathlib import Path
REF = "00000985"; NAME = 'First Methodist Episcopal Church'
GERS = "99a3bf46-94b4-4793-a373-afb2e0a3c89a"
ANG = 0; EAVE = 4.6; TOTAL = 11.5
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.32, 0.3, 0.28, 1]
ACCENT = [0.22, 0.3, 0.38, 1]; TEXTURE = "wood"
ANCHOR = (-93.21142893, 43.35186062)
WKB = "0103000000010000000b00000038e62b37874d57c0592030c50bad45405aca43f0894d57c04d1652d90bad4540bf057ef9894d57c0d25c024b09ad454031653b3a894d57c055dff94509ad45406c21c841894d57c01a715c2107ad45406798da52874d57c038b8191307ad4540617ce24a874d57c01f566e5809ad4540d3db9f8b864d57c00d198f5209ad45402cdfe984864d57c0cbdb114e0bad45406265d938874d57c048591a530bad454038e62b37874d57c0592030c50bad4540"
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
    s.walls(-5.8,3.8,-9.0,5.2,0,EAVE)                       # nave N-S (south front at v=-9)
    s.roof_gable(-5.8,3.8,-9.0,5.2,EAVE,8.6,axis="v",over=0.35)
    s.walls(-9.5,7.6,-1.6,5.2,0,4.3)                        # transept wings near north
    s.roof_hip(-9.5,7.6,-1.6,5.2,4.3,6.8,3.4,over=0.3)
    s.walls(-3.6,1.6,5.2,7.0,0,3.6)                         # north apse
    s.roof_hip(-3.6,1.6,5.2,7.0,3.6,4.8,1.2,over=0.2)
    s.walls(-3.4,1.4,-10.6,-9.0,0,3.2)                      # south entrance porch (5x9 ft, partly beyond outline)
    s.roof_gable(-3.4,1.4,-10.6,-9.0,3.2,4.6,axis="v",over=0.2)
    s.box(-2.1,0.1,-8.6,-6.4,7.6,9.2,"wall")                # bell tower base on front gable
    s.cone(-1.0,-7.5,1.75,9.2,TOTAL,mat="roof",seg=4)       # pyramidal hipped bell-tower roof (not a spire/statue)
def openings(s):
    S=((-5.8,-9.0),(3.8,-9.0)); W=((-9.5,5.2),(-9.5,-1.6)); E=((7.6,-1.6),(7.6,5.2))
    s.win(S,0.5,1.3,0.5,3.0,"door"); s.steps(((-3.4,-10.6),(1.4,-10.6)),0.5,w=2.4,top=0.5,n=4)
    s.win(S,0.5,0.85,5.6,6.9,"disc")                        # circular gable window, south
    s.win(((3.8,5.2),(-5.8,5.2)),0.5,0.85,5.6,6.9,"disc")   # circular window, north peak
    for v in (0.2,3.4):
        s.win(W,(5.2-v)/6.8,1.15,1.1,3.7,"gothic"); s.win(E,(v+1.6)/6.8,1.15,1.1,3.7,"gothic")
    s.win(((-9.5,5.2),(7.6,5.2)),0.12,1.1,1.1,3.7,"gothic") # west wing north Gothic
    for v in (-6.5,-4.0):  # nave side Gothic windows (photo west)
        s.win(((-5.8,-1.6),(-5.8,-9.0)),(v+9.0)/7.4,1.05,1.1,3.7,"gothic")
        s.win(((3.8,-9.0),(3.8,-1.6)),(v+9.0)/7.4,1.05,1.1,3.7,"gothic")
    s.win(((3.8,-1.6),(7.6,-1.6)),0.5,1.1,0.4,2.6,"door")   # east wing aux entrance, south
    s.win(((3.8,-1.6),(7.6,-1.6)),0.5,0.95,2.8,4.1,"gothic")
    for u in (-2.1,0.1): s.win(((u,-8.6),(u,-6.4)),0.5,0.8,7.9,9.0,"arch")  # open bell openings approx
    s.win(((-2.1,-8.6),(0.1,-8.6)),0.5,0.9,7.9,9.0,"arch")
def refinement(s):
    s.band(-5.8,3.8,-9.0,5.2,0,0.75,mat="trim",off=0.09)    # limestone foundation
    s.band(-9.5,7.6,-1.6,5.2,0,0.75,mat="trim",off=0.09)
    s.box(-2.35,0.35,-8.85,-6.15,9.05,9.35,"trim")          # bell tower eave
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '1899 Late Victorian/Gothic, wood frame, white horizontal drop siding, limestone foundation, asphalt roof, open eaves. Gable roof N-S, two transepts near north/back ending hip roofs')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 3, "status": "held pending-judge"}))
