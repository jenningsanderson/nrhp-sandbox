#!/usr/bin/env python3
"""McClung, J. J., House (90001856). 1908-09, 2.5-storey Colonial/Classical Revival, narrow clapboard on raised stone foundation, medium-pitch gable roof, full-height entry porch with paired fluted Corinthian columns, plain entablature and triangular pediment, second-storey porch, Palladian windows in gable ends, lunette in porch pediment, scalloped eave brackets. Photos: white clapboard, south front, central pedimented portico, flanking dormers, tall 1/1 sash.
Match: Top candidate kept: 0.6 m from NRHP point, 180 m2, outline = main block plus south central porch projection; size/axis/address (Main/Vine corner) converge.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f9618986-e977-4203-b280-5a5a629f99ed', 'version': 5, 'outline': [[-93.6102118, 40.8273546], [-93.6103786, 40.8273541], [-93.610378, 40.8272455], [-93.6103419, 40.8272456], [-93.6103418, 40.8272254], [-93.6102684, 40.8272256], [-93.6102686, 40.8272518], [-93.6102113, 40.827252], [-93.6102118, 40.8273546]]},
]
import math, sys
from pathlib import Path
REF = "90001856"; NAME = 'McClung, J. J., House'
GERS = "f9618986-e977-4203-b280-5a5a629f99ed"
ANG = 0; EAVE = 7.4; TOTAL = 10.6
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.32, 0.3, 0.3, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-93.61030005, 40.82726933)
WKB = "010300000001000000090000008828cbb50d6757c0fb986ac1e6694440694b6771106757c013db38bde6694440aa0ce36e106757c0af21382ee369444039f878d70f6757c044e10e2fe36944406f980dd70f6757c0d4b59b85e269444010f230a30e6757c0fd344987e2694440a5b107a40e6757c050471163e36944409449b2b30d6757c07ac6be64e36944408828cbb50d6757c0fb986ac1e6694440"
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
    s.walls(-6.6,7.45,-2.6,9.4,0,EAVE)
    s.roof_gable(-6.6,7.45,-2.6,9.4,EAVE,10.4,axis="u",over=0.45)
    s.box(-3.5,2.65,-4.9,-2.6,0,0.7,"trim")          # porch podium in outline notch
    s.box(-3.7,2.85,-5.05,-2.5,7.0,7.55,"trim")      # portico entablature
    # Wide flat true-triangle pediment facing south (stage-5, replaces pyramid)
    s.B.g.triangle("trim",P(s.T(-3.9,-5.05),7.55),P(s.T(3.05,-5.05),7.55),P(s.T(-0.42,-5.05),8.75))
    s.B.roof_quad("roof",(s.T(-3.9,-5.05),7.55),(s.T(-3.9,-2.5),7.55),(s.T(-0.42,-2.5),8.75),(s.T(-0.42,-5.05),8.75))
    s.B.roof_quad("roof",(s.T(3.05,-2.5),7.55),(s.T(3.05,-5.05),7.55),(s.T(-0.42,-5.05),8.75),(s.T(-0.42,-2.5),8.75))
    s.box(-3.5,2.65,-4.9,-2.6,3.55,3.8,"trim")       # second-storey porch deck

def openings(s):
    S=((-6.6,-2.6),(7.45,-2.6)); N=((7.45,9.4),(-6.6,9.4)); W=((-6.6,9.4),(-6.6,-2.6)); E=((7.45,-2.6),(7.45,9.4))
    for u in (-5.0,4.16):                            # 3-bay front: one tall sash each side
        tt=(u+6.6)/14.05; s.win(S,tt,1.05,1.1,3.3); s.win(S,tt,1.05,4.3,6.6)
    s.win(S,0.44,1.25,0.7,3.2,"door"); s.steps(S,0.44,w=2.2,top=0.7,n=4)
    s.win(S,(-0.42+6.6)/14.05,1.1,4.2,6.7,"door")    # centre upper porch door
    s.win(((-3.7,-5.05),(2.85,-5.05)),0.5,0.85,7.65,8.35,"disc")  # lunette
    for v in (0.5,3.5,6.5):
        s.win(W,(9.4-v)/12.0,0.95,1.1,3.3); s.win(W,(9.4-v)/12.0,0.95,4.3,6.6)
        s.win(E,(v+2.6)/12.0,0.95,1.1,3.3); s.win(E,(v+2.6)/12.0,0.95,4.3,6.6)
    # Palladian windows in gable ends (regular rectangles, centre taller)
    for seg in (W,E):
        s.win(seg,0.5,0.8,7.7,9.5); s.win(seg,0.42,0.55,7.7,8.9); s.win(seg,0.58,0.55,7.7,8.9)
    for u in (-3.2,3.2,6.0):
        t=(7.45-u)/14.05; s.win(N,t,0.95,1.1,3.3); s.win(N,t,0.95,4.3,6.6)
    for u in (-2.9,-2.25,1.35,2.0): s.column(u,-4.55,0.7,7.0,r=0.17)  # paired Corinthian columns
    s.rail(((-3.5,-4.85),(2.65,-4.85)),3.8,4.7,n=11)

def refinement(s):
    s.band(-6.6,7.45,-2.6,9.4,0,0.75,mat="accent",off=0.08)  # stone foundation
    s.band(-6.6,7.45,-2.6,9.4,7.05,7.4,off=0.14)
    s.brackets(((-6.6,-2.6),(7.45,-2.6)),7.05,n=14)
    for uc in (-4.7,3.86):                           # enlarged pedimented dormers
        s.dormer(uc,-1.2,"S",7.6,w=1.7,h=1.6,depth=1.8)
        s.B.g.triangle("trim",P(s.T(uc-0.95,-1.3),9.2),P(s.T(uc+0.95,-1.3),9.2),P(s.T(uc,-1.3),10.05))
    s.chimney(-4.5,3.4,9.2,11.0,w=0.75,mat="accent"); s.chimney(5.5,3.4,9.2,11.0,w=0.75,mat="accent")

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'McClung, J. J., House: eave 7.4 m, total 10.6 m; held pending re-judge (stage-5 fix); footprint_problem none.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-rejudge"}))
