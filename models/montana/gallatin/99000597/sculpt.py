#!/usr/bin/env python3
"""MANUAL bespoke model: Adams Block (99000597), Three Forks.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3,5,7,9,11,13
viewed (cache-first, no NPS fetch), NOT the generic generator. No photo
textures. Evidence: 1918 two-story brick block approx 50x90 ft
(15.24x27.43m), west primary facade to Main St, south primary to Cedar,
east utilitarian alley face with large brick chimney, north party wall
no openings. West: two upper groupings of three 6/6 sash in stone bands,
continuous string course (urn+flagpole at center), checkerboard brick/
stone panels above each grouping, stone quoins, concrete coping on
parapet; ground storefronts altered 1970s brick infill + smaller windows
(photo: sloped pent awning full width). South: group of three near SW
corner + three pairs 6/6, checkerboard above groupings, four pairs of
four-light ground windows now wood-veneer covered (photo awning band),
formal two-story SW-corner entrance: pair 8-light doors, 8-light
casements + 2-light transoms above, intricate stone surround. East:
door flanked by windows, upper 2+2 two-over-two either side of chimney.
FOOTPRINT FLAG: ML polygon merges adjoining north strip (to y=24.7);
building sculpted as text rectangle anchored on SW corner
x[-11.25,16.18] y[-21.0,-5.76], whose east/north edges match the ML
notch (x~16.5, y~-6.4). Parapet 8.3m by photo proportion vs Overture
ML height 6.82m. Plan x=east y=north; glTF [x,h,-y].
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'bb6a3375-6835-42f3-8e47-07499456ece5','version':4,
  'outline':[[-111.5519451,45.8935848],[-111.5521906,45.8935836],[-111.5521863,45.893171],[-111.5518322,45.8931728],[-111.5518329,45.8932408],[-111.5518315,45.8932408],[-111.5518322,45.8933035],[-111.5519743,45.8933028],[-111.5519751,45.8933774],[-111.551943,45.8933776],[-111.5519451,45.8935848]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "99000597", "bb6a3375-6835-42f3-8e47-07499456ece5"
X0, X1, Y0, Y1 = -11.25, 16.18, -21.0, -5.76   # 27.43 x 15.24 m (90x50 ft)
PARAPET = 8.3
REFC = [(X0 + X1) / 2, (Y0 + Y1) / 2]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    west = ([X0, Y0], [X0, Y1]); south = ([X0, Y0], [X1, Y0])
    east = ([X1, Y0], [X1, Y1]); north = ([X1, Y1], [X0, Y1])
    for a, b in (west, south, east, north):
        B.wall(a, b, PARAPET, "wall", 0.0, 0.0, REFC)
        B.strip(a, b, PARAPET - 0.22, PARAPET, "trim", 0.10, REFC)  # coping
    B.roof_slab([[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]], PARAPET - 0.35, inset=0.01)
    # string course west+south (turns corner, text), at top of upper windows
    for a, b in (west, south):
        B.strip(a, b, 6.95, 7.18, "trim", 0.12, REFC)
        B.strip(a, b, 3.95, 4.12, "trim", 0.07, REFC)  # floor band (photo)

    def checker(a, b, t_center, width_m):
        """Checkerboard brick/stone panel: trim squares on wall, 2 rows."""
        n, L = B.outward(a, b, REFC)
        cols = max(4, int(width_m / 0.42))
        for r in range(2):
            for c in range(cols):
                if (r + c) % 2:
                    continue
                t = t_center + ((c + 0.5) / cols - 0.5) * width_m / L
                B.rect(a, b, t, width_m / cols * 0.92, 7.28 + r * 0.42,
                       7.28 + (r + 1) * 0.42 - 0.04, "trim", 0.06, REFC)
    def group(a, b, t_center, count, spacing=1.35):
        """Upper 6/6 sash grouping in stone band + checkerboard above."""
        n, L = B.outward(a, b, REFC)
        width = spacing * (count - 1) + 1.15
        B.rect(a, b, t_center, width + 0.35, 4.55, 6.95, "trim", 0.045, REFC)
        for i in range(count):
            t = t_center + (i - (count - 1) / 2) * spacing / L
            B.window(a, b, t, 0.95, 4.85, 6.75, mullions=1, transom=True, ref=REFC)
        checker(a, b, t_center, width + 0.2)
    def quoins(a, b, t):
        for i in range(9):
            h = 0.45 + i * 0.88
            B.rect(a, b, t, 0.55 if i % 2 else 0.4, h, h + 0.42, "trim", 0.09, REFC)

    # west facade: 2 groups of 3, urn+flagpole center, quoins both corners
    group(west[0], west[1], 0.27, 3)
    group(west[0], west[1], 0.73, 3)
    quoins(west[0], west[1], 0.018); quoins(west[0], west[1], 0.982)
    B.rect(west[0], west[1], 0.5, 0.5, 6.9, 7.55, "trim", 0.22, REFC)  # stone urn
    g.cylinder("accent", [X0 - 0.28, 7.4, 13.38], 0.035, 3.6, segments=8)  # flagpole
    # south facade: group of 3 near SW corner + three pairs
    group(south[0], south[1], 0.13, 3)
    for t in (0.38, 0.62, 0.86):
        group(south[0], south[1], t, 2)
    quoins(south[0], south[1], 0.012); quoins(south[0], south[1], 0.988)

    def awning(a, b):
        """Sloped pent awning/veneer band over ground floor (photos)."""
        n, L = B.outward(a, b, REFC)
        a2 = [a[0] + n[0] * 1.15, a[1] + n[1] * 1.15]
        b2 = [b[0] + n[0] * 1.15, b[1] + n[1] * 1.15]
        g.quad("roof", P(a2, 3.15), P(b2, 3.15), P(b, 3.95), P(a, 3.95), u=6, v=1)
        B.strip(a, b, 2.55, 3.95, "roof", 0.05, REFC)  # veneer/infill band
    awning(west[0], west[1])
    awning([-8.4, Y0], south[1])  # south awning breaks at formal entrance
    # west ground: two altered storefronts, smaller windows + recessed doors
    for t in (0.27, 0.73):
        B.window(west[0], west[1], t - 0.09, 1.7, 0.75, 2.45, mullions=2, ref=REFC)
        B.door(west[0], west[1], t + 0.10, w=1.05, h0=0.1, h1=2.45, ref=REFC)
    # south ground: four pairs of four-light windows (veneer covered: dark)
    for t in (0.30, 0.50, 0.70, 0.90):
        for s in (-0.022, 0.022):
            B.window(south[0], south[1], t + s, 0.85, 0.9, 2.4, mullions=1, ref=REFC)
    # formal SW entrance on south face: stone surround, paired doors,
    # 8-light casements + transoms above (two-story composition)
    for tt in (0.045 - 1.25 / 27.43, 0.045 + 1.25 / 27.43):  # surround jambs
        B.rect(south[0], south[1], tt, 0.42, 0.0, 4.45, "trim", 0.14, REFC)
    B.rect(south[0], south[1], 0.045, 2.9, 4.25, 4.6, "trim", 0.14, REFC)  # lintel
    B.rect(south[0], south[1], 0.045, 2.5, 2.58, 2.82, "trim", 0.10, REFC)
    B.door(south[0], south[1], 0.045, w=1.7, h0=0.08, h1=2.55, ref=REFC)
    for s in (-0.021, 0.021):
        B.window(south[0], south[1], 0.045 + s, 0.72, 2.85, 4.05, mullions=1,
                 transom=True, ref=REFC)
    B.steps(south[0], south[1], 0.045, w=2.2, top=0.16, nsteps=1, ref=REFC)

    # east alley face: large chimney center, door+windows, upper 2+2
    cy = (Y0 + Y1) / 2
    g.box("wall", [X1 + 0.55, 6.5, -cy], [1.15, 13.0, 1.5])
    g.box("trim", [X1 + 0.55, 13.05, -cy], [1.35, 0.22, 1.7])
    for t in (0.16, 0.32, 0.68, 0.84):
        B.window(east[0], east[1], t, 0.9, 4.9, 6.6, mullions=1, ref=REFC)
    B.door(east[0], east[1], 0.42, w=1.0, h0=0.1, h1=2.4, ref=REFC)
    B.window(east[0], east[1], 0.30, 0.9, 1.0, 2.4, ref=REFC)
    B.window(east[0], east[1], 0.58, 1.5, 1.0, 2.4, mullions=1, ref=REFC)
    # north party wall: no openings (text)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("brick")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Adams Block", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.55, 0.33, 0.25, 1],   # face brick (photos B/W)
             "roofColor": [0.32, 0.30, 0.29, 1],   # built-up asphalt/awning
             "accentColor": [0.15, 0.18, 0.21, 1],
             "eaveHeightM": PARAPET, "totalHeightM": 13.16,
             "heightNote": "Manual model from nomination S7 (50x90ft) + photos; parapet 8.3m by photo proportion, chimney 13.2m; Overture ML footprint merges north adjoining strip, excluded and flagged."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
