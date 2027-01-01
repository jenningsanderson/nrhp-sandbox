#!/usr/bin/env python3
"""McCoy Polygonal Barn, Hepburn vicinity (86001469). Evidence: NPS nomination Text + Photos read/viewed
(cache-first, paced). Inventory: 6-sided barn, circular interior, ~30 ft diameter, shiplap walls, balloon frame, hog/sales pavilion; 6-sided monitor with 12 windows; boundary is a 50-ft circle excluding attached shed to west. Photos: white hexagonal lower storey, wide low-pitch hip roof, large windowed monitor with pyramidal cap and finial, big sliding door, small square windows, gabled shed attached west.
Match: Top candidate 34958209 score 38.5, dist 1.5 m, 272.2 m2. Rectangle cannot be the polygonal plan alone; it merges barn+shed. Modelled documented hex form east, shed plain west, anchor unverified.
footprintProblem: too-big. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '34958209-9e20-475c-9ef7-4d9d1f1b1028', 'version': 4, 'outline': [[-94.986374, 40.865267], [-94.986371, 40.865133], [-94.986154, 40.865136], [-94.986157, 40.86527], [-94.986374, 40.865267]]},
]
import math, sys
from pathlib import Path

REF = "86001469"; NAME = 'McCoy Polygonal Barn'
GERS = "34958209-9e20-475c-9ef7-4d9d1f1b1028"
ANG = 0; EAVE = 3.2; TOTAL = 7.9
WALL = [0.92, 0.9, 0.85, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.22, 0.2, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-94.98628596, 40.86521426)
WKB = "01030000000100000005000000c647d5c020bf57c01aa9520ec16e4440784e69b320bf57c09f9916abbc6e4440159568241dbf57c0a5cc17c5bc6e44402dee3f321dbf57c08b1c7d27c16e4440c647d5c020bf57c01aa9520ec16e4440"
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
    s.B.c = s.T(5.2, -1.4)
    return s

def _hex(cx,cy,r,rot=0):
    return [(cx+r*math.cos(math.radians(rot+60*i)),cy+r*math.sin(math.radians(rot+60*i))) for i in range(6)]
def _hex_roof(s,r0,h0,r1,h1):
    lo=_hex(5.2,-1.4,r0,30); hi=_hex(5.2,-1.4,r1,30) if r1 else [(5.2,-1.4)]*6
    for i in range(6):
        s.B.g.triangle("roof",P(s.T(*lo[i]),h0),P(s.T(*lo[(i+1)%6]),h0),P(s.T(*hi[(i+1)%6]),h1))
        s.B.g.triangle("roof",P(s.T(*lo[i]),h0),P(s.T(*hi[(i+1)%6]),h1),P(s.T(*hi[i]),h1))
def massing(s):
    s.prism(_hex(5.2,-1.4,4.6,30),0,EAVE,"wall")                 # 6-sided shiplap barn ~30 ft across
    _hex_roof(s,5.05,EAVE,2.25,4.65)                             # wide LOW hip, facets aligned to hex faces
    s.prism(_hex(5.2,-1.4,2.15,30),4.55,6.05,"wall")             # smaller 6-sided monitor
    _hex_roof(s,2.55,6.05,0,7.55)                                # pyramidal monitor cap
    s.cyl(5.2,-1.4,0.22,7.45,TOTAL,mat="accent",seg=8)           # cupola finial
    s.walls(-6.6,1.0,-4.2,1.4,0,2.3)                            # excluded west shed, subordinated plain
    s.roof_gable(-6.6,1.0,-4.2,1.4,2.3,3.35,axis="u",over=0.3)
def openings(s):
    low=_hex(5.2,-1.4,4.6,30); mon=_hex(5.2,-1.4,2.15,30)
    for i in range(6):
        seg=(low[i],low[(i+1)%6]); s.win(seg,0.5,0.7,1.3,2.1)      # small square windows, regular
        mseg=(mon[i],mon[(i+1)%6])
        s.win(mseg,0.30,0.48,4.85,5.8); s.win(mseg,0.70,0.48,4.85,5.8)  # monitor: 12 regular windows
    s.win((low[4],low[5]),0.5,1.8,0.1,2.7,"door")                # big sliding door, SE face
    s.win(((-6.6,-4.2),(1.0,-4.2)),0.35,1.9,0.1,2.05,"door")      # shed door south
    for u in (-5.2,-1.2): s.win(((-6.6,-4.2),(1.0,-4.2)),(u+6.6)/7.6,0.7,1.15,1.9)
def refinement(s):
    s.prism(_hex(5.2,-1.4,4.66,30),0,0.4,"trim")                  # base band
    s.prism(_hex(5.2,-1.4,2.21,30),4.5,4.72,"trim")              # monitor sill band
    s.prism(_hex(5.2,-1.4,2.21,30),5.88,6.1,"trim")              # monitor cornice
    s.band(-6.6,1.0,-4.2,1.4,2.12,2.32,mat="trim",off=0.08)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.2 m, total 7.9 m; stage-5 fix: shed subordinated, low aligned hex hip, smaller monitor with 12 regular windows; held: GERS outline is an 18.6x15.1 m rectangle (272 m2) covering the 6-sided barn plus the attached west shed excluded from the boundary; hexagonal barn modelled at documented ~30 ft diameter in the east part, shed plain, split estimated.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
