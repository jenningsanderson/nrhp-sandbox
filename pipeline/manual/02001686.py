#!/usr/bin/env python3
"""MANUAL bespoke HELD model: Thomas P. Regan Cabin (02001686), McDonald Pass.
Read Section 7 + Photos #1-6 (east, north, west, south, northeast, detail).
Evidence: 'south-facing clearing Walker Gulch east of McDonald Pass, oriented
roughly west to east, dirt road 300 yd north from MT-12; single story L-shaped
plan, peeled logs saddle-notched battered corners, rubblestone foundation
retaining wall stone entry steps, massive battered rubblestone fireplace/
chimney; moderate pitch roof exposed rafter tails, frame/rafter milled lumber
single purlin, projects on gable ends, wood shingles; south two window
openings, north one, east one + main doorway, each pair of 4/4 double-hung,
board heads/sills, wooden shutters 1970s; uncovered deck porch wraps southwest
corner in rubblestone foundation wall, 1992 decking; kitchen projecting rear'.
FOOTPRINT: HELD/UNMATCHED. No cached Overture footprint within 350 m;
queue candidate 57a78c2f is 2,661 m away. Forest canopy / remote cabin absent
from ML+OSM extract. Held model from nomination/photos, plan estimated
9.5x6 m main + rear kitchen projection, eave 2.9 ridge 4.9 estimated.
East = +x (door gable), south = -y.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF, GERS = "02001686", ""

def build():
    x0, x1, y0, y1 = -4.75, 4.75, -3.0, 3.0
    B = Builder([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])
    B.box("trim", x0-0.2, x1+0.2, y0-0.2, y1+0.2, 0, 0.75)    # rubblestone foundation
    B.box("wall", x0, x1, y0, y1, 0.75, 2.9)                  # peeled log walls
    # rear (north) kitchen projection making L plan
    B.box("trim", -4.2, -0.6, y1, y1+2.1, 0, 0.75)
    B.box("wall", -4.2, -0.6, y1, y1+2.1, 0.75, 2.65)
    B.gable(-4.2, -0.6, y1-0.4, y1+2.1, 2.65, 3.9, axis="y", over=0.45)
    B.rect([-4.2,y1+2.1],[-0.6,y1+2.1], 0.5, 1.15, 1.35, 2.45)  # north window pair
    # moderate gable roof ridge E-W, projecting gable ends, wood shingle
    B.gable(x0, x1, y0, y1, 2.9, 4.9, axis="x", over=0.45)
    # massive battered rubblestone chimney (west end, photo #3)
    B.box("trim", x0-1.15, x0+0.3, -1.2, 1.2, 0, 3.2)
    B.box("trim", x0-0.95, x0+0.2, -0.95, 0.95, 3.2, 5.45)
    B.box("trim", x0-0.95, x0+0.25, -0.92, 0.92, 5.45, 5.7)
    # south: two paired 4/4 windows with shutters
    S = ([x0,y0],[x1,y0])
    for t in (0.32, 0.72):
        B.rect(S[0], S[1], t, 1.35, 1.25, 2.55)
        B.rect(S[0], S[1], t-0.115, 0.42, 1.25, 2.55, mat="wall")
        B.rect(S[0], S[1], t+0.115, 0.42, 1.25, 2.55, mat="wall")
    # east gable: main doorway + paired window, stone steps
    E = ([x1,y0],[x1,y1])
    B.door(E[0], E[1], 0.68, w=1.0, h0=0.75, h1=2.7)
    B.rect(E[0], E[1], 0.3, 1.25, 1.3, 2.55)
    B.steps(E[0], E[1], 0.68, w=1.7, top=0.75, n=3)
    # north wall single paired window (east of kitchen projection)
    B.rect([x1,y1],[x0,y1], 0.28, 1.25, 1.3, 2.55)
    # SW deck porch in rubblestone retaining wall
    B.box("trim", x0-0.25, -1.2, y0-1.9, y0, 0, 0.55)
    B.box("wall", x0-0.1, -1.35, y0-1.75, y0-0.05, 0.55, 0.72)  # deck boards
    return B

if __name__ == "__main__":
    B = build(); root = Path(__file__).resolve().parents[2]
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = root/"conflation/lewis-clark-test/held"; bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": REF, "name": "Thomas P. Regan Cabin (held, unmatched)", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF",
             "photoPage": "", "photoPdfPage": 1, "wallColor": [0.34,0.25,0.17,1],
             "roofColor": [0.38,0.33,0.28,1], "accentColor": [0.72,0.70,0.62,1],
             "eaveHeightM": 2.9, "totalHeightM": 5.7,
             "heightNote": "HELD unmatched: no Overture footprint within 350m (nearest queue candidate 2661m). Held model from nomination/photos, plan/heights estimated; peeled log, rubblestone foundation/chimney, wood shingle gable."}
    print(REF, bm.write_gltf(model, B.g, b""))
