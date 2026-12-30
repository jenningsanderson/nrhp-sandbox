#!/usr/bin/env python3
"""MANUAL bespoke model: US Post Office--Miles City Main (86000686), 1916.
Read Section 7 (.cache-nrhp-text/86000686.txt) and viewed Photos PDF
pp.1 (front W + S side + addition, view NE), 3 (front straight, view E),
5 (front + N side, view SE). NOT generic generator; no photo textures.
Evidence: 2-story Second Renaissance Revival, light buff brick, Indiana
limestone detailing, flat built-up roof, symmetrical 5-bay west front:
tall emphasized 1st story, paired flat brick pilasters with limestone
capitals on limestone belt course dividing round-arched bays, limestone
fascia over arches; entry center (double glass doors, decorative transom
panel, 5-light transom, fanlight, gauged arch, limestone springers,
carved keystone), flanking windows same size 9/9 sash + 3/3 sidelights,
identical fanlights, limestone sills, diamond brick panel below sill to
belt; low 2nd story: 5 sets paired 1/1 windows aligned over bays resting
on fascia, raised brick panels between, limestone entablature, block
modillions under molded projecting cornice, balustraded parapet
(limestone balusters, brick pedestals, limestone rails/coping); end
facades identical 4 bays same motif, belts/fascia/entablature/parapet
continued; 1967 rear addition 1-story buff brick aligned with raised
1st story, concrete belt/base/cornice aligned with fascia, south wall
3 windows 15/15, vestibule at junction (double paneled doors west,
18-light transom, south 15/15 window), north mail loading platform
brick/flat metal roof+marquee/concrete, east rear blank brick wall.
Footprint Overture/OSM near-rectangle 27.65 (front) x 22.09m rotated
~25deg (minor kink on rear edge ignored): original v=-11.03..+3.6,
addition v=+3.6..+11.03 inside footprint; vestibule projects south of
south wall per photo - FLAGGED. Height: parapet 10.0m by photo ratio vs
27.65m front; no Overture height, generic 5.0m rejected - FLAGGED.
Local: u south(-)..north(+) along front, v front/W(-)..rear/E(+)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_common import Builder, footprint, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'aca5bd77-a45d-41cc-8bfc-b007fe6356e7','version':1,
  'outline':[[-105.8497728,46.4079987],[-105.850033,46.4079134],[-105.8498774,46.4076878],[-105.8496172,46.4077731],[-105.8497332,46.4079401],[-105.8497728,46.4079987]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "86000686", "aca5bd77-a45d-41cc-8bfc-b007fe6356e7"
pts, _ = footprint(GERS); B = Builder(pts)
E = (-0.432, 0.902); N = (0.902, 0.432)   # u northward, v eastward in plan
def T(u, v): return [u*E[0]+v*N[0], u*E[1]+v*N[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=4, v=2)
def box(mat, u0, u1, v0, v1, h0, h1, top=None):
    quad(mat, [(u0,v0,h0),(u1,v0,h0),(u1,v0,h1),(u0,v0,h1)])
    quad(mat, [(u1,v1,h0),(u0,v1,h0),(u0,v1,h1),(u1,v1,h1)])
    quad(mat, [(u1,v0,h0),(u1,v1,h0),(u1,v1,h1),(u1,v0,h1)])
    quad(mat, [(u0,v1,h0),(u0,v0,h0),(u0,v0,h1),(u0,v1,h1)])
    quad(top or mat, [(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
U0, U1, V0, V1, VA = -13.82, 13.82, -11.03, 11.03, 3.6
CORNICE, PARAPET = 9.0, 10.0
class F:
    def __init__(self, a, b, ref_uv=(0, 0)):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.85, h0=6.35, h1=7.95):
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="accent", trim=True, mullions=0, ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w, (h0+h1)/2-0.03, (h0+h1)/2+0.03, "trim", 0.09, self.ref)
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def archbay(self, s, entry=False):
        B.arch(self.a, self.b, s/self.L, 2.35, 1.75, 5.65, mat="accent", trim=True, ref=self.ref, mullion=True)
        for ds in (-0.82, 0.82): self.rect(s+ds, 0.40, 1.85, 4.55, "accent", 0.095)  # sidelights
        for ds in (-0.58, 0.58): self.rect(s+ds, 0.13, 1.82, 4.95, "trim", 0.11)
        self.rect(s, 2.1, 4.52, 4.64, "trim", 0.11)          # fanlight bar
        self.rect(s, 0.26, 5.55, 5.95, "trim", 0.12)         # keystone
        self.rect(s, 1.7, 1.18, 1.68, "wall", 0.06)          # diamond brick panel below sill
        self.rect(s, 0.42, 1.30, 1.56, "trim", 0.09)
        if entry:
            self.rect(s, 2.0, 1.05, 3.45, "trim", 0.06)
            B.door(self.a, self.b, s/self.L, w=1.7, h0=1.12, h1=3.35, mat="accent", ref=self.ref)
            self.rect(s, 1.9, 3.42, 4.05, "trim", 0.10)      # decorative transom panel (lettering not modeled)
    def pilasters(self, positions):
        for s in positions:
            for ds in (-0.28, 0.28):
                self.rect(s+ds, 0.34, 1.12, 5.85, "wall", 0.13)
            self.rect(s, 1.05, 5.62, 5.92, "trim", 0.16)     # limestone capital
            self.rect(s, 1.05, 1.12, 1.42, "trim", 0.16)     # base
    def paired2(self, s):
        for ds in (-0.62, 0.62): self.win(s+ds)
def parapet(f):
    """Balustraded parapet: pedestals + baluster panels + limestone rail."""
    f.strip(CORNICE, CORNICE+0.14, "trim", 0.10)
    f.strip(PARAPET-0.16, PARAPET, "trim", 0.12)
    n = max(3, round(f.L/5.5))
    for i in range(n+1):
        s = f.L*i/n
        f.rect(min(max(s, 0.55), f.L-0.55), 1.1, CORNICE, PARAPET, "wall", 0.08)
    for i in range(n):
        s0, s1 = f.L*i/n+0.62, f.L*(i+1)/n-0.62
        k = max(4, int((s1-s0)/0.34))
        for j in range(k):
            f.rect(s0+(s1-s0)*(j+0.5)/k, 0.13, CORNICE+0.16, PARAPET-0.18, "trim", 0.06)
def build():
    box("wall", U0, U1, V0, VA, 0, CORNICE, top="roof")                 # original
    box("wall", U0, U1, VA, V1, 0, 5.95, top="roof")                    # 1967 addition to fascia line
    box("roof", U0+0.3, U1-0.3, V0+0.3, VA-0.3, CORNICE-0.18, CORNICE-0.02)
    box("roof", U0-0.08, U1+0.08, VA, V1+0.08, 5.82, 6.02)  # addition cornice/roof
    orig = [((U0,V0),(U1,V0)), ((U1,V0),(U1,VA)), ((U1,VA),(U0,VA)), ((U0,VA),(U0,V0))]
    for a, b in orig:
        f = F(a, b)
        f.strip(0, 1.12, "wall", 0.04); f.strip(0, 0.42, "trim", 0.09)   # basement + base
        f.strip(1.02, 1.22, "trim", 0.15)                                # belt course
        f.strip(5.85, 6.12, "trim", 0.17)                                # fascia over arches
        f.strip(8.18, 8.62, "wall", 0.06)                                # entablature/frieze
        f.strip(8.62, CORNICE, "trim", 0.26)                             # molded cornice
        B.dentils(f.a, f.b, 8.38, ref=f.ref, spacing=0.55)               # block modillions
        parapet(f)
        for s in [f.L*(i+0.5)/6 for i in range(6)]:                      # basement grilles
            f.rect(s, 0.9, 0.48, 0.82, "accent", 0.11)
    front = F((U0, V0), (U1, V0))                    # s from south, L=27.65, 5 bays
    bays = [2.76+i*5.53 for i in range(5)]
    for i, s in enumerate(bays):
        front.archbay(s, entry=(i == 2)); front.paired2(s)
    front.pilasters([0.55+i*5.53 for i in range(6)])
    for s in [0.55+i*5.53 for i in range(6)]:        # raised 2nd panels over pilasters
        front.rect(s, 1.5, 6.25, 8.10, "wall", 0.05)
    # end facades 4 bays (s from front on south, from rear on north for outward)
    south = F((U0, V0), (U0, VA))
    sb = [1.83+i*3.66 for i in range(4)]
    for s in sb: south.archbay(s); south.paired2(s)
    south.pilasters([0.45+i*3.66 for i in range(5)])
    north = F((U1, VA), (U1, V0))
    for s in sb: north.archbay(south.L-s); north.paired2(south.L-s)
    north.pilasters([south.L-(0.45+i*3.66) for i in range(5)])
    # rear of original above addition: paired windows (inferred, labeled)
    rear2 = F((U1, VA), (U0, VA))
    for s in bays: rear2.paired2(s)
    # addition south wall 3 windows 15/15 (s from front/junction)
    add_s = F((U0, VA), (U0, V1))
    add_s.strip(1.02, 1.22, "trim", 0.13); add_s.strip(0, 0.42, "trim", 0.09)
    for s in (2.2, 4.6, 6.7): add_s.win(s, 1.25, 2.0, 4.55)
    # vestibule at junction projecting south, doors west (toward front, -v face)
    box("wall", U0-1.35, U0, VA+0.3, VA+2.6, 0, 4.35)
    box("roof", U0-1.5, U0+0.1, VA+0.15, VA+2.75, 4.35, 4.55)
    vw = F((U0-1.35, VA+0.3), (U0, VA+0.3))
    B.door(vw.a, vw.b, 0.5, w=1.35, h0=0.35, h1=2.85, mat="accent", ref=vw.ref, transom_h=0.55)
    vs = F((U0-1.35, VA+2.6), (U0-1.35, VA+0.3))
    vs.win(1.15, 1.15, 1.55, 4.0)
    # north loading platform + marquee; east rear blank
    box("wall", U1, U1+1.6, 5.2, 10.4, 0, 2.35)
    box("roof", U1-0.1, U1+2.0, 4.9, 10.7, 3.45, 3.65)
    east = F((U0, V1), (U1, V1))
    east.strip(1.02, 1.22, "trim", 0.13); east.strip(0, 0.42, "trim", 0.09)
    return B
def main():
    model = {"slug": REF, "name": "US Post Office--Miles City Main", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.78, 0.68, 0.52, 1], "roofColor": [0.42, 0.40, 0.38, 1], "accentColor": [0.22, 0.27, 0.31, 1],
             "eaveHeightM": CORNICE, "totalHeightM": PARAPET,
             "heightNote": "Manual model from nomination Section 7 + Photos pp.1,3,5 viewed; balustraded parapet 10.0m by photo ratio vs 27.65m front (no Overture height, generic 5.0m rejected, flagged). Original+1967 rear addition inside 27.65x22.09m footprint; vestibule/loading platform project per text/photo."}
    bm.facade_texture = plain_texture("brick"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()
