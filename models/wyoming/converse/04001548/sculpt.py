#!/usr/bin/env python3
"""1917 2-storey dark-red brick L-shaped block, flat roof, SE corner Birch/Fourth; 50 ft N x 142 ft W x 123 ft S x 42 ft theater east wall; pilasters cream terra-cotta caps/granite bases N 3 segments W 11; storefronts/clerestories, recessed entrances, 1/1 upper windows, pendent brickwork, terra-cotta cornice, stepped parapet, segmental pediments N+W, theater marquee SW, plain tan E/S. Photos viewed. Two footprints main+theater.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix round (judge stage 3 HELD mean 2.7, footprintProblem
one-of-several): theater east wall trimmed to documented 123 ft south extent
(u 28.2; second footprint outline to 31.7 remains flagged oversize), plain
tan/stucco E/S walls, segmental stepped pediments with coping + letter blocks,
stepped parapet, granite pilaster bases, pendent brick panels, sills/lintels,
clerestory wood infill, recessed + canted corner entrances, formed marquee."""
FOOTPRINTS=[{'gersId': '7083c3dc-1293-49dd-a2ce-fd88c2d7de36', 'version': 2, 'outline': [[-105.8718078, 42.8613051], [-105.8719967, 42.8613047], [-105.8719953, 42.8608985], [-105.8718064, 42.8608988], [-105.8718068, 42.8610166], [-105.8718078, 42.8613051]]}, {'gersId': '7e6302f4-9a6e-4b65-bfe4-0af8a7e07065', 'version': 1, 'outline': [[-105.8714952, 42.8610171], [-105.8718068, 42.8610166], [-105.8718064, 42.8608988], [-105.8714948, 42.8608994], [-105.8714952, 42.8610171]]}]
import math, sys
from pathlib import Path
REF = '04001548'; NAME = 'Commerce Block'
GERS = '7083c3dc-1293-49dd-a2ce-fd88c2d7de36'
ANG = 0; EAVE = 8.2; TOTAL = 9.4
WALL = [0.42, 0.2, 0.16, 1]; ROOF = [0.32, 0.3, 0.29, 1]
ACCENT = [0.85, 0.8, 0.68, 1]; TEXTURE = 'brick'
ANCHOR = (-105.8718826, 42.8610847)
WKB = '010300000001000000060000007459f1b2cb775ac06330da3e3f6e4540132e3fcbce775ac00f327f3b3f6e454001f15fc5ce775ac075560bec316e4540621c12adcb775ac034958fee316e45408c9bbfaecb775ac01428bdca356e45407459f1b2cb775ac06330da3e3f6e4540'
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
    s.walls(-9.3,6.2,-20.55,24.35,0,EAVE)
    s.box(-9.3,6.2,-20.55,24.35,EAVE,EAVE+0.18,"roof")
    # theater extension trimmed to documented 123 ft south extent (37.49 m):
    # west face -9.3 to east wall 28.2; footprint outline reaches 31.7 (flagged)
    s.walls(6.2,28.2,-20.55,-7.5,0,7.0,mat="trim")  # plain tan brick/stucco
    s.box(6.2,28.2,-20.55,-7.5,7.0,7.18,"roof")
    # plain tan/stucco east + south walls of main block (Section 7)
    s.seg((6.2,24.35),(6.2,-7.5),0,EAVE,"trim",0.03)
    s.seg((-9.0,-20.55),(6.2,-20.55),0,EAVE,"trim",0.03)

def openings(s):
    north = ((-9.3, 24.35), (6.2, 24.35))
    # recessed central 2nd-storey entrance + east shop entrance; west shop
    # entrance was modified to display window with clerestory (Section 7)
    s.win(north, 0.5, 1.2, 0.15, 2.9, "door")
    s.win(north, 0.5, 1.2, 2.98, 3.45)  # transom
    s.win(north, 0.68, 1.1, 0.15, 2.9, "door")
    s.win(north, 0.20, 3.2, 0.5, 2.75)   # display, clerestory infill above
    s.win(north, 0.20, 3.2, 2.82, 3.5, mat="trim")  # vertical wood-siding infill
    s.win(north, 0.86, 2.2, 0.5, 3.3)
    for t, w in ((0.20, 1.0), (0.44, 0.95), (0.56, 0.95), (0.80, 1.0)):
        s.win(north, t, w, 4.6, 6.9)
    # 1939 recessed canted corner entrance behind NW pilaster
    cant = ((-9.3, 22.55), (-7.55, 24.35))
    s.seg(cant[0], cant[1], 0, 3.6, "wall", 0.02)
    s.win(cant, 0.5, 1.1, 0.15, 2.85, "door")
    west = ((-9.3, 24.35), (-9.3, -20.55))
    for i in range(11):
        t = (i + 0.5) / 11
        if i in (1, 5, 9):
            # second-storey entrances (northern filled with wood siding)
            if i == 1:
                s.win(west, t, 1.25, 0.15, 2.95, mat="trim")
            else:
                s.win(west, t, 1.25, 0.15, 2.95, "door")
                s.win(west, t, 1.25, 3.02, 3.5)  # transom
        elif i in (2, 8):
            # remaining recessed storefront entrances, flanking displays
            s.win(west, t, 1.2, 0.15, 2.9, "door")
            s.win(west, t, 1.2, 2.98, 3.45)
        elif i == 6:
            # modified recessed entrance, twin-leaf doors, siding infill
            s.win(west, t, 1.5, 0.15, 2.9, "door")
            s.win(west, t, 2.6, 2.98, 3.5, mat="trim")
        else:
            s.win(west, t, 2.5, 0.5, 2.75)
            s.win(west, t, 2.5, 2.82, 3.5, mat="trim")  # clerestory infill
        s.win(west, t, 1.0, 4.6, 6.9)
    # east/south/theater walls plain: no regular windows (Section 7 + photos)

def _pediment_north(s, cu):
    # segmental profile as 3 stepped tiers + white-stone coping + letter blocks
    for w, h0, h1 in ((3.4, EAVE+0.18, 8.78), (2.7, 8.78, 9.12), (1.8, 9.12, TOTAL)):
        s.box(cu-w/2, cu+w/2, 24.28, 24.66, h0, h1, "wall")
        s.box(cu-w/2-0.08, cu+w/2+0.08, 24.24, 24.7, h1-0.09, h1, "trim")
    for i in range(7):
        u = cu - 1.05 + i * 0.35
        s.box(u, u+0.2, 24.66, 24.74, 8.48, 8.7, "trim")  # name letter blocks

def _pediment_west(s, cv):
    for w, h0, h1 in ((3.4, EAVE+0.18, 8.78), (2.7, 8.78, 9.12), (1.8, 9.12, TOTAL)):
        s.box(-9.68, -9.28, cv-w/2, cv+w/2, h0, h1, "wall")
        s.box(-9.72, -9.24, cv-w/2-0.08, cv+w/2+0.08, h1-0.09, h1, "trim")
    for i in range(7):
        v = cv - 1.05 + i * 0.35
        s.box(-9.76, -9.68, v, v+0.2, 8.48, 8.7, "trim")

def _pendent(s, seg, t):
    # red/black pendent brick panel below cornice (dark roof-mat panel + drop)
    s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, 1.5,
             [(-.5, 7.58), (.5, 7.58), (0, 6.98)], "roof", 0.05)
    s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, 0.34,
             [(-.5, 7.02), (.5, 7.02), (0, 6.72)], "accent", 0.06)

def details(s):
    north_pil = (-9.1, -4.2, 1.0, 6.0)
    for u in north_pil:
        s.box(u-0.32, u+0.32, 24.35, 24.62, 0, EAVE, "wall")
        s.box(u-0.42, u+0.42, 24.35, 24.68, 7.55, 7.95, "accent")  # terra-cotta capital
        s.box(u-0.4, u+0.4, 24.35, 24.66, 0, 0.95, "roof")  # granite base
    west_pil = [24.35 - i * (44.9 / 11) for i in range(12)]
    for v in west_pil:
        s.box(-9.62, -9.3, v-0.32, v+0.32, 0, EAVE, "wall")
        s.box(-9.68, -9.3, v-0.42, v+0.42, 7.55, 7.95, "accent")
        s.box(-9.66, -9.3, v-0.4, v+0.4, 0, 0.95, "roof")
    # terra-cotta cornice + stepped parapet with white-stone coping (N+W only)
    s.box(-9.45, 6.35, 24.3, 24.68, 7.95, 8.2, "accent")
    s.box(-9.68, -9.28, -20.6, 24.5, 7.95, 8.2, "accent")
    s.box(-9.4, 6.3, 24.32, 24.6, 8.2, 8.42, "wall")
    s.box(-9.62, -9.3, -20.55, 24.42, 8.2, 8.42, "wall")
    s.box(-9.46, 6.36, 24.28, 24.66, 8.42, 8.56, "trim")
    s.box(-9.68, -9.26, -20.6, 24.48, 8.42, 8.56, "trim")
    for u in north_pil:  # parapet step accents over pilasters
        s.box(u-0.45, u+0.45, 24.3, 24.62, 8.56, 8.78, "wall")
        s.box(u-0.5, u+0.5, 24.28, 24.66, 8.78, 8.88, "trim")
    for v in west_pil:
        s.box(-9.64, -9.28, v-0.45, v+0.45, 8.56, 8.78, "wall")
        s.box(-9.68, -9.26, v-0.5, v+0.5, 8.78, 8.88, "trim")
    _pediment_north(s, -1.55)
    _pediment_west(s, 14.2)  # near north end, per west-facade photos
    # pendent brickwork + terra-cotta sills/lintels at upper windows
    north = ((-9.3, 24.35), (6.2, 24.35)); west = ((-9.3, 24.35), (-9.3, -20.55))
    for t in (0.20, 0.5, 0.80): _pendent(s, north, t)
    for i in range(11): _pendent(s, west, (i + 0.5) / 11)
    for t in (0.20, 0.44, 0.56, 0.80):
        u = -9.3 + 15.5 * t
        s.box(u-0.68, u+0.68, 24.35, 24.56, 4.42, 4.6, "accent")
        s.box(u-0.62, u+0.62, 24.35, 24.52, 6.9, 7.06, "accent")
    for i in range(11):
        v = 24.35 - 44.9 * (i + 0.5) / 11
        s.box(-9.52, -9.3, v-0.68, v+0.68, 4.42, 4.6, "accent")
        s.box(-9.48, -9.3, v-0.62, v+0.62, 6.9, 7.06, "accent")
    # recessed-entrance jambs (north centre + west storefronts)
    for u in (-2.35, -0.75):
        s.box(u-0.14, u+0.14, 24.35, 24.6, 0, 3.55, "wall")
    for i in (2, 6, 8):
        v = 24.35 - 44.9 * (i + 0.5) / 11
        for dv in (-0.85, 0.85):
            s.box(-9.58, -9.3, v+dv-0.14, v+dv+0.14, 0, 3.55, "wall")
    # theater parapet coping (plain) + marquee on west near south end
    s.band(6.2, 28.2, -20.55, -7.5, 6.82, 7.06, "trim", 0.06)
    s.box(-11.35, -9.3, -18.7, -14.5, 3.08, 3.34, "trim")   # marquee canopy
    s.box(-11.42, -11.2, -18.7, -14.5, 3.34, 4.0, "accent")  # fascia/sign band
    s.box(-11.35, -9.3, -18.78, -18.58, 3.34, 3.9, "accent")
    s.box(-11.35, -9.3, -14.62, -14.42, 3.34, 3.9, "accent")
    for i in range(6):
        v = -18.2 + i * 0.62
        s.box(-11.5, -11.42, v, v+0.36, 3.52, 3.84, "wall")  # marquee letter blocks
    for v in (-18.3, -14.9):  # support rods
        s.B.poly(s.T(-11.25, v), s.T(-9.35, v), 0.5, 1.9,
                 [(-.5, 3.95), (.5, 5.1), (.5, 5.18), (-.5, 4.03)], "roof", 0.02)
    # two small brick chimneys (historic photo; plain roof otherwise)
    s.chimney(-2.0, 16.0, 8.3, 9.5, w=0.7, mat="wall")
    s.chimney(-2.0, -12.0, 8.3, 9.5, w=0.7, mat="wall")

def build():
    s = new_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, '2-storey block, parapet eave 8.2 m, segmental pediment top 9.4 m from photos (Overture ML height 6.45 m below parapet, not used).')
EXTRAS = {"stage": 5, "status": "held-pending-rejudge", "heldReason": "HELD stage 3 mean 2.7; stage 5 fix pending re-judge; footprintProblem one-of-several; anchor unverified"}
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3, extras=EXTRAS))
