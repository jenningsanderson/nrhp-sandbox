#!/usr/bin/env python3
"""MANUAL bespoke model: Ferguson House (94000883), Kalispell.

Read nomination Section 7 (.cache-nrhp-text/94000883.txt) + viewed Photos
PDF pp.1,3,5,7,9. NOT the generic generator; no photo textures.
Evidence: ca.1894 four-square one-story cottage, pedimented full-width
front porch, projecting central entry under porch, turned porch supports,
sun-ray porch pediment, decorative wood shinglework + arched window in
front gable end, metal roof, clapboard siding, small random native-rock
basement, rear gabled wing, 1/1 wood double-hung windows, front door with
sidelights+transom; side-gabled vertical-board shed at rear of lot (p.9,
excluded - separate resource). Photos: porch hip/shed roof with central
pediment gablet, lattice porch skirt, centre steps, wide front windows
flanking entry bay; one side triple+single windows (p.3), other side
single windows + lower rear wing with small awning window (p.7); rear
gable, small window, rear door under small shed porch, stone foundation
(p.5); small chimney near main ridge.
Footprint: OSM polygon (provisional/low-confidence match) rotated ~13deg,
15.05x11.40m with NW notch - larger than the cottage in photos (front
~10m by proportion). FLAGGED mismatch: massing is hand-zoned to photo
proportions inside the footprint frame (front = ENE edge, depth WNW,
rear wing offset to south lobe, notch = north rear recess); footprint
excess is not filled. Heights by photo ratio (Overture ML 5.13m is
between eave and ridge).
Local frame: s along front (NNE+), d depth into lot (WNW+), origin at
front-edge midpoint of footprint.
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
 {'gersId':'b7fa7ad3-3b42-4562-8e54-15cd0a363b11','version':2,
  'outline':[[-114.3154185,48.1876319],[-114.3155002,48.1876189],[-114.3154642,48.1875183],[-114.3152669,48.1875498],[-114.3153028,48.1876501],[-114.3153693,48.1876395],[-114.3153558,48.1876019],[-114.315405,48.1875941],[-114.3154185,48.1876319]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "94000883", "b7fa7ad3-3b42-4562-8e54-15cd0a363b11"
S = (-0.234, 0.972)          # along front, NNE
D = (-0.972, -0.234)         # depth, WNW
O = (7.30, 2.10)             # front-edge midpoint (footprint pts 3-4)
def T(s, d): return [O[0] + S[0]*s + D[0]*d, O[1] + S[1]*s + D[1]*d]
def gl(s, d, h):
    p = T(s, d); return [p[0], h, -p[1]]

pts, _ = footprint(GERS)
B = Builder(pts)

class F:
    def __init__(self, a, b, ref_sd):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_sd))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w, h0, h1, mullions=0):
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="accent",
                 mullions=mullions, ref=self.ref)
    def door(self, s, w=1.05, h0=0.45, h1=2.6, transom_h=0.0):
        B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, mat="accent",
               ref=self.ref, transom_h=transom_h)
    def rect(self, s, w, h0, h1, mat="trim", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.09):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def arch(self, s, w, h0, h1):
        B.arch(self.a, self.b, s/self.L, w, h0, h1, mat="accent", ref=self.ref)
    def poly(self, s, w, outline, mat="wall", off=0.06):
        B.poly_on_face(self.a, self.b, s/self.L, w, outline, mat, off, self.ref)
    def disc(self, s, diam, hc, mat="accent"):
        B.disc(self.a, self.b, s/self.L, diam, hc, mat, 0.10, 14, self.ref)
    def steps(self, s, w=2.0, top=0.45):
        B.steps(self.a, self.b, s/self.L, w=w, top=top, nsteps=3, ref=self.ref)

def box(s0, s1, d0, d1, h1, mat="wall", h0=0.0):
    c = ((s0+s1)/2, (d0+d1)/2)
    corners = [(s0, d0), (s1, d0), (s1, d1), (s0, d1)]
    for i in range(4):
        a, b = corners[i], corners[(i+1) % 4]
        B.wall(T(*a), T(*b), h1, mat, h0, 0.0, tuple(T(*c)))

def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

def gable_d(s0, s1, d0, d1, eave, ridge, over=0.38):
    """Ridge along d at s-mid; gable triangles at d ends."""
    sm = (s0+s1)/2
    quad("roof", [(s0-over, d0-over, eave), (sm, d0-over, ridge), (sm, d1+over, ridge), (s0-over, d1+over, eave)])
    quad("roof", [(s1+over, d1+over, eave), (sm, d1+over, ridge), (sm, d0-over, ridge), (s1+over, d0-over, eave)])
    tri("wall", [(s0, d0, eave), (s1, d0, eave), (sm, d0, ridge)])
    tri("wall", [(s1, d1, eave), (s0, d1, eave), (sm, d1, ridge)])

def build():
    # --- main block + stone foundation ---
    box(-5.0, 5.0, 1.9, 10.2, 0.5, mat="roof")          # native-rock basement
    box(-5.0, 5.0, 1.9, 10.2, 3.6, h0=0.5)
    gable_d(-5.0, 5.0, 1.9, 10.2, 3.6, 6.3)             # front gable, metal roof
    front = F((-5.0, 1.9), (5.0, 1.9), (0, 6.0))        # s from south corner
    front.arch(5.0, 0.85, 4.25, 5.55)                   # arched gable window
    for ds in (-2.6, -1.3, 1.3, 2.6):                   # shinglework banding hint
        front.rect(5.0+ds, 0.14, 3.7, 4.55, "trim", 0.05)
    front.win(1.9, 1.7, 1.05, 2.75)                     # wide front windows
    front.win(8.1, 1.7, 1.05, 2.75)
    # projecting central entry bay
    box(-1.15, 1.15, 1.5, 1.95, 3.15)
    entry = F((-1.15, 1.5), (1.15, 1.5), (0, 6.0))
    entry.door(1.15, w=1.0, h0=0.5, h1=2.65, transom_h=0.35)
    entry.win(0.38, 0.34, 0.75, 2.65)
    entry.win(1.92, 0.34, 0.75, 2.65)
    # sides: north triple+single (p.3), south singles (p.7)
    north = F((5.0, 1.9), (5.0, 10.2), (0, 6.0))        # s = depth from front
    for dd in (2.2, 3.15, 4.1):
        north.win(dd, 0.8, 1.15, 2.75)
    north.win(6.6, 0.95, 1.15, 2.75)
    south = F((-5.0, 10.2), (-5.0, 1.9), (0, 6.0))
    south.win(2.2, 0.95, 1.15, 2.75)
    south.win(5.6, 0.95, 1.15, 2.75)
    # chimney near ridge (p.3/p.7)
    yaw = math.atan2(-S[1], S[0])
    B.box_at(T(0.2, 6.4), [0.6, 1.3, 0.6], 6.45, mat="roof", yaw=yaw)
    B.box_at(T(0.2, 6.4), [0.76, 0.13, 0.76], 7.12, mat="trim", yaw=yaw)

    # --- rear gabled wing, offset south (footprint south lobe) ---
    box(-4.6, 0.2, 10.2, 14.6, 0.5, mat="roof")
    box(-4.6, 0.2, 10.2, 14.6, 3.0, h0=0.5)
    gable_d(-4.6, 0.2, 10.2, 14.6, 3.0, 4.9)
    rear = F((-4.6, 14.6), (0.2, 14.6), (-2.2, 12.4))
    rear.win(1.1, 0.85, 1.5, 2.6)                       # small rear window (p.5)
    rear.door(3.7, w=0.95, h0=0.45, h1=2.5)             # rear door
    quad("roof", [(-1.6, 14.55, 2.85), (0.25, 14.55, 2.85), (0.25, 15.45, 2.55), (-1.6, 15.45, 2.55)])
    for s in (-1.45, 0.1):
        B.column(T(s, 15.3), 0.07, 0.45, 2.58, mat="trim", seg=10)
    wing_s = F((-4.6, 14.6), (-4.6, 10.2), (-2.2, 12.4))
    wing_s.win(2.0, 0.8, 1.35, 2.5)                     # awning window (p.7)
    wing_s.rect(2.0, 1.05, 2.62, 2.72, "roof", 0.30)
    wing_n = F((0.2, 10.2), (0.2, 14.6), (-2.2, 12.4))
    wing_n.win(2.2, 0.9, 1.2, 2.6)

    # --- full-width front porch ---
    box(-5.0, 5.0, 0.0, 1.9, 0.48, mat="roof")        # lattice skirt block
    porch_front = F((-5.0, 0.0), (5.0, 0.0), (0, 6.0))
    for i in range(17):                                 # lattice verticals
        porch_front.rect(0.35+i*0.58, 0.09, 0.04, 0.46, "trim", 0.06)
    porch_front.steps(5.0, w=2.1, top=0.48)
    for s in (-4.82, -1.72, 1.72, 4.82):                # turned supports
        B.column(T(s, 0.28), 0.095, 0.48, 2.82, mat="trim", seg=12)
        B.box_at(T(s, 0.28), [0.3, 0.16, 0.3], 2.72, mat="trim", yaw=yaw)
        B.box_at(T(s, 0.28), [0.3, 0.16, 0.3], 0.62, mat="trim", yaw=yaw)
    porch_front.strip(2.62, 2.88, "trim", 0.30)         # frieze
    # porch hip/shed roof + central pediment gablet with sun-ray
    quad("roof", [(-5.35, -0.25, 2.88), (5.35, -0.25, 2.88), (5.35, 2.1, 3.42), (-5.35, 2.1, 3.42)])
    quad("roof", [(-5.35, -0.25, 2.88), (-5.35, 2.1, 3.42), (-5.0, 2.1, 3.42), (-5.0, -0.1, 2.95)])
    quad("roof", [(5.35, 2.1, 3.42), (5.35, -0.25, 2.88), (5.0, -0.1, 2.95), (5.0, 2.1, 3.42)])
    ped = F((-1.95, -0.18), (1.95, -0.18), (0, 6.0))
    ped.poly(1.95, 3.9, [(-0.5, 2.88), (0.5, 2.88), (0.0, 4.02)], "wall", 0.10)
    ped.poly(1.95, 3.3, [(-0.5, 2.98), (0.5, 2.98), (0.0, 3.68)], "trim", 0.14)
    ped.disc(1.95, 0.42, 3.22)                          # sun-ray centre
    for ang in (-55, -28, 0, 28, 55):                   # sun rays
        a = math.radians(ang)
        ped.poly(1.95, 2.6, [(0.0, 3.22), (0.42*math.sin(a)-0.035, 3.22+0.42*math.cos(a)),
                             (0.42*math.sin(a)+0.035, 3.22+0.42*math.cos(a))], "accent", 0.16)
    quad("roof", [(-1.95, -0.28, 2.95), (0.0, -0.28, 3.88), (0.0, 1.9, 3.55), (-1.95, 1.9, 3.30)])
    quad("roof", [(0.0, -0.28, 3.88), (1.95, -0.28, 2.95), (1.95, 1.9, 3.30), (0.0, 1.9, 3.55)])
    return B

def main():
    model = {"slug": REF, "name": "Ferguson House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.75, 0.71, 0.65, 1],   # clapboard, grey-tan (photos)
             "roofColor": [0.56, 0.57, 0.58, 1],   # metal roof (text)
             "accentColor": [0.17, 0.21, 0.25, 1], # glass / skirt shadow
             "eaveHeightM": 3.6, "totalHeightM": 6.3,
             "heightNote": "Manual model from nomination text+photos; eave 3.6m, ridge 6.3m by photo front-width ratio (Overture ML 5.13m between), chimney 7.15m. Footprint provisional/oversize, flagged."}
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
