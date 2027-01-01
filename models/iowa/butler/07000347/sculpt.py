#!/usr/bin/env python3
"""Netcott--Pfeiffer House (07000347). 1894 late Victorian Italianate double house, facing north to Hwy 57, 2-storey balloon frame, hipped roof, open front (north, ornate) and rear (south, simpler) porches, ~32x36 ft, weatherboard, asphalt shingles, brick chimney, stone/brick foundation, symmetrical duplex plan, 1x8 ft east bay window, wide bracketed eaves/frieze, corner brackets, 29 windows mostly 1/1 (paired centre E/W + upper front), large front main windows flanked by slim windows with stained-glass transoms, extra-tall front door with stained glass, 2 rear doors, 2nd-floor front door to porch roof (balustrade missing). Photos PDF not digitized; text photo captions only.
Match: Top candidate kept as nearest (15.5 m, assumptive) with area 112.6 m2 matching documented 32x36 ft (107 m2), but shape/axis contradict north-facing house with N/S porches = wrong-shape. Candidates ab28ccd0 (426 m2 commercial east at intersection) and e783a519 (17.5x8.9 m strip west) rejected: size/axis worse, no name/address convergence. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '895277c5-70c9-4550-b7b2-1b81e2d7b2a9', 'version': 4, 'outline': [[-92.7912737, 42.5784951], [-92.7912767, 42.5785649], [-92.7914536, 42.5785608], [-92.7914505, 42.578491], [-92.7912737, 42.5784951]]},
]
import math, sys
from pathlib import Path
REF = "07000347"; NAME = 'Netcott--Pfeiffer House'
GERS = "895277c5-70c9-4550-b7b2-1b81e2d7b2a9"
ANG = 0; EAVE = 7.0; TOTAL = 9.8
WALL = [0.88, 0.84, 0.74, 1]; ROOF = [0.34, 0.32, 0.3, 1]
ACCENT = [0.32, 0.17, 0.13, 1]; TEXTURE = "wood"  # stage-5 brick-red accent: chimney reads brick (was dark blue-grey)
ANCHOR = (-92.79136363, 42.57852795)
WKB = "01030000000100000005000000d6eb713aa43257c0b8b29f200c4a45408e250747a43257c0880e266a0e4a45404b13002da73257c0b15fc1470e4a4540c879ff1fa73257c0e2033bfe0b4a4540d6eb713aa43257c0b8b29f200c4a4540"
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
    s.walls(-4.9,4.9,-3.4,3.4,0,EAVE)                       # main block 32 ft wide (E-W) centred on anchor; outline shape wrong, see README
    s.roof_hip(-4.9,4.9,-3.4,3.4,EAVE,TOTAL,3.2,over=0.55)  # hipped roof, wide eaves
    s.box(-4.9,4.9,3.4,5.3,0,0.75,"trim"); s.box(-4.9,4.9,3.2,5.5,3.55,3.85,"roof")   # north front porch deck+roof
    s.box(-4.9,4.9,-5.3,-3.4,0,0.75,"trim"); s.box(-4.9,4.9,-5.5,-3.2,3.55,3.85,"roof") # south rear porch
    s.walls(4.9,5.25,-1.25,1.25,0,3.4)                      # east 1x8 ft bay window projection
def openings(s):
    N=((-4.9,3.4),(4.9,3.4)); S=((4.9,-3.4),(-4.9,-3.4)); W=((-4.9,3.4),(-4.9,-3.4)); E=((4.9,-3.4),(4.9,3.4))
    s.win(N,0.5,1.25,0.75,3.6,"door")                       # extra-tall front door, stained-glass transom below
    s.box(-0.62,0.62,3.4,3.54,3.62,3.95,"accent")           # stained-glass transom over front door
    for u in (-2.9,2.9):
        s.win(N,(u+4.9)/9.8,1.5,1.05,3.3)                   # large front windows
        s.box(u-0.85,u+0.85,3.4,3.54,3.32,3.62,"accent")    # stained-glass transom band
    for u in (-4.15,4.15): s.win(N,(u+4.9)/9.8,0.5,1.05,3.3)  # slim flanking windows (text)
    for u in (-3.45,-2.35,2.35,3.45): s.win(N,(u+4.9)/9.8,0.85,4.35,6.35)  # paired upper front, regular
    s.win(N,0.5,1.1,4.1,6.3,"door")                        # 2nd-floor door to porch roof
    for v in (-2.3,-0.5,0.5,2.3):  # paired centre E/W + regular singles (29 windows in text; ~30 modelled)
        s.win(W,(3.4-v)/6.8,0.95,1.15,3.3); s.win(W,(3.4-v)/6.8,0.95,4.35,6.35)
        s.win(E,(v+3.4)/6.8,0.95,4.35,6.35)
        if abs(v)>1: s.win(E,(v+3.4)/6.8,0.95,1.15,3.3)
    s.win(E,0.5,1.7,1.15,3.3)                              # east bay / paired centre
    for u in (-2.6,2.6): s.win(S,(4.9-u)/9.8,1.15,0.75,3.1,"door")  # two rear doors
    for u in (-4.0,0,4.0): s.win(S,(4.9-u)/9.8,0.95,1.15,3.3)
    for u in (-4.0,-1.3,1.3,4.0): s.win(S,(4.9-u)/9.8,0.95,4.35,6.35)
    for u in (-4.4,-2.2,0,2.2,4.4):
        s.column(u,5.05,0.75,3.55,r=0.11); s.column(u,-5.05,0.75,3.55,r=0.10)
    s.steps(((-4.9,5.3),(4.9,5.3)),0.5,w=2.6,top=0.75,n=4)
def refinement(s):
    s.band(-4.9,4.9,-3.4,3.4,0,0.75,mat="trim",off=0.09)    # stone/brick foundation
    s.band(-4.9,4.9,-3.4,3.4,EAVE-0.55,EAVE,off=0.13)       # wide frieze/bracketed cornice
    s.rail(((-4.9,5.3),(4.9,5.3)),0.75,1.65,n=13); s.rail(((-4.9,-5.3),(4.9,-5.3)),0.75,1.65,n=13)
    s.brackets(((-4.9,5.35),(4.9,5.35)),3.55,n=11); s.brackets(((-4.9,-5.35),(4.9,-5.35)),3.55,n=11)  # porch brackets
    s.chimney(0,0.8,9.0,10.65,w=0.85,mat="accent")          # stage-5 BRICK chimney (brick-red accent, not blue-grey)
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '1894 late Victorian Italianate double house, facing north to Hwy 57, 2-storey balloon frame, hipped roof, open front (north, ornate) and rear (south, simpler) porches, ~32x36 ft, w')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held pending re-judge"}))
