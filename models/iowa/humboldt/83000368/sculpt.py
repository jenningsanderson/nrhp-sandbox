#!/usr/bin/env python3
"""Humboldt Free Public Library (83000368). 1908-09 Carnegie library, Hallett & Rawson, parapetted block with distyle portico fronting projecting central pavilion, rock-faced stone walls, Tuscan portico, Type III plan; inventory photo: raised basement + one tall storey, flat parapet with raised centre, paired tall windows flanking portico, aluminium replacement sash/door. Original size 60 ft 4 in x 34 ft; north entrance/extension added 1992.
Match: REASSIGNED in nearby extract: index top 3e93d4e6 (420 m2, 24x23 m) is a merged block west of 6th St and does not match 18.4x10.4 m original; chosen f024bcfd (OSM+ML) at 30 6th St N locality, 16.5x19.1 m = original plus 1992 north extension, hence too-big. Name/address/size converge; NRHP point displaced ~270 m west.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f024bcfd-80bd-408c-a4ee-8ee6fa8cb635', 'version': 2, 'outline': [[-94.2166225, 42.7218502], [-94.2164215, 42.7218536], [-94.2164268, 42.7220231], [-94.2166278, 42.7220197], [-94.2166225, 42.7218502]]},
]
import math, sys
from pathlib import Path
REF = "83000368"; NAME = 'Humboldt Free Public Library'
GERS = "f024bcfd-80bd-408c-a4ee-8ee6fa8cb635"
ANG = 0; EAVE = 6.4; TOTAL = 7.0
WALL = [0.72, 0.66, 0.56, 1]; ROOF = [0.34, 0.33, 0.32, 1]
ACCENT = [0.17, 0.21, 0.25, 1]; TEXTURE = "stone"
ANCHOR = (-94.21652465, 42.72193665)
WKB = "01030000000100000005000000fa449e24dd8d57c037ce5c96655c4540ae2990d9d98d57c0fc3fe2b2655c454096fecaefd98d57c070bac0406b5c4540e219d93add8d57c0ab483b246b5c4540fa449e24dd8d57c037ce5c96655c4540"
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
    # Stage-5: front EAST (judge axis fix). Original Carnegie block: documented
    # 10.4 m depth west from east face, front length along v; 1992 lower
    # extension wraps west + north within the too-big footprint.
    s.walls(-2.2,8.2,-9.4,4.6,0,EAVE)               # original 1909 block, east front
    s.box(-2.2,8.2,-9.4,4.6,EAVE-0.2,EAVE,"roof")
    s.walls(-8.2,-2.2,-9.4,9.4,0,4.9)               # 1992 extension, west strip
    s.box(-8.2,-2.2,-9.4,9.4,4.7,4.9,"roof")
    s.walls(-2.2,8.2,4.6,9.4,0,4.9)                 # 1992 extension, north strip
    s.box(-2.2,8.2,4.6,9.4,4.7,4.9,"roof")
    s.walls(8.2,9.8,-5.0,0.2,0,5.9)                 # projecting central pavilion (east)
    s.box(8.2,10.05,-5.3,0.5,5.9,6.35,"trim")        # portico entablature
    # Triangular pediment facing east over the distyle portico
    s.B.g.triangle("trim",P(s.T(10.05,-5.3),6.35),P(s.T(10.05,0.5),6.35),P(s.T(10.05,-2.4),7.35))
    s.B.roof_quad("roof",(s.T(10.05,-5.3),6.35),(s.T(8.2,-5.3),6.35),(s.T(8.2,-2.4),7.35),(s.T(10.05,-2.4),7.35))
    s.B.roof_quad("roof",(s.T(8.2,0.5),6.35),(s.T(10.05,0.5),6.35),(s.T(10.05,-2.4),7.35),(s.T(8.2,-2.4),7.35))

def openings(s):
    E=((8.2,-9.4),(8.2,4.6))                        # east front, v south->north
    for v in (-8.55,-7.25,-5.95,1.15,2.45,3.75):   # 3+3 tall windows flanking pavilion
        tt=(v+9.4)/14.0; s.win(E,tt,1.05,2.2,5.4); s.win(E,tt,0.95,0.6,1.7)
    s.win(((9.8,-5.0),(9.8,0.2)),0.5,1.5,1.0,4.2,"door")
    s.steps(((9.8,-5.0),(9.8,0.2)),0.5,w=2.6,top=1.0,n=5)
    for v in (-3.95,-0.85): s.column(9.55,v,1.0,5.9,r=0.24)  # distyle Tuscan portico
    for u in (0.0,4.5):                             # south side, regular
        s.win(((-2.2,-9.4),(8.2,-9.4)),(u+2.2)/10.4,1.1,2.2,5.4)
    for v in (-6.0,0.0,6.0):                        # west extension face
        s.win(((-8.2,9.4),(-8.2,-9.4)),(9.4-v)/18.8,1.2,1.2,3.9)
    for u in (-5.0,1.0,6.0):                        # north extension face
        s.win(((-8.2,9.4),(8.2,9.4)),(u+8.2)/16.4,1.2,1.2,3.9)
    s.win(((-8.2,9.4),(8.2,9.4)),0.72,1.4,0.3,2.9,"door")  # 1992 north entrance
    for v in (6.2,8.2):                             # extension east face (north strip)
        s.win(((8.2,4.6),(8.2,9.4)),(v-4.6)/4.8,1.2,1.2,3.9)

def refinement(s):
    s.band(-2.2,8.2,-9.4,4.6,0,1.9,mat="trim",off=0.09)       # rusticated basement
    s.band(-2.2,8.2,-9.4,4.6,5.95,6.4,off=0.14)
    s.band(-2.2,8.2,-9.4,4.6,EAVE,7.0,mat="wall",off=0.1)     # parapet
    s.box(7.6,8.45,-4.6,-0.2,EAVE,7.35,"wall")                # raised centre parapet (east)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Humboldt Free Public Library: eave 6.4 m, total 7.0 m; held pending re-judge (stage-5 fix); footprint_problem too-big.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-rejudge"}))
