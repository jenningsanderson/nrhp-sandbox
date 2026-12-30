#!/usr/bin/env python3
"""Bishop National Bank of Hawaii (First Hawaiian Bank), HI 50, Waimea.
Individual sculpt from nomination Section 7 + Photos PDF p.1 (front
elevation facing west): single-story concrete Neo-Classical bank, first
floor 3 ft off ground, entry porch with Ionic columns supporting an
entablature, dentil cornice with crown mould, partially balustraded
parapet, two rectilinear windows each side of the entry.
Chosen footprint 02059ded (nearest, 24.8 m; assumptive - see README):
L-shaped 19.5 m SW facade x 15.8 m deep, NE rear corner stepped in.
Frame: u at 32.1 deg = SW facade (u=-8.24) to NE rear (u=7.68);
v = u+90, SE end v=-11.57, NW end v=7.96, notch u>0.55 & v>3.61.
Anchor is the footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF = "78001026"; NAME = "Bishop National Bank of Hawaii"; GERS = "02059ded-9fea-4344-aa65-171f1fc492f3"
ANG = 32.1; EAVE = 5.4; TOTAL = 6.1
WALL = [0.82, 0.78, 0.70, 1]; ROOF = [0.45, 0.43, 0.40, 1]; ACCENT = [0.16, 0.20, 0.24, 1]; TEXTURE = "ashlar"
ANCHOR = (-159.66679156666666, 21.956335566666667)
WKB = "010300000001000000070000009ee117a856f563c0806c4892d6f435405fe6e03e57f563c0cfcd48ced3f43540b3d0ce6956f563c045ad7a0acaf435403a083a5a55f563c0fb308c05cff435408dd5e6ff55f563c07a67599cd6f435404599b27856f563c076824765d4f435409ee117a856f563c0806c4892d6f43540"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '02059ded-9fea-4344-aa65-171f1fc492f3', 'version': 1, 'outline': [[-159.6668282, 21.9563991], [-159.6669001, 21.9563569], [-159.6667985, 21.9562079], [-159.666669, 21.9562839], [-159.666748, 21.9563997], [-159.6668056, 21.9563659], [-159.6668282, 21.9563991]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, TH = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, TH)
    # L-shaped single-story concrete block, floor raised 0.91 m (3 ft)
    s.walls(-8.24, 0.55, -11.57, 7.96, 0, EAVE, sides="WSN")
    s.walls(0.55, 7.68, -11.57, 3.61, 0, EAVE, sides="ES")
    s.seg((0.55, 7.96), (0.55, 3.61), 0, EAVE)
    s.seg((0.55, 3.61), (7.68, 3.61), 0, EAVE)
    # raised plinth and flat roof slabs behind the parapet (two L arms)
    s.box(-8.45, 0.7, -11.75, 8.15, 0, 0.55, "trim")
    s.box(0.55, 7.85, -11.75, 3.8, 0, 0.55, "trim")
    s.box(-8.24, 0.55, -11.57, 7.96, EAVE, EAVE + 0.15, "roof")
    s.box(0.55, 7.68, -11.57, 3.61, EAVE, EAVE + 0.15, "roof")
    # parapet around the full L perimeter
    per = [(-8.24, -11.57), (-8.24, 7.96), (0.55, 7.96), (0.55, 3.61),
           (7.68, 3.61), (7.68, -11.57), (-8.24, -11.57)]
    for a, b in zip(per, per[1:]):
        s.seg(a, b, EAVE, TOTAL, "trim")
    # SW facade (facing west): central entry, two tall windows each side
    facade = ((-8.24, -11.57), (-8.24, 7.96))
    s.win(facade, 0.50, 1.9, 0.91, 3.35, "door")
    s.win(facade, 0.50, 1.6, 3.75, 4.85)  # window over entry, photo p.1
    for t in (0.13, 0.31, 0.69, 0.87):
        s.win(facade, t, 1.35, 1.55, 4.6)
    # Ionic entry porch: two free columns flanking the door, entablature
    for v in (-4.3, 0.7):
        s.column(-8.75, v, 0.91, 5.0, r=0.28)
    s.box(-9.05, -8.1, -5.3, 1.7, 5.0, 5.45, "trim")
    s.steps(facade, 0.50, w=3.2, top=0.91, n=5)
    # outer pilasters answering the columns (photo p.1)
    for v in (-8.6, 5.0):
        s.box(-8.48, -8.12, v - 0.38, v + 0.38, 0.91, 5.0, "trim")
    # side and rear rectilinear windows, rhythm inferred from facade
    nw = ((-8.24, 7.96), (0.55, 7.96))
    for t in (0.30, 0.72):
        s.win(nw, t, 1.25, 1.7, 4.4)
    se = ((7.68, -11.57), (-8.24, -11.57))
    for t in (0.22, 0.50, 0.78):
        s.win(se, t, 1.25, 1.7, 4.4)
    rear = ((7.68, -11.57), (7.68, 3.61))
    for t in (0.30, 0.70):
        s.win(rear, t, 1.25, 1.7, 4.4)
    # dentil cornice + crown mould band under the parapet, all round
    for a, b in zip(per, per[1:]):
        s.B.strip(T(*a), T(*b), 5.02, EAVE, "trim", 0.10)
    # partially balustraded parapet across the facade (photo p.1)
    s.rail(((-8.35, -8.5), (-8.35, 5.0)), EAVE + 0.08, TOTAL - 0.05, n=25)
    # sign frieze band on the facade (lettering not modelled)
    s.box(-8.42, -8.20, -8.8, 5.3, 4.92, 5.32, "trim")
    # column capitals and a water-table band at the raised floor line
    for v in (-4.3, 0.7):
        s.box(-9.05, -8.45, v - 0.42, v + 0.42, 4.82, 5.02, "trim")
    for a, b in zip(per, per[1:]):
        s.B.strip(T(*a), T(*b), 0.82, 1.02, "trim", 0.07)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
    "Floor raised 0.91m (3ft, nomination); eave/entablature 5.4 and parapet total 6.1 from photo proportion vs 19.5m facade; no dimensions in nomination.",
    photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate"))
