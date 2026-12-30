#!/usr/bin/env python3
"""MANUAL bespoke model: Francis Rahrer House (92001786), Fromberg.

Read nomination Section 7 (.cache-nrhp-text/92001786.txt) + viewed Photos
PDF pp.1,3,5,7 (p.1 south 1988, p.3 north/west 1992, p.5 southwest/garage
1988, p.7 southeast 1936 pre-enclosure). NOT generic generator; no photo
textures. Cache-first, no NPS fetch.
Evidence: 1.5-story Craftsman (1921), faces south to School St, stone
foundation veneered concrete, 4in clapboard (white in photos), asphalt
front-gable roof low-pitched, hip-roofed bay at west end of north wall,
near-full-width front porch, gable roof on square tapered columns over
clapboard rails, enclosed 1937: 3 large fixed windows + metal storm door
south, 3 one-over-one fixed windows each east/west porch side; knee
braces, exposed rafter tails, extended-tail fascia; shed-roofed wall
dormers both east/west slopes; main entry south, wood door 3 narrow
lights; Craftsman 3-over-1 double-hung windows: triple grouping south
wall, paired in gable ends and east wall, single in dormers/bay/elsewhere.
Footprint: ML polygon x-5.44..5.64, y-10.39..10.78, east step at
y=2.72. House sculpted south of step (porch y-10.39..-8.1, main block
y-8.1..2.72): FLAGGED - ML north block y2.72..10.78 is the separate
garage (text: behind house, NW corner) merged by ML; excluded, as in
Gibson 92001785. Eave 3.4m ~ Overture ML height 3.32m; ridge 6.0m by
photo p.1 ratio (generic total 6.01m agrees).
Plan: x=east, y=north metres, footprint centroid origin.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_common import Builder, footprint, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'1b8aa29e-bd42-4c5e-8342-71101ebfc881','version':4,
  'outline':[[-108.9112183,45.3931951],[-108.911347,45.3931963],[-108.9113506,45.3930061],[-108.9112111,45.3930048],[-108.9112089,45.3931234],[-108.9112197,45.3931235],[-108.9112183,45.3931951]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "92001786", "1b8aa29e-bd42-4c5e-8342-71101ebfc881"
pts, _ = footprint(GERS)
B = Builder(pts)
EAVE, RIDGE = 3.4, 6.0
X0, X1 = -5.35, 5.55          # main block (ML width)
Y0, Y1 = -8.1, 2.72           # main block south..north (step line)
PX0, PX1, PY0 = -4.95, 5.15, -10.39   # enclosed porch, near full width

def gl(x, y, h): return [x, h, -y]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

class F:
    """Face a->b; s = metres along face from a; ref = interior point."""
    def __init__(self, a, b, ref):
        self.a, self.b, self.ref = list(a), list(b), tuple(ref)
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.9, h0=1.05, h1=2.55, mullions=0):
        # 3-over-1: dark glass, trim frame, upper sash bar
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="accent",
                 mullions=mullions, ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w, h1-0.55, h1-0.47, "trim", 0.09, self.ref)
        for dx in (-w/6, w/6):  # 3-light upper sash divisions
            B.rect(self.a, self.b, (s+dx)/self.L, 0.05, h1-0.55, h1, "trim", 0.09, self.ref)
    def rect(self, s, w, h0, h1, mat="accent", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.09):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)

def box(x0, x1, y0, y1, h1, mat="wall", h0=0.0):
    c = ((x0+x1)/2, (y0+y1)/2)
    cs = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        B.wall(list(cs[i]), list(cs[(i+1) % 4]), h1, mat, h0, 0.0, c)

def rafter_tails_eave(x, y0, y1, side):
    y = y0
    while y < y1:
        B.box_at([x + side*0.35, y], [0.75, 0.14, 0.13], EAVE-0.16, mat="accent")
        y += 0.85

def knee_brace(x, y, dx, dy):
    # diagonal brace under gable eave: small rotated box approximated by
    # two stacked offset blocks (readable at model scale)
    B.box_at([x, y], [0.12, 0.7, 0.12], EAVE+0.2, mat="trim")
    B.box_at([x+dx*0.22, y+dy*0.22], [0.42 if dx else 0.12, 0.12, 0.42 if dy else 0.12],
             EAVE+0.5, mat="trim")

def build():
    # foundation (stone veneered concrete) + main block
    box(X0-0.06, X1+0.06, Y0-0.06, Y1+0.06, 0.55, mat="roof")
    box(X0, X1, Y0, Y1, EAVE)
    # front-gable roof, ridge N-S at x=0.1, wide eaves
    quad("roof", [(X0-0.65, Y0-0.55, EAVE), (0.1, Y0-0.55, RIDGE),
                  (0.1, Y1+0.55, RIDGE), (X0-0.65, Y1+0.55, EAVE)])
    quad("roof", [(X1+0.65, Y1+0.55, EAVE), (0.1, Y1+0.55, RIDGE),
                  (0.1, Y0-0.55, RIDGE), (X1+0.65, Y0-0.55, EAVE)])
    tri("wall", [(X0, Y0, EAVE), (X1, Y0, EAVE), (0.1, Y0, RIDGE)])   # S gable
    tri("wall", [(X1, Y1, EAVE), (X0, Y1, EAVE), (0.1, Y1, RIDGE)])   # N gable
    rafter_tails_eave(X0, Y0+0.4, Y1-0.2, -1)
    rafter_tails_eave(X1, Y0+0.4, Y1-0.2, +1)
    for gx, gy in [(X0+0.25, Y0-0.3), (X1-0.25, Y0-0.3), (X0+0.25, Y1+0.3), (X1-0.25, Y1+0.3)]:
        knee_brace(gx, gy, 0, -1 if gy < 0 else 1)

    south = F((X0, Y0), (X1, Y0), (0.1, -2.7))       # s from west
    south.win(3.1); south.win(5.45); south.win(7.8)  # triple grouping (text)
    B.door([X0, Y0], [X1, Y0], 1.55/(X1-X0), w=1.0, h0=0.35, h1=2.45,
           mat="accent", ref=(0.1, -2.7), transom_h=0.0)  # entry, 3 lights below
    for dx in (-0.28, 0.0, 0.28):
        south.rect(1.55+dx, 0.16, 1.75, 2.3, "trim", 0.095)
    # paired windows in south + north gable ends (text; photo p.1)
    for s in (4.85, 6.05):
        south.win(s, w=0.62, h0=4.15, h1=5.05)
    north = F((X1, Y1), (X0, Y1), (0.1, -2.7))       # s from east
    for s in (4.85, 6.05):
        north.win(s, w=0.62, h0=4.15, h1=5.05)
    north.win(2.2); north.win(4.0)                   # north wall singles
    # hip-roofed bay, west end of north wall (text; photo p.3)
    box(-5.0, -2.9, Y1, Y1+0.85, 2.75)
    quad("roof", [(-5.25, Y1+1.1, 2.8), (-2.65, Y1+1.1, 2.8),
                  (-3.15, Y1-0.1, 3.35), (-4.75, Y1-0.1, 3.35)])
    tri("roof", [(-5.25, Y1+1.1, 2.8), (-4.75, Y1-0.1, 3.35), (-5.25, Y1-0.1, 2.8)])
    tri("roof", [(-2.65, Y1-0.1, 2.8), (-3.15, Y1-0.1, 3.35), (-2.65, Y1+1.1, 2.8)])
    bay_n = F((-2.9, Y1+0.85), (-5.0, Y1+0.85), (-3.95, Y1-1))
    bay_n.win(1.05, w=0.85)
    bay_w = F((-5.0, Y1+0.85), (-5.0, Y1), (-3.95, Y1-1))
    bay_w.win(0.43, w=0.55)

    east = F((X1, Y0), (X1, Y1), (0.1, -2.7))        # s from south
    for s in (2.0, 3.15):                            # paired set (text, p.7)
        east.win(s, w=0.8)
    east.win(6.6); east.win(9.2)
    west = F((X0, Y1), (X0, Y0), (0.1, -2.7))        # s from north
    west.win(2.4); west.win(5.6); west.win(8.6)      # p.3 rhythm

    # shed-roofed wall dormers, both slopes (text; pp.3,7): long, low
    for side, xface in [(1, X1), (-1, X0)]:
        dx0, dx1 = (3.55, X1) if side > 0 else (X0, -3.35)
        box(dx0, dx1, -3.9, 0.9, 4.45)               # dormer cheek block
        quad("roof", [(xface+side*0.4, -4.15, 4.45), (xface+side*0.4, 1.15, 4.45),
                      (1.6 if side > 0 else -1.4, 1.15, 5.25),
                      (1.6 if side > 0 else -1.4, -4.15, 5.25)])
        face = F((xface, -3.9), (xface, 0.9), (0.1, -2.7)) if side > 0 else \
               F((xface, 0.9), (xface, -3.9), (0.1, -2.7))
        face.win(1.35, w=0.8, h0=3.6, h1=4.3)       # single units (text)
        face.win(3.45, w=0.8, h0=3.6, h1=4.3)

    # enclosed front porch (1937): clapboard rails, tapered columns,
    # 3 large fixed S + storm door, 3 1/1 fixed each side (text; p.1)
    box(PX0, PX1, PY0, Y0, 0.95)                     # rail-height base
    box(PX0, PX1, PY0, Y0, 2.62, mat="wall", h0=2.45)  # header band
    quad("roof", [(PX0-0.5, PY0-0.55, 2.72), (0.1, PY0-0.55, 3.95),
                  (0.1, Y0+0.35, 3.95), (PX0-0.5, Y0+0.35, 2.72)])
    quad("roof", [(PX1+0.5, Y0+0.35, 2.72), (0.1, Y0+0.35, 3.95),
                  (0.1, PY0-0.55, 3.95), (PX1+0.5, PY0-0.55, 2.72)])
    tri("wall", [(PX0, PY0, 2.62), (PX1, PY0, 2.62), (0.1, PY0, 3.82)])
    porch = F((PX0, PY0), (PX1, PY0), (0.1, -8.8))  # s from west
    B.door([PX0, PY0], [PX1, PY0], 1.45/(PX1-PX0), w=0.95, h0=0.12, h1=2.35,
           mat="trim", ref=(0.1, -8.8))              # metal storm door
    porch.rect(1.45, 0.62, 1.15, 2.15, "accent", 0.09)
    for s in (3.6, 5.9, 8.2):                       # 3 large fixed (text)
        porch.rect(s, 1.95, 0.95, 2.45, "accent", 0.07)
        porch.rect(s, 2.05, 2.42, 2.52, "trim", 0.085)
        porch.rect(s, 0.07, 0.95, 2.45, "trim", 0.09)
    for cx in (PX0+0.18, -0.2, 2.1, PX1-0.18):             # tapered columns (squared)
        B.box_at([cx, PY0+0.12], [0.34, 1.55, 0.34], 1.72, mat="wall")
        B.box_at([cx, PY0+0.12], [0.26, 0.5, 0.26], 2.35, mat="wall")
    for side, xf in [(1, PX1), (-1, PX0)]:           # 3 1/1 fixed each side
        face = F((xf, PY0), (xf, Y0), (0.1, -8.8)) if side > 0 else \
               F((xf, Y0), (xf, PY0), (0.1, -8.8))
        for s in (0.42, 1.15, 1.88):
            face.rect(s, 0.6, 1.0, 2.42, "accent", 0.07)
    B.steps([PX0, PY0], [PX1, PY0], 1.45/(PX1-PX0), w=1.5, top=0.18,
            nsteps=2, ref=(0.1, -8.8))
    return B

def main():
    model = {"slug": REF, "name": "Rahrer, Francis, House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.92, 0.91, 0.87, 1],    # white clapboard (photos)
             "roofColor": [0.30, 0.29, 0.28, 1],    # asphalt shingle
             "accentColor": [0.16, 0.18, 0.20, 1],  # dark sash/glass
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination text+photos; eave 3.4m (~Overture ML 3.32m), ridge 6.0m by photo ratio. ML north block excluded as merged garage (flagged)."}
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
