#!/usr/bin/env python3
"""MANUAL bespoke HELD model: C. B. Power Bungalow (95000380), Wolf Creek.
Read Section 7 + Photos (library, garage, ice house, bungalow SE/south/east).
Evidence: complex of 5 contributing buildings (bungalow, library/caretaker,
garage, ice house, dog house) + barn; bungalow 'rectangular plan, extended
clipped gable roof, projecting eaves rounded rafter ends, asphalt shingles;
east main facade two shed dormers, two tall native stone chimneys, recessed
entrance clipped-gable roof on heavy square stone piers flared base log
purlins knee braces, open porch concrete pad stone steps, sun porch south
screen/multi-pane; shaved cedar logs chinked, north timber+shingle gable,
ten 6/1 windows; west pergola cutaway log posts, shed dormer, third stone
chimney; south log, secondary entrance sidelight, sun porch SE, upper balcony
recessed under gable log rail, French doors fanlight; stone foundation'.
FOOTPRINT: HELD/UNMATCHED. Queue candidate 649cbaa2 228 m SW (67 m2) and
c21c2542 235 m SW (137 m2) are the only cached footprints within 350 m of the
circumscribed-polygon point; neither can be identified as main bungalow vs
library/garage, and main house in photos is larger. Do not force. Held model
main bungalow only, plan estimated 11x22 m from photos (no dims in text),
ridge N-S, eave 4.3 ridge 7.4 estimated. East = +x, south = -y.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF, GERS = "95000380", ""

def build():
    x0, x1, y0, y1 = -5.5, 5.5, -11, 11
    B = Builder([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])
    B.box("trim", x0-0.15, x1+0.15, y0-0.15, y1+0.15, 0, 0.7)   # stone foundation
    B.box("wall", x0, x1, y0, y1, 0.7, 4.3)                     # cedar log walls
    # clipped gable (jerkinhead): main gable + clipped end caps
    B.gable(x0, x1, y0+1.6, y1-1.6, 4.3, 7.4, axis="y", over=0.65)
    for yy in (y0+0.8, y1-0.8):
        B.hip(x0, x1, yy-0.9, yy+0.9, 4.3, 6.55, 2.6, over=0.6)
    # south gable balcony recessed, log rail, French doors + fanlight
    B.box("trim", -3.4, 3.4, y0-0.25, y0+0.7, 4.25, 4.45)
    B.box("wall", -3.4, 3.4, y0-0.3, y0-0.12, 4.45, 5.35)
    B.rect([x0,y0],[x1,y0], 0.5, 2.2, 4.5, 6.55)
    B.disc([x0,y0],[x1,y0], 0.5, 1.5, 6.75)
    for t in (0.22, 0.78):
        B.rect([x0,y0],[x1,y0], t, 1.5, 4.6, 6.1)
        B.rect([x0,y0],[x1,y0], t, 1.3, 1.5, 3.3)
    B.door([x0,y0],[x1,y0], 0.5, w=1.1, h0=0.7, h1=2.9)        # secondary + sidelight
    B.rect([x0,y0],[x1,y0], 0.62, 0.45, 1.2, 2.9)
    # east facade: two shed dormers, two tall stone chimneys, entry porch, sun porch
    E = ([x1,y0],[x1,y1])
    for cy in (-5.5, 5.5):
        B.box("wall", x1-2.2, x1+0.15, cy-2.3, cy+2.3, 4.55, 6.15)
        B.roof_quad("roof", ([x1+0.45, cy-2.55], 6.15), ([x1+0.45, cy+2.55], 6.15),
                    ([x1-2.5, cy+2.55], 6.85), ([x1-2.5, cy-2.55], 6.85))
        for t in (0.3, 0.55, 0.8):
            B.rect([x1+0.15, cy-2.3], [x1+0.15, cy+2.3], t, 0.85, 4.85, 5.95)
    for cy in (-8.2, 8.2):
        B.box("trim", x1-0.45, x1+0.6, cy-0.55, cy+0.55, 0, 7.95)   # stone chimneys
        B.box("trim", x1-0.58, x1+0.73, cy-0.68, cy+0.68, 7.85, 8.08)
    # recessed entry porch centre-east, clipped gable on flared stone piers
    B.box("trim", x1, x1+2.6, -2.6, 2.6, 0, 0.45)
    for yy in (-2.3, 2.3):
        B.box("trim", x1+2.0, x1+2.75, yy-0.45, yy+0.45, 0.45, 3.35)
        B.box("trim", x1+1.85, x1+2.9, yy-0.6, yy+0.6, 0.45, 1.15)
    B.hip(x1-0.3, x1+2.9, -3.0, 3.0, 3.5, 5.15, 1.35, over=0.25)
    B.door(E[0], E[1], 0.5, w=1.25, h0=0.45, h1=2.95)
    B.steps([x1+2.6,-2.6],[x1+2.6,2.6], 0.5, w=2.0, top=0.45, n=3)
    # sun porch SE: screened multi-pane enclosure
    B.box("trim", x1-0.05, x1+2.1, y0, -3.4, 0.7, 3.35)
    B.roof_quad("roof", ([x1+2.35, y0-0.2], 3.35), ([x1+2.35, -3.2], 3.35),
                ([x1-0.3, -3.2], 3.95), ([x1-0.3, y0-0.2], 3.95))
    for t in (0.18, 0.42, 0.66, 0.9):
        B.rect([x1+2.1,y0],[x1+2.1,-3.4], t, 1.15, 1.15, 3.1, mat="accent")
    for t in (0.14, 0.3, 0.7, 0.86):
        B.rect(E[0], E[1], t, 1.05, 1.5, 3.35)
    # north gable shingle/timber + windows; west pergola, dormer, third chimney
    N = ([x1,y1],[x0,y1])
    for t in (0.3, 0.5, 0.7):
        B.rect(N[0], N[1], t, 1.0, 1.5, 3.35)
    B.rect(N[0], N[1], 0.5, 1.1, 4.7, 6.0)
    Wd = ([x0,y1],[x0,y0])
    for t in (0.16, 0.34, 0.68, 0.86):
        B.rect(Wd[0], Wd[1], t, 1.0, 1.5, 3.35)
    B.box("trim", x0-0.65, x0+0.45, -8.75, -7.65, 0, 7.95)
    for yy in (-2.2, 0, 2.2):   # pergola log posts west centre
        B.column(x0-1.7, yy, 0.45, 3.5, 0.13, mat="wall")
    B.box("wall", x0-1.95, x0+0.2, -2.7, 2.7, 3.5, 3.72)
    return B

if __name__ == "__main__":
    B = build(); root = Path(__file__).resolve().parents[2]
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = root/"conflation/lewis-clark-test/held"; bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": REF, "name": "C. B. Power Bungalow (held, unmatched)", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF",
             "photoPage": "", "photoPdfPage": 1, "wallColor": [0.36,0.27,0.19,1],
             "roofColor": [0.30,0.28,0.26,1], "accentColor": [0.55,0.62,0.60,1],
             "eaveHeightM": 4.3, "totalHeightM": 8.08,
             "heightNote": "HELD unmatched: only 2 cached footprints within 350m, neither identifiable as main bungalow in 5-building complex. Held model main house only, plan 11x22m and heights estimated from nomination photos/text; log walls, stone chimneys/piers, clipped gable."}
    print(REF, bm.write_gltf(model, B.g, b""))
