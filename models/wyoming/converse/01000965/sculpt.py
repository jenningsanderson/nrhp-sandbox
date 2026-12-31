#!/usr/bin/env python3
"""1943 POW camp Officer's Club, 37x132 ft 1-storey wood-frame, stucco over asbestos shingles, asphalt gable roof ridge N-S, enclosed west porch, tall brick chimney NE roof, north kitchen door, south exit shed hood+steps, single/paired 6/6 windows, porch window banks. Photos viewed. REASSIGNED to named footprint: 40 m length = 132 ft, west porch projection matches.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix round (judge stage 3 HELD mean 2.9, footprintProblem too-big):
main block narrowed to documented 37 ft (11.28 m: u -1.9..9.38, west wall on
footprint north-segment line, east inset for eave/digitisation); porch then
projects 3.45 m west within the 15.2 m footprint total, which remains flagged
too-big/reassigned. Porch banks mostly stuccoed over, paired 6/6 windows,
louvered gable vents + IOOF sign blocks, concrete base, brackets removed."""
FOOTPRINTS=[{'gersId': '2af8f854-e227-4f19-9e5d-8bb6cb634ca2', 'version': 2, 'outline': [[-105.4059502, 42.758932], [-105.4060913, 42.7589314], [-105.4060905, 42.7588333], [-105.4061332, 42.7588331], [-105.4061318, 42.7586618], [-105.4060993, 42.7586619], [-105.4060986, 42.7585709], [-105.4059473, 42.7585716], [-105.4059502, 42.758932]]}]
import math, sys
from pathlib import Path
REF = '01000965'; NAME = "Officer's Club, Douglas Prisoner of War"
GERS = '2af8f854-e227-4f19-9e5d-8bb6cb634ca2'
ANG = 0; EAVE = 3.4; TOTAL = 5.6
WALL = [0.8, 0.77, 0.7, 1]; ROOF = [0.42, 0.38, 0.34, 1]
ACCENT = [0.45, 0.25, 0.2, 1]; TEXTURE = 'stucco'
ANCHOR = (-105.4060678, 42.7587495)
WKB = '0103000000010000000900000080338c16fb595ac0a6f10baf246145402b2c5d66fd595ac0297403aa24614540d82d0263fd595ac0d14e17732161454078f41a16fe595ac0a7cf69712161454066b73b10fe595ac0bcdc71d41b6145406c1beb87fd595ac0519c48d51b614540e47cfb84fd595ac04199ebd9186145409159620afb595ac053d6cadf1861454080338c16fb595ac0a6f10baf24614540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def new_sculptor():
    return UVSculptor(PTS, T, _th, gable_panel_step=2.4)
def massing(s):
    # main block = documented 37 ft wide; length 39.85 m ~ 132 ft (40.23 m)
    s.walls(-1.9,9.38,-19.7,20.15,0,EAVE)
    s.roof_gable(-1.9,9.38,-19.7,20.15,EAVE,TOTAL,axis="v",over=0.35)
    s.walls(-5.35,-1.9,-9.7,9.25,0,3.0)  # enclosed west porch projection
    s.roof_shed_u(-5.35,-1.9,-9.7,9.25,2.85,3.35,over=0.2)

def _pair(s, seg, t, dt=0.012):
    # paired 6/6 sash: two narrow regular lights
    s.win(seg, t-dt, 0.78, 1.05, 2.65); s.win(seg, t+dt, 0.78, 1.05, 2.65)

def openings(s):
    south = ((9.38, -19.7), (-1.9, -19.7))
    s.win(south, 0.5, 1.15, 0.3, 2.55, "door")
    s.win(south, 0.18, 1.0, 1.1, 2.6); s.win(south, 0.82, 1.0, 1.1, 2.6)
    s.steps(south, 0.5, w=2.4, top=0.55, n=4)
    north = ((-1.9, 20.15), (9.38, 20.15))
    s.win(north, 0.72, 1.05, 0.3, 2.5, "door")
    s.win(north, 0.2, 1.0, 1.1, 2.6); s.win(north, 0.45, 1.0, 1.1, 2.6)
    east = ((9.38, 20.15), (9.38, -19.7))
    for t in (0.10, 0.26, 0.42, 0.58, 0.74, 0.90): _pair(s, east, t)
    west = ((-1.9, -19.7), (-1.9, 20.15))
    for t in (0.06, 0.16): _pair(s, west, t)
    for t in (0.86, 0.95): s.win(west, t, 1.0, 1.05, 2.65)
    # porch window banks: most stuccoed over (wall-filled outlines, Section 7);
    # two open lights retained on the west bank, one on the north end
    porch_w = ((-5.35, 9.25), (-5.35, -9.7))
    for t in (0.12, 0.30, 0.48, 0.66, 0.84):
        s.win(porch_w, t, 1.5, 1.0, 2.5, mat="wall")
    s.win(porch_w, 0.39, 0.8, 1.15, 2.35); s.win(porch_w, 0.75, 0.8, 1.15, 2.35)
    s.win(((-5.35, -9.7), (-1.9, -9.7)), 0.5, 1.4, 1.0, 2.5, mat="wall")
    s.win(((-1.9, 9.25), (-5.35, 9.25)), 0.5, 1.4, 1.0, 2.5)

def _vent(s, v_face, sgn):
    # louvered gable vent (not a window) centred on ridge u=3.74
    s.box(3.28, 4.20, min(v_face, v_face+0.1*sgn), max(v_face, v_face+0.1*sgn),
          3.95, 4.95, "trim")
    for i in range(4):
        h = 4.08 + i * 0.22
        s.box(3.36, 4.12, min(v_face, v_face+0.16*sgn), max(v_face, v_face+0.16*sgn),
              h, h+0.09, "accent")

def details(s):
    s.chimney(8.0, 16.8, 4.2, 10.4, w=0.95, mat="accent")  # tall brick, far NE roof
    s.box(7.42, 8.58, 16.22, 17.38, 9.95, 10.18, "accent")  # corbel cap course
    s.box(1.9, 5.6, -20.2, -19.65, 2.62, 2.82, "roof")  # south exit shed hood
    for u in (2.2, 5.3):
        s.box(u, u+0.14, -20.12, -19.68, 2.05, 2.62, "trim")  # hood brackets (photo)
    _vent(s, -19.7, -1); _vent(s, 20.15, 1)
    # IOOF sign board under south vent: board + four letter blocks (silhouette)
    s.box(2.85, 4.63, -19.82, -19.7, 3.38, 3.82, "trim")
    for i, w in enumerate((0.12, 0.3, 0.3, 0.26)):
        u = 3.02 + i * 0.42
        s.box(u, u+w, -19.88, -19.8, 3.46, 3.74, "accent")
    # concrete pad/footers base (pale trim), not red-brown
    s.band(-1.9, 9.38, -19.7, 20.15, 0, 0.45, "trim", 0.06)
    s.band(-5.35, -1.9, -9.7, 9.25, 0, 0.45, "trim", 0.06)
    # ridge cap; no eave brackets (unevidenced, removed stage 5)
    s.box(3.6, 3.88, -20.05, 20.5, TOTAL-0.04, TOTAL+0.1, "roof")

def build():
    s = new_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, '1-storey club, eave 3.4 m, gable ridge 5.6 m from photos (Overture ML height 3.34 m approx eave).')
EXTRAS = {"stage": 5, "status": "held-pending-rejudge", "heldReason": "HELD stage 3 mean 2.9; stage 5 fix pending re-judge; footprintProblem too-big, reassigned; anchor unverified"}
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3, extras=EXTRAS))
