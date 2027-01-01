#!/usr/bin/env python3
"""Old Worth County Courthouse (81000276). 1880 Italianate brick courthouse (Simon Larsen), masonry load-bearing, converted school 1892, museum; front and side entrance vestibules added 1920s. Photo: 2 storeys over raised pale basement, low hip/flat roof with wide eaves, segmental-arched tall sash 4 bays on side, 3 bays front, 1-storey gabled vestibule projecting at front, two brick chimneys, stone lintel banding. No tower.
Match: Top candidate kept: 3.9 m from point, 14x15 m square block matching photo 2-storey Italianate mass; adjacent fa64c5f0 similar size rejected as farther (16.3 m) with no name/address convergence. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f79df8c0-0b4d-4335-9ffa-01c6c53aa80a', 'version': 4, 'outline': [[-93.2186171, 43.4438346], [-93.2187904, 43.4438345], [-93.2187902, 43.4436995], [-93.2186168, 43.4436996], [-93.2186171, 43.4438346]]},
]
import math, sys
from pathlib import Path
REF = "81000276"; NAME = 'Old Worth County Courthouse'
GERS = "f79df8c0-0b4d-4335-9ffa-01c6c53aa80a"
ANG = 0; EAVE = 8.8; TOTAL = 9.6
WALL = [0.48, 0.26, 0.2, 1]; ROOF = [0.28, 0.27, 0.26, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-93.21870363, 43.44376705)
WKB = "010300000001000000050000002bb693d2fd4d57c0a8ea7992cfb84540712b73a9004e57c0132ba391cfb84540dc6b9ca8004e57c033e02c25cbb84540cc9651d1fd4d57c0c89f0326cbb845402bb693d2fd4d57c0a8ea7992cfb84540"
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
    s.walls(-7.0,7.0,-7.5,7.5,0,EAVE)                       # main block exactly on outline
    s.roof_hip(-7.0,7.0,-7.5,7.5,EAVE,9.35,6.3,over=0.95)  # stage-5: LOW hip/flat + WIDE eaves (judge; was pyramid)
    s.box(-2.3,2.3,-2.5,2.5,9.4,9.62,"roof")                # near-flat roof deck, proud of low hip
    s.box(-2.5,2.5,-2.7,-2.5,9.55,9.72,"trim"); s.box(-2.5,2.5,2.5,2.7,9.55,9.72,"trim")  # deck coping strips
    s.box(-2.5,-2.3,-2.7,2.7,9.55,9.72,"trim"); s.box(2.3,2.5,-2.7,2.7,9.55,9.72,"trim")
    s.band(-7.0,7.0,-7.5,7.5,EAVE-0.42,EAVE,mat="trim",off=0.30)  # wide bracketed eave fascia
    s.walls(-9.9,-7.0,-2.6,2.6,0,3.9)                       # 1920s front (west) vestibule, enlarged/readable, missing from footprint
    s.roof_gable(-9.9,-7.0,-2.6,2.6,3.9,5.45,axis="u",over=0.3)
def openings(s):
    S=((-7.0,-7.5),(7.0,-7.5)); N=((7.0,7.5),(-7.0,7.5)); W=((-7.0,7.5),(-7.0,-7.5)); E=((7.0,-7.5),(7.0,7.5))
    for u in (-5.0,-1.7,1.7,5.0):
        t=(u+7.0)/14.0; s.win(S,t,1.15,1.5,4.1,"arch"); s.win(S,t,1.15,5.3,7.9,"arch"); s.win(S,t,0.9,0.25,1.15)
        t2=(7.0-u)/14.0; s.win(N,t2,1.15,1.5,4.1,"arch"); s.win(N,t2,1.15,5.3,7.9,"arch")
    for v in (-5.4,-1.8,1.8,5.4):  # stage-5: side elevations restored to 4 regular bays
        s.win(E,(v+7.5)/15.0,1.15,1.5,4.1,"arch"); s.win(E,(v+7.5)/15.0,1.15,5.3,7.9,"arch")
    for v in (-4.6,0,4.6):  # front (west) 3 bays; lower flanks clear of vestibule
        s.win(W,(7.5-v)/15.0,1.15,5.3,7.9,"arch")
        if v: s.win(W,(7.5-v)/15.0,1.15,1.5,4.1,"arch")
    s.win(((-9.9,2.6),(-9.9,-2.6)),0.5,1.5,0.35,3.35,"arch")  # vestibule entrance (arched, photo)
    s.win(((-9.9,-2.6),(-7.0,-2.6)),0.5,1.0,1.3,3.2,"arch"); s.win(((-7.0,2.6),(-9.9,2.6)),0.5,1.0,1.3,3.2,"arch")
    s.steps(((-9.9,2.6),(-9.9,-2.6)),0.5,w=2.4,top=0.35,n=3)
    s.win(S,0.5,1.2,0.4,3.4,"door")
def refinement(s):
    s.band(-7.0,7.0,-7.5,7.5,0,1.35,mat="trim",off=0.10)    # pale raised basement (photo)
    s.band(-7.0,7.0,-7.5,7.5,4.55,4.8,off=0.08)
    s.band(-7.0,7.0,-7.5,7.5,EAVE-0.4,EAVE,off=0.14)        # bracketed cornice band
    s.chimney(-3.9,0,8.95,10.65,w=0.9); s.chimney(3.9,0,8.95,10.65,w=0.9)  # stage-5: chimneys near ridge ends
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '1880 Italianate brick courthouse (Simon Larsen), masonry load-bearing, converted school 1892, museum; front and side entrance vestibules added 1920s. Photo: 2 storeys over raised p')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held pending re-judge"}))
