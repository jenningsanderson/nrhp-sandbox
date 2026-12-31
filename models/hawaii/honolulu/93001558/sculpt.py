#!/usr/bin/env python3
"""Smyth, Mabel, Memorial Building (93001558). Evidence: 1941 C.W. Dickey, two-storied L-shaped reinforced-concrete structure with stucco surface, ceramic-tile hip roof with overhanging eaves, approx 42x69 ft, main entrance from parking lot via two stair sets to a central landing, ape-leaf railing design and large ape-leaf/caduceus panel above door, balanced but asymmetrical facade: four office bays left of entrance each with single large metal casement pair per floor in vertical panels with ape-leaf reliefs below second-story windows, larger Alice Yates Room/library at far left with three casement sets per floor, auditorium right of entrance revealed by inset vertical panels matching window-bay dimensions, bronze rain spouts. Photos viewed: front/south elevation from street, entrance panel numbered 510, railing, interior door.
Match: REASSIGNED - NRHP point at Punchbowl/Beretania intersection, top candidates Honolulu Hale/Hawaii State Library/Kalanimoku Building all rejected as named neighbours; this Overture footprint is named 'The Queen's Conference Center' (the Smyth Building's later name, hipped roof, height 9.27 m) at 510 S Beretania coordinates. Footprint 865 m2 is far larger than the nomination 42x69 ft (269 m2): merged/oversize outline, modelled whole and flagged.
Local frame u at 26 deg (long axis NW-SE along v, front/south facade at -u). Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "93001558"; NAME = "Smyth, Mabel, Memorial Building"
GERS = "7cca6c2e-a0da-4173-ac8e-d1266272df70"
FOOTPRINTS=[
 {'gersId': '7cca6c2e-a0da-4173-ac8e-d1266272df70', 'version': 2, 'outline': [[-157.8552526, 21.3070934], [-157.8552596, 21.3071067], [-157.8553966, 21.3070443], [-157.8551636, 21.3066007], [-157.8550266, 21.306663], [-157.8550591, 21.3067249], [-157.8551208, 21.3068425], [-157.8552045, 21.3070019], [-157.8552526, 21.3070934]]},
]
ANG = 26; EAVE = 7.4; TOTAL = 10.2
WALL = [0.86, 0.8, 0.68, 1]; ROOF = [0.55, 0.3, 0.2, 1]
ACCENT = [0.35, 0.42, 0.38, 1]; TEXTURE = "stucco"
ANCHOR = (-157.855185425, 21.306884675)
WKB = "01030000000100000009000000355ab33a5ebb63c044d14dac9d4e3540e27261495ebb63c0eae1708b9e4e354082c3b0685fbb63c058ec8a749a4e354059d70d805dbb63c0436e2b627d4e3540b986be605cbb63c0ace46377814e3540b6d4e6a45cbb63c06e5ee685854e354024c44b265dbb63c0db85e63a8d4e35408cdcd3d55dbb63c0534f30ad974e3540355ab33a5ebb63c044d14dac9d4e3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def massing(s):
    # Documented 42x69 ft (12.8x21.0 m) L-plan rebuilt inside the merged
    # 865 m2 outline, on its NW portion (510 S Beretania place point);
    # the SE remainder of the outline is later annex fabric, not modelled.
    # Front (south) facade at u=-11, far-left rooms at +v, auditorium -v.
    s.walls(-11, 1.8, -0.5, 20.5, 0, EAVE)
    s.walls(-11.6, 1.8, 16, 20.5, 0, EAVE)          # L return, far-left end
    # Ceramic-tile hip roof with deep overhanging eaves.
    s.roof_hip(-11, 1.8, -0.5, 20.5, EAVE, TOTAL, inset=5.2, over=1.0)
    # Entrance landing block projecting on the front (-u) facade.
    s.walls(-12.4, -11, 4.4, 7.4, 0, 5.6)
    s.box(-12.8, -10.8, 4.0, 7.8, 5.6, 6.05, "accent")

def openings(s):
    front = ((-11, -0.5), (-11, 20.5))
    def fv(v): return (v + 0.5) / 21.0
    # Four office bays left (+v) of the entrance: casement pair per floor.
    for v in (8.3, 10.5, 12.7, 14.9):
        s.win(front, fv(v), 1.7, 1.15, 3.15)
        s.win(front, fv(v), 1.7, 4.55, 6.55)
    # Far-left larger rooms: three casement sets per floor (Section 7).
    for v in (16.9, 18.25, 19.6):
        s.win(((-11.6, 16), (-11.6, 20.5)), (v-16)/4.5, 1.05, 1.0, 3.3)
        s.win(((-11.6, 16), (-11.6, 20.5)), (v-16)/4.5, 1.05, 4.4, 6.7)
    # Auditorium right of entrance: inset panels only, NO windows.
    # (Panels themselves are in materials().)
    # Entrance door under the ape-leaf panel; rear casements regular.
    s.win(((-12.4, 4.4), (-12.4, 7.4)), 0.5, 2.0, 0.9, 3.6, "door")
    rear = ((1.8, 20.5), (1.8, -0.5))
    for i in range(6):
        t = (i + 0.5) / 6
        s.win(rear, t, 1.7, 1.15, 3.15); s.win(rear, t, 1.7, 4.55, 6.55)
    for seg in (((-11, -0.5), (1.8, -0.5)), ((1.8, 20.5), (-11, 20.5))):
        s.win(seg, 0.35, 1.6, 1.15, 3.15); s.win(seg, 0.65, 1.6, 4.55, 6.55)
    # Two stair sets to the central landing.
    s.steps(((-12.4, 4.4), (-12.4, 7.4)), 0.28, w=1.5, top=0.9, n=5)
    s.steps(((-12.4, 4.4), (-12.4, 7.4)), 0.72, w=1.5, top=0.9, n=5)

def materials(s):
    # Ape-leaf/caduceus panel above the entrance (Photo 3): accent field
    # with raised trim leaves in rows and a central caduceus stem with
    # stepped snake curves either side.
    s.box(-12.62, -12.38, 4.35, 7.45, 3.75, 5.55, "accent")
    for i, z in enumerate((4.05, 4.55, 5.05)):
        for v in (4.85, 5.45, 6.35, 6.95):
            s.box(-12.78, -12.62, v-0.2, v+0.2, z, z+0.34, "trim")
    s.box(-12.8, -12.64, 5.82, 5.98, 3.85, 5.5, "trim")       # caduceus stem
    for i in range(4):
        s.box(-12.78, -12.64, 5.55+0.14*(i % 2), 5.8+0.14*(i % 2),
              4.15+i*0.32, 4.38+i*0.32, "trim")               # snake, left
        s.box(-12.78, -12.64, 6.0-0.14*(i % 2), 6.25-0.14*(i % 2),
              4.15+i*0.32, 4.38+i*0.32, "trim")               # snake, right
    # Office-bay vertical panels + ape reliefs below upper windows;
    # auditorium inset panels (no windows) at the same rhythm.
    for v in (8.3, 10.5, 12.7, 14.9):
        s.box(-11.22, -10.95, v-1.0, v+1.0, 0.55, EAVE-0.25, "trim")
        s.box(-11.34, -11.2, v-0.75, v+0.75, 3.85, 4.45, "accent")
    for v in (0.6, 2.5):
        s.box(-11.18, -10.98, v-0.85, v+0.85, 0.55, EAVE-0.25, "trim")
        for z in (1.6, 3.4, 5.2):
            s.box(-11.3, -11.18, v-0.55, v+0.55, z, z+0.5, "accent")
    # Ape-leaf entrance railing (Photo 4): low posts, top rail, and
    # leaf panels between, flanking the landing.
    for v in (3.9, 4.9, 6.9, 7.9):
        s.box(-13.0, -12.72, v-0.14, v+0.14, 0.9, 1.85, "accent")
    s.box(-13.0, -12.72, 3.9, 7.9, 1.72, 1.88, "accent")
    for v in (4.4, 7.4):
        s.box(-12.96, -12.78, v-0.42, v+0.42, 0.98, 1.68, "trim")
        s.box(-13.04, -12.94, v-0.2, v+0.2, 1.12, 1.54, "accent")
    s.band(-11, 1.8, -0.5, 20.5, EAVE-0.35, EAVE, mat="trim", off=0.12)
    s.band(-11, 1.8, -0.5, 20.5, 0, 0.5, mat="accent", off=0.09)
    # Bronze rain spouts at the eave corners.
    for v in (-0.1, 20.1):
        s.box(-11.95, -11.7, v-0.13, v+0.13, EAVE-0.5, EAVE-0.15, "accent")

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.4 m / total 10.2 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
