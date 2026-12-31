#!/usr/bin/env python3
"""Sacred Heart Church (89001875). Evidence: 1914 Late Gothic Revival, two-story concrete block mimicking rusticated stone, cruciform plan, outset rectangular bell tower at right front junction of nave and transept with spire, Latin cross and flying buttresses from spire to tower corners, large Gothic-arched stained-glass windows with tracery in transept gable ends and front gable, octagonal apse with five Gothic-arched stained-glass windows, raised concrete foundation, composition-shingle gable roof, louvered vents under eave, outset flat-roofed entry porch with three Gothic arches front and one each side and Gothic-arched parapet, mock buttresses at corners, tower lancet windows and louvered ventilators. Photos viewed: front looking S, rear looking N with hall, interior, rectory.
Match: REASSIGNED - NRHP point falls in Punahou School campus 210 m north (top candidates Mamiya/Pauahi/Montague Halls, all rejected as named school buildings); this Overture footprint is named 'Sacred Heart Church' (religious, OSM), cruciform with apse, at 1701 Wilder Ave coordinates. Complex: Bachelot Hall (1923, west footprint) and rectory (1927) not modelled.
Local frame u at 56 deg along nave (front NE at +u, apse SW). Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "89001875"; NAME = "Sacred Heart Church"
GERS = "fffdb1d8-0675-45c7-8476-a1029003da23"
FOOTPRINTS=[
 {'gersId': 'fffdb1d8-0675-45c7-8476-a1029003da23', 'version': 2, 'outline': [[-157.8308915, 21.3016733], [-157.8309811, 21.3017309], [-157.8309975, 21.3017088], [-157.8310296, 21.3017295], [-157.8310525, 21.3016985], [-157.8310383, 21.3016894], [-157.8310977, 21.301609], [-157.8310801, 21.3015977], [-157.8311195, 21.3015445], [-157.8311, 21.301532], [-157.8311072, 21.3015223], [-157.8311045, 21.3015001], [-157.8310836, 21.3014855], [-157.8310589, 21.3014868], [-157.8310488, 21.3015017], [-157.8310265, 21.3014874], [-157.830989, 21.301538], [-157.8309714, 21.3015266], [-157.8309112, 21.3016079], [-157.8309307, 21.3016204], [-157.8308915, 21.3016733]]},
]
ANG = 56; EAVE = 9.0; TOTAL = 24.0
WALL = [0.31, 0.27, 0.24, 1]  # dark rusticated concrete block (Photos 1-2)
ROOF = [0.3, 0.28, 0.27, 1]
ACCENT = [0.55, 0.62, 0.7, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.83103097999998, 21.301589515)
WKB = "01030000000100000015000000c860c5a996ba63c08f931d763a4d35400303ad6597ba63c051b17b3c3e4d3540d9b1118897ba63c058eab4c93c4d3540414063cb97ba63c00abdfe243e4d35404a9869fb97ba63c094c0e61c3c4d35402607a2dd97ba63c0c48c3a843b4d3540fc28345a98ba63c0e42d573f364d3540683b4b3598ba63c07f0cc281354d35402cf2eb8798ba63c0e6c93505324d354094f6065f98ba63c08eb27e33314d35400b6f206e98ba63c0c383c190304d3540dfe1766898ba63c0a03d4d1c2f4d3540be47a23c98ba63c0dcb75a272e4d35409791d50898ba63c0fa2c2a3d2e4d3540292ca7f397ba63c03b3025372f4d354080f3e2c497ba63c0f4273b472e4d3540be4a3e7697ba63c052802898314d35402a5d555197ba63c0c3dfe5d8304d35402abc15d396ba63c01ab7e22c364d3540c2b7fafb96ba63c073ce99fe364d3540c860c5a996ba63c08f931d763a4d3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def massing(s):
    # Raised foundation plinth under the whole cruciform.
    s.box(-12.4, 14.4, -8.7, 8.7, 0, 0.8, "roof")  # raised concrete foundation
    # Nave along u, front gable at u=14; transept crossing near front.
    s.walls(-9, 14, -4.5, 4.5, 0.8, EAVE)
    s.roof_gable(-9, 14, -4.5, 4.5, EAVE, 13.2, axis="u", over=0.45)
    s.walls(4, 11, -8.5, 8.5, 0.8, EAVE)
    s.roof_gable(4, 11, -8.5, 8.5, EAVE, 13.2, axis="v", over=0.45)
    # Octagonal apse at the chancel (SW, -u) end.
    apse = [(-9, -3.4), (-11.2, -2.6), (-12.4, -0.9), (-12.4, 0.9),
            (-11.2, 2.6), (-9, 3.4)]
    s.prism(apse, 0.8, 7.6, mat="wall", cap="roof")
    s.cone(-10.6, 0, 2.6, 7.6, 10.4, mat="roof", seg=8)
    # Outset flat-roofed entry porch on the front gable.
    s.walls(14, 16, -3, 3, 0.8, 4.6)
    s.box(13.8, 16.3, -3.3, 3.3, 4.6, 4.95, "roof")
    # Gothic-arched porch parapet across the front (Section 7).
    s.seg((16.05, -3.1), (16.05, 3.1), 4.95, 5.75)
    for t in (0.2, 0.5, 0.8):
        s.win(((16.05, -3.1), (16.05, 3.1)), t, 0.85, 5.05, 5.65, "gothic", mat="roof")
    # Bell tower at the right front junction (NW/+v side in plan),
    # outset from the transept, spire with flying buttresses.
    s.walls(8, 12.6, 4.5, 8.9, 0, 16.5)
    s.box(7.7, 12.9, 4.2, 9.2, 16.5, 17.2, "wall")
    # Slender spire (Photo 1), inset from the tower corners.
    s.pyramid(10.3, 6.7, 1.5, 1.5, 17.2, TOTAL-0.8, mat="roof")
    s.box(10.18, 10.42, 6.58, 6.82, TOTAL-0.8, TOTAL, "trim")  # cross stem
    s.box(9.85, 10.75, 6.6, 6.8, TOTAL-0.45, TOTAL-0.28, "trim")  # cross arm

def openings(s):
    front = ((14, -4.5), (14, 4.5))
    s.win(front, 0.5, 3.4, 5.6, 11.6, "gothic")       # front stained glass
    porch = ((16, -3), (16, 3))
    for t in (0.2, 0.5, 0.8):
        s.win(porch, t, 1.25, 0.8, 4.1, "gothic", mat="roof")  # porch arches
    for seg in (((14, 3), (16, 3)), ((16, -3), (14, -3))):
        s.win(seg, 0.5, 1.1, 0.8, 4.1, "gothic", mat="roof")
    # Transept gable-end stained glass, both arms.
    s.win(((4, 8.5), (11, 8.5)), 0.5, 3.2, 3.4, 11.4, "gothic")
    s.win(((11, -8.5), (4, -8.5)), 0.5, 3.2, 3.4, 11.4, "gothic")
    # Nave side lancets and apse windows.
    for seg in (((-9, 4.5), (4, 4.5)), ((4, -4.5), (-9, -4.5))):
        for t in (0.2, 0.45, 0.7, 0.92):
            s.win(seg, t, 1.15, 3.2, 7.8, "gothic")
    for seg in (((-9, -3.4), (-11.2, -2.6)), ((-11.2, -2.6), (-12.4, -0.9)),
                ((-12.4, -0.9), (-12.4, 0.9)), ((-12.4, 0.9), (-11.2, 2.6)),
                ((-11.2, 2.6), (-9, 3.4))):
        s.win(seg, 0.5, 0.95, 3.0, 6.6, "gothic")  # five apse windows
    # Tower: front entry, lancets above, louvered ventilators.
    tfront = ((12.6, 4.5), (12.6, 8.9))
    s.win(tfront, 0.5, 1.5, 0, 3.6, "gothic", mat="roof")
    for t in (0.3, 0.7):
        s.win(tfront, t, 0.75, 6.2, 10.2, "gothic")
    s.win(tfront, 0.5, 2.0, 12.4, 15.8, "gothic")
    tside = ((8, 8.9), (12.6, 8.9))
    for t in (0.3, 0.7):
        s.win(tside, t, 0.75, 6.2, 10.2, "gothic")
    s.win(tside, 0.5, 2.0, 12.4, 15.8, "gothic")
    s.steps(porch, 0.5, w=3.6, top=0.8, n=4)

def materials(s):
    # Mock buttresses at nave/transept/tower corners.
    for (u, v) in [(14, -4.5), (14, 4.5), (4, -8.5), (11, -8.5), (4, 8.5),
                   (8, 8.9), (12.6, 8.9), (-9, -4.5), (-9, 4.5)]:
        s.box(u-0.45, u+0.45, v-0.45, v+0.45, 0.8, EAVE-0.6, "wall")
        s.box(u-0.55, u+0.55, v-0.55, v+0.55, EAVE-1.5, EAVE-0.6, "wall")
    # Flying buttresses: diagonal stepped struts rising from each tower
    # top corner to the spire shaft (Section 7), in rusticated block.
    for (u, v) in [(8.2, 4.7), (12.4, 4.7), (8.2, 8.7), (12.4, 8.7)]:
        for i in range(5):
            f = i / 5
            cu, cv = u + (10.3 - u) * f, v + (6.7 - v) * f
            s.box(cu-0.22, cu+0.22, cv-0.22, cv+0.22,
                  17.0 + 2.6 * f, 17.45 + 2.6 * f, "wall")
    # Louvered vents under the eave line; front gable cross.
    s.band(-9, 14, -4.5, 4.5, EAVE-0.55, EAVE-0.1, mat="roof", off=0.09)
    s.box(13.9, 14.1, -0.12, 0.12, 13.2, 14.3, "trim")   # concrete gable cross
    s.box(13.9, 14.1, -0.55, 0.55, 13.75, 13.95, "trim")
    # Tracery mullions on the large stained-glass windows (Photo 1):
    # vertical stone bars over front and transept gable glass.
    for v in (-1.1, 0, 1.1):
        s.box(14.02, 14.14, v-0.07, v+0.07, 5.6, 10.9, "trim")
    for v in (-8.62, 8.5):
        for u in (6.4, 7.5, 8.6):
            s.box(u-0.07, u+0.07, v, v+0.12, 3.4, 10.7, "trim")

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 9.0 m / total 24.0 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
