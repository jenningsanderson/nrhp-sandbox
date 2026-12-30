#!/usr/bin/env python3
"""MANUAL bespoke model: Administration Building (86002058), Fort Peck.
Read Section 7/description (.cache-nrhp-text/86002058.txt) + viewed Photos
PDF p.1 (looking east-northeast, 22 Feb 1985) and p.2 caption.
Cache-first, no NPS fetch. No generic generator, no photo textures.
Evidence (text): Permanent Administration Building, solitary at NE end of
grass mall facing flagpole, basically rectangular with length facing mall,
Colonial Revival, rectangular plan with flanking dependencies, parapeted
roof with cupola, two-story cast-in-place concrete walls, clay roof,
unfinished concrete, painted trim, built 1934, temporary wings demolished
c.1950.
Evidence (photo, overrides parapet wording): main block two-story with
steep pitched clay-tile gable roof (no parapet), central louvered cupola
with conical cap + tall finial on ridge, brick chimneys at both gable
ends, stone/concrete gable ends with small attic window, seven upper
front windows with dark shutters, full-width one-story front porch/lean-to
with tiled shed roof on piers/posts, central double entrance with
transom, ground windows behind porch, lower flanking dependencies both
ends set at differing depths, ashlar-scored concrete walls.
FOOTPRINT: Overture/OSM polygon is the whole 70.9x23.5m complex in local
frame (u=SSE long axis at -72.5deg, v=ENE back; front faces WSW/-v):
main block u-9.5..12.3, connectors and large NW/SE dependency zones to
u-33.3/+37.5. Dependencies modeled lower (eave 4.2-5.0) so main block
dominates per photo; polygon may include post-1934 wings beyond the
text's flanking dependencies (flagged). ML height 5.02m rejected
(dependency/mean); main eave 7.0/ridge 10.3/cupola finial 13.6 by photo
proportion on 21.8m main length.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'62c541be-a4a4-43be-8e98-df7d186cc84a','version':2,
  'outline':[[-106.445135,48.0100225],[-106.4452231,48.0102076],[-106.4452584,48.0102001],[-106.4453143,48.0103176],[-106.4452654,48.010328],[-106.4453077,48.0104169],[-106.4456073,48.0103531],[-106.4455569,48.0102473],[-106.4454814,48.0102634],[-106.4454242,48.0101434],[-106.4454586,48.0101361],[-106.4453788,48.0099686],[-106.4453531,48.009974],[-106.4452939,48.0098497],[-106.4453577,48.009836],[-106.4453137,48.0097435],[-106.4450929,48.0097906],[-106.445197,48.0100093],[-106.445135,48.0100225]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86002058", "62c541be-a4a4-43be-8e98-df7d186cc84a"
ANG = math.radians(-72.5); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
EAVE, RIDGE = 7.0, 10.3
POLY = [[-33.3, -11.9], [37.5, -11.9], [37.5, 11.6], [-33.3, 11.6]]

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def win(B, a, b, t, w=1.05, h0=4.35, h1=6.35, shutters=False):
    B.rect(a, b, t, w, h0, h1, mat="accent", mullions=0)
    if shutters:
        n, L = B.outward(a, b)
        for s in (-1, 1):
            B.poly(a, b, t + s*(w/2+0.22)/L, 0.38,
                   [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.06)

def block(B, x0, x1, y0, y1, eave, ridge, roof="gable"):
    B.box("wall", x0, x1, y0, y1, 0.0, eave)
    B.box("trim", x0-0.06, x1+0.06, y0-0.06, y1+0.06, eave-0.32, eave-0.08)  # cornice band
    if roof == "gable":
        B.gable(x0, x1, y0, y1, eave, ridge, axis="x", mat="roof", over=0.38)
    elif roof == "hip":
        B.hip(x0, x1, y0, y1, eave, ridge, min(4.0, (y1-y0)/2), mat="roof", over=0.38)

def build():
    _pts, _b = footprint(GERS)
    B = Builder(POLY); g = B.g
    # ---- flanking dependencies + connectors (lower, per photo/footprint zones) ----
    block(B, -33.0, -21.2, -8.0, 8.0, 4.0, 6.15)                 # NW dependency
    block(B, -21.2, -9.5, -5.8, 7.8, 4.55, 6.55)                  # NW connector
    block(B, 12.3, 26.8, -6.3, 5.9, 4.55, 6.55)                   # SE connector
    block(B, 26.8, 37.3, -10.8, 5.8, 4.0, 6.15)                  # SE dependency
    # ---- main block ----
    block(B, -9.5, 12.3, -5.6, 7.6, EAVE, RIDGE)
    B.box("wall", -6.0, 9.0, 7.6, 10.55, 0.0, 6.1)              # rear projection (footprint)
    B.hip(-6.0, 9.0, 7.6, 10.55, 6.1, 7.6, 1.4, mat="roof", over=0.3)
    # gable-end chimneys + attic windows
    B.chimney(-9.1, 1.0, 8.6, 11.35, w=1.15, mat="accent")
    B.chimney(11.9, 1.0, 8.6, 11.35, w=1.15, mat="accent")
    win(B, [12.3, -5.6], [12.3, 7.6], 0.52, w=0.62, h0=7.9, h1=9.0)   # SE gable attic (photo)
    win(B, [-9.5, 7.6], [-9.5, -5.6], 0.48, w=0.62, h0=7.9, h1=9.0)
    # ---- cupola: louvered drum, conical cap, finial ----
    cx, cy = 1.4, 1.0
    g.box("trim", [cx, RIDGE+0.12, -cy], [2.3, 0.35, 2.3])
    g.cylinder("accent", [cx, RIDGE+0.25, -cy], 1.0, 1.55, segments=8)
    for i in range(3):                                          # louver bands
        g.cylinder("trim", [cx, RIDGE+0.60+i*0.42, -cy], 1.03, 0.09, segments=8)
    g.cone("roof", [cx, RIDGE+1.8, -cy], 1.35, 1.15, segments=8)
    g.cylinder("accent", [cx, RIDGE+2.85, -cy], 0.045, 1.0, segments=6)
    g.sphere("accent", [cx, RIDGE+3.02, -cy], 0.13)
    # ---- front (WSW, v=-5.6): seven shuttered upper windows ----
    front = ([-9.5, -5.6], [12.3, -5.6])
    for i in range(7):
        win(B, front[0], front[1], 0.10 + i*0.1333, shutters=True)
    # back upper windows (inferred rhythm, no shutters claimed)
    back = ([12.3, 7.6], [-9.5, 7.6])
    for i in range(7):
        win(B, back[0], back[1], 0.10 + i*0.1333)
    # ---- full-width front porch / lean-to ----
    B.box("trim", -9.7, 12.5, -8.45, -5.6, 0.0, 0.32)           # porch floor/plinth
    B.roof_quad("roof", ([-9.85, -8.62], 3.18), ([12.65, -8.62], 3.18),
                ([12.65, -5.35], 4.05), ([-9.85, -5.35], 4.05))
    B.strip([-9.85, -8.62], [12.65, -8.62], 2.92, 3.18, "trim", 0.02)
    for x in (-9.35, -5.9, -2.45, 1.4, 5.25, 8.7, 12.15):       # piers/posts
        B.column(x, -8.15, 0.32, 2.95, r=0.17, mat="trim", square=True)
    B.box("wall", -9.85, -9.15, -8.45, -5.6, 0.0, 3.25)         # porch end piers (photo)
    B.box("wall", 11.95, 12.65, -8.45, -5.6, 0.0, 3.25)
    # ground floor behind porch: central double door + windows
    B.door(front[0], front[1], 0.5, w=1.9, h0=0.32, h1=2.85, double=True, transom=True)
    B.steps(front[0], front[1], 0.5, w=2.6, top=0.32, n=2)
    for t in (0.10, 0.23, 0.36, 0.64, 0.77, 0.90):
        win(B, front[0], front[1], t, w=1.05, h0=1.05, h1=2.75)
    # ---- dependency fenestration (front rhythm, inferred counts) ----
    for (x0, x1, yf, n) in [(-33.0, -21.2, -8.0, 5), (-21.2, -9.5, -5.8, 5),
                            (12.3, 26.8, -6.3, 6), (26.8, 37.3, -10.8, 4)]:
        a, b = [x0, yf], [x1, yf]
        for i in range(n):
            win(B, a, b, (i+0.5)/n, w=0.95, h0=1.15, h1=2.85, shutters=(n == 5))
        B.door(a, b, 0.5, w=1.05, h0=0.05, h1=2.45, transom=False) if n != 5 else None
    # dependency gable attic windows + small chimneys
    win(B, [-33.0, 8.0], [-33.0, -8.0], 0.5, w=0.6, h0=4.7, h1=5.7)
    win(B, [37.3, -10.8], [37.3, 5.8], 0.5, w=0.6, h0=4.7, h1=5.7)
    B.chimney(-27.0, 0.0, 5.2, 7.0, w=0.85, mat="accent")
    B.chimney(32.0, -2.5, 5.2, 7.0, w=0.85, mat="accent")
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Administration Building", GERS, B,
                wall=[0.74, 0.70, 0.62, 1], roof=[0.45, 0.36, 0.30, 1],
                accent=[0.18, 0.22, 0.20, 1], eave=EAVE, total=13.6,
                note="Manual model from nomination description + Photos p.1; two-story "
                     "cast-concrete Colonial Revival main block, clay-tile gable roof "
                     "(photo overrides text parapet wording), louvered cupola+finial, "
                     "seven shuttered upper windows, full-width porch, lower flanking "
                     "dependencies filling 70.9m complex footprint. Eave 7.0/ridge "
                     "10.3/finial 13.6m photo proportion; ML 5.02m rejected.",
                texture="ashlar")

if __name__ == "__main__":
    main()
