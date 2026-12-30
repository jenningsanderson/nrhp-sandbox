#!/usr/bin/env python3
"""MANUAL bespoke: Hall Bungalow (100007197), 500 Lower Valley Rd, Boulder.
NPS Text/Photos PDFs returned 1965-byte PNG placeholder (not digitized,
2021 listing) - labeled gap. Evidence: Historic Montana sign text (1916-17
ten-room log bungalow, Craftsman low-pitched roof/wide eaves/symmetrical
facade with recessed front porch, Rustic log+stone, 17-ft ceilings, double
river-rock fireplace) + nomination south-elevation photo on Historic
Montana (viewed: dark horizontal logs, white chinking, white foundation,
projecting gabled end pavilions with paired 6-pane windows + flower boxes,
recessed center porch on log posts, white center door flanked by paired
windows, wood-shingle low gable roof, stone chimneys at both ends+center).
Principal facade SOUTH per photo caption 'South elevation, view to north'.
FOOTPRINT: ML polygon 19.0x21.7m U opening north (wings extend north,
rear recess); south edge straight because porch roof fills recess in
aerial outline - interpreted, flagged. Model keeps wing extents, recesses
porch between south pavilions. Eave 3.4, ridge 5.05 by photo proportion (iter1 roof too steep, lowered)
(17-ft ceiling); Overture ML height 3.50 is eave-like, manifest total 6.7
close. East wing extends farther north than west per footprint.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'011fe79d-1edc-457e-a769-bbbc407a0521','version':4,
  'outline':[[-111.9730571,46.1471374],[-111.9731402,46.1471379],[-111.9731424,46.1469639],[-111.9728983,46.1469625],[-111.9728959,46.1471588],[-111.9729817,46.1471593],[-111.9729826,46.147085],[-111.9730577,46.1470854],[-111.9730571,46.1471374]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100007197", "011fe79d-1edc-457e-a769-bbbc407a0521"
EAVE, RIDGE = 3.4, 5.05

def log_wall(B, seg, h=EAVE):
    B.wall(seg[0], seg[1], h, "wall")
    B.strip(seg[0], seg[1], 0, 0.42, "trim", 0.05)          # white foundation
    y = 0.72
    while y < h - 0.15:                                      # white chinking lines
        B.strip(seg[0], seg[1], y, y + 0.07, "trim", 0.025)
        y += 0.46

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # wings (south pavilions extend north), center block recessed at south
    W = (-9.6, -3.4, -9.5, 9.8)    # x0,x1,y0,y1 west wing
    E = (2.6, 9.1, -9.5, 12.1)     # east wing (longer north, per footprint)
    C = (-3.4, 2.6, -6.7, 4.0)     # center block, south wall recessed 2.8m
    for (x0, x1, y0, y1) in (W, E, C):
        for seg in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                    ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            log_wall(B, seg)
    # roofs: end wings gable ridge N-S (gables face south, photo), center
    # gable ridge E-W with wide eaves; porch shed roof filling south recess
    B.gable(W[0], W[1], W[2], W[3], EAVE, RIDGE + 0.25, axis="y", over=0.6)
    B.gable(E[0], E[1], E[2], E[3], EAVE, RIDGE + 0.25, axis="y", over=0.6)
    B.gable(C[0] - 0.6, C[1] + 0.6, C[2], C[3], EAVE, RIDGE - 0.2, axis="x", over=0.55)
    # recessed porch: deck, log posts, low shed roof to pavilion fronts
    B.box("roof", C[0], C[1], -9.5, C[2], 0.18, 0.42)
    for cx in (-3.15, -1.05, 1.05, 2.35):
        B.column(cx, -9.25, 0.42, 2.92, r=0.14, mat="accent", square=True)
    B.roof_quad("roof", ([C[0] - 0.3, -9.85], 2.98), ([C[1] + 0.3, -9.85], 2.98),
                ([C[1] + 0.3, C[2] + 0.4], 3.55), ([C[0] - 0.3, C[2] + 0.4], 3.55))
    B.strip([C[0] - 0.3, -9.85], [C[1] + 0.3, -9.85], 2.84, 3.0, "trim", 0.03)
    # south pavilion fronts: paired windows + flower boxes (photo)
    for (x0, x1) in ((W[0], W[1]), (E[0], E[1])):
        seg = ([x0, -9.5], [x1, -9.5])
        B.rect(seg[0], seg[1], 0.5, 2.15, 1.45, 2.85, mullions=1)
        B.box("trim", (x0 + x1) / 2 - 1.25, (x0 + x1) / 2 + 1.25, -9.85, -9.55, 1.08, 1.38)
        B.disc(seg[0], seg[1], 0.5, 0.34, 4.55, mat="accent", ring=True)  # gable vent
    # center south wall: white door + paired windows each side (photo)
    seg = ([C[0], C[2]], [C[1], C[2]])
    def atc(x): return (x - C[0]) / (C[1] - C[0])
    B.rect(seg[0], seg[1], atc(-0.4), 1.0, 0.42, 2.55, mat="trim", mullions=0)
    for x in (-2.45, 1.65):
        B.rect(seg[0], seg[1], atc(x), 1.55, 1.35, 2.7, mullions=1)
    B.steps([C[0], -9.5], [C[1], -9.5], atc(-0.4), w=1.8, top=0.42, n=2)
    # stone chimneys: both wing ridges + center (photo: 3 stacks)
    for cx, cy in [(-6.5, -5.5), (5.85, -5.5), (-0.4, 0.5)]:
        B.box("trim", cx - 0.45, cx + 0.45, cy - 0.45, cy + 0.45, 4.0, 5.75)
        B.box("accent", cx - 0.55, cx + 0.55, cy - 0.55, cy + 0.55, 5.65, 5.82)
    # side/rear windows (unseen elevations inferred, regular log-bungalow rhythm)
    for (x0, x1, y0, y1) in (W, E):
        outer = ([x0, y1], [x0, y0]) if x0 < 0 else ([x1, y0], [x1, y1])
        for t in (0.22, 0.45, 0.68, 0.88):
            B.rect(outer[0], outer[1], t, 1.25, 1.4, 2.75, mullions=1)
        rear = ([x1, y1], [x0, y1])
        B.rect(rear[0], rear[1], 0.5, 1.4, 1.4, 2.75, mullions=1)
    rear_c = ([C[1], C[3]], [C[0], C[3]])
    B.door(rear_c[0], rear_c[1], 0.5, w=1.0, h0=0.35, h1=2.5, transom=False)
    for t in (0.18, 0.82):
        B.rect(rear_c[0], rear_c[1], t, 1.25, 1.4, 2.75, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hall Bungalow", GERS, B,
        [0.30, 0.20, 0.13, 1], [0.42, 0.36, 0.30, 1], [0.16, 0.20, 0.22, 1],
        EAVE, 5.82,
        "Manual bespoke. NPS PDFs not digitized (placeholder); Historic Montana sign text + nomination south photo viewed. Dark log walls/white chinking, gabled end pavilions, recessed center porch on log posts, paired windows/flower boxes, 3 stone chimneys, wide eaves. Eave 3.4/ridge 5.05/chimney 5.82 by photo+17ft ceiling. ML footprint U/recess interpreted as porch-roof outline (flagged). No generator, no photo textures.",
        texture="clapboard")
