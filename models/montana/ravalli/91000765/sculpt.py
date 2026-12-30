#!/usr/bin/env python3
"""MANUAL bespoke model: Thornton Hospital, Stevensville (91000765), 1910.
Read Section 7 + continuation (.cache-nrhp-text/91000765.txt) and viewed
Photos PDF pp.1,3 (tiny thumbnails, enlarged; p.1 NE view, p.3 NW view).
NOT generic generator; no photo textures.
Evidence: 2.5-story Classical Revival, rectangular mass 36x66ft facing
north, brick veneer on poured concrete foundation, hipped roof asphalt
shingles, veranda porch+balcony wrapping two sides (N+E per photos/text
SE-quarter enclosure) on equidistant Tuscan columns, symmetrically placed
clapboard hipped dormers with paired double-hung windows (N 1 centered,
E 2, W twin joined 1928 into one large dormer, S 1), short brick chimneys
at N side of E/W dormers (S-adjacent removed), large central brick chimney,
1-over-1 double-hung windows under brick relieving arches over concrete
sills, basement half-windows, north central doors both stories with
transoms, SE porch quarter enclosed 8-over-8 sash over clapboard, west
1-story sun porch (1928 ell, clapboard + brick SW bay), south asymmetric
windows + center 2nd fire door/steel fire escape, red textured paint with
green trim. Footprint Overture/OSM rectangle 12.0x21.1m rotated ~9deg
(text 11.0x20.1m main body): main body inset 2.1m from N/E footprint
edges for porch inside footprint; west sun porch projects beyond
footprint as photographed - FLAGGED. Height eave 7.0m (Overture ML 6.51,
photo ratio), ridge 9.9m.
Local: u west(-)..east(+), v south(-)..north(+)."""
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
 {'gersId':'3b26f958-cb3c-4698-8636-234932f44e95','version':2,
  'outline':[[-114.0924506,46.5096974],[-114.092605,46.5097141],[-114.0926486,46.5095255],[-114.0924934,46.5095088],[-114.0924506,46.5096974]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "91000765", "3b26f958-cb3c-4698-8636-234932f44e95"
pts, _ = footprint(GERS); B = Builder(pts)
E = (0.989, -0.155); N = (0.155, 0.989)
def T(u, v): return [u*E[0]+v*N[0], u*E[1]+v*N[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=4, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])
def box(mat, u0, u1, v0, v1, h0, h1):
    quad(mat, [(u0,v0,h0),(u1,v0,h0),(u1,v0,h1),(u0,v0,h1)])
    quad(mat, [(u1,v1,h0),(u0,v1,h0),(u0,v1,h1),(u1,v1,h1)])
    quad(mat, [(u1,v0,h0),(u1,v1,h0),(u1,v1,h1),(u1,v0,h1)])
    quad(mat, [(u0,v1,h0),(u0,v0,h0),(u0,v0,h1),(u0,v1,h1)])
    quad(mat, [(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
EAVE, RIDGE = 7.0, 9.9
# main body inset for N/E porch inside footprint
U0, U1, V0, V1 = -6.0, 3.9, -10.55, 8.45   # west,south at footprint; east,north walls inset
PU1, PV1 = 6.0, 10.55                       # porch outer edges (footprint)
class F:
    def __init__(self, a, b, ref_uv):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.95, h0=1.55, h1=3.45):
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="accent", trim=True, mullions=0, ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w, (h0+h1)/2-0.035, (h0+h1)/2+0.035, "trim", 0.09, self.ref)
        B.rect(self.a, self.b, s/self.L, w+0.24, h1+0.05, h1+0.22, "wall", 0.06, self.ref)  # relieving arch band
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def door(self, s, w=1.15, h0=0.95, h1=3.15): B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, mat="accent", ref=self.ref, transom_h=0.45)
def dormer(cu, cv, o, w=1.9, big=False):
    """Hipped clapboard dormer; o=outward unit in (u,v), front at (cu,cv)."""
    s = (-o[1], o[0]); d = 1.7
    def P(a, b, h): return (cu + s[0]*a + o[0]*b, cv + s[1]*a + o[1]*b, h)
    hw = w/2
    quad("trim", [P(-hw,0,6.55), P(hw,0,6.55), P(hw,0,8.35), P(-hw,0,8.35)])          # clapboard front (trim mat)
    quad("trim", [P(hw,0,6.55), P(hw,-d,7.6), P(hw,-d,8.35), P(hw,0,8.35)])
    quad("trim", [P(-hw,-d,7.6), P(-hw,0,6.55), P(-hw,0,8.35), P(-hw,-d,8.35)])
    # hipped cap
    quad("roof", [P(-hw-0.18,0.18,8.35), P(hw+0.18,0.18,8.35), P(hw*0.45,-d,9.15), P(-hw*0.45,-d,9.15)])
    tri("roof", [P(hw+0.18,0.18,8.35), P(hw+0.18,-d,8.35), P(hw*0.45,-d,9.15)])
    tri("roof", [P(-hw-0.18,-d,8.35), P(-hw-0.18,0.18,8.35), P(-hw*0.45,-d,9.15)])
    # paired windows on front
    for a in (-w*0.24, w*0.24):
        quad("accent", [P(a-0.30,0.04,6.85), P(a+0.30,0.04,6.85), P(a+0.30,0.04,8.05), P(a-0.30,0.04,8.05)])
        quad("trim", [P(a-0.30,0.06,7.42), P(a+0.30,0.06,7.42), P(a+0.30,0.06,7.50), P(a-0.30,0.06,7.50)])
    if big:  # 1928 joined west dormer: central window too
        quad("accent", [P(-0.30,0.04,6.85), P(0.30,0.04,6.85), P(0.30,0.04,8.05), P(-0.30,0.04,8.05)])
def build():
    # main walls + concrete foundation band
    for a, b in [((U0,V1),(U1,V1)), ((U1,V1),(U1,V0)), ((U1,V0),(U0,V0)), ((U0,V0),(U0,V1))]:
        B.wall(T(*a), T(*b), EAVE, "wall", 0, 0, T(-1, -1))
        B.strip(T(*a), T(*b), 0, 0.85, "roof", 0.05, T(-1, -1))
    # hipped roof over main body, ridge along v
    ru = (U0+U1)/2
    quad("roof", [(U1+0.3,V0-0.3,EAVE),(U1+0.3,V1+0.3,EAVE),(ru,V1-3.4,RIDGE),(ru,V0+3.4,RIDGE)])
    quad("roof", [(U0-0.3,V1+0.3,EAVE),(U0-0.3,V0-0.3,EAVE),(ru,V0+3.4,RIDGE),(ru,V1-3.4,RIDGE)])
    tri("roof", [(U0-0.3,V1+0.3,EAVE),(U1+0.3,V1+0.3,EAVE),(ru,V1-3.4,RIDGE)])
    tri("roof", [(U1+0.3,V0-0.3,EAVE),(U0-0.3,V0-0.3,EAVE),(ru,V0+3.4,RIDGE)])
    # eave cornice band
    for a, b, r in [((U0,V1),(U1,V1),(0,0)), ((U1,V1),(U1,V0),(0,0)), ((U1,V0),(U0,V0),(0,0)), ((U0,V0),(U0,V1),(0,0))]:
        F(a, b, r).strip(EAVE-0.28, EAVE, "trim", 0.16)
    # dormers: N centered over door, E two, W one large joined, S one
    dormer(-1.05, V1+0.55, (0, 1))
    dormer(U1+0.55, 4.6, (1, 0)); dormer(U1+0.55, -4.6, (1, 0))
    dormer(U0-0.55, 0.6, (-1, 0), w=3.4, big=True)
    dormer(-1.05, V0-0.55, (0, -1))
    # chimneys: central large + short at N side of E dormers / W dormer
    box("wall", ru-0.45, ru+0.45, -0.45, 0.45, RIDGE-0.6, 10.45)
    box("trim", ru-0.55, ru+0.55, -0.55, 0.55, 10.32, 10.45)
    for (cu, cv) in [(U1-0.35, 6.15), (U1-0.35, -3.05), (U0+0.35, 2.95)]:
        box("wall", cu-0.30, cu+0.30, cv-0.30, cv+0.30, 7.9, 9.05)
    # --- veranda porch N+E: floor, balcony floor, Tuscan columns, railings
    box("roof", U0, PU1, V1, PV1, 0.55, 0.95)          # north porch floor
    box("roof", U1, PU1, V0, PV1, 0.55, 0.95)          # east porch floor
    box("trim", U0, PU1, V1, PV1, 3.62, 3.85)          # north balcony floor
    box("trim", U1, PU1, V0, PV1, 3.62, 3.85)          # east balcony floor
    cols_n = [U0+0.35+i*1.95 for i in range(7)]
    for u in cols_n:
        B.column(T(u, PV1-0.35), 0.14, 0.95, 3.62, mat="trim")
        B.column(T(u, PV1-0.35), 0.09, 3.85, 4.75, mat="trim")   # balcony posts
    for i in range(11):
        v = V0+0.4+i*1.95
        if v > PV1-0.3: break
        B.column(T(PU1-0.35, v), 0.14, 0.95, 3.62, mat="trim")
        B.column(T(PU1-0.35, v), 0.09, 3.85, 4.75, mat="trim")
    # railings: balcony 2x4 wood (trim) + main porch iron (accent thin)
    for a, b, r in [((U0,PV1-0.35),(PU1,PV1-0.35),(0,0)), ((PU1-0.35,V0),(PU1-0.35,PV1),(0,0))]:
        f = F(a, b, r); f.strip(4.62, 4.78, "trim", 0.02); f.strip(4.15, 4.25, "trim", 0.02)
        f.strip(1.78, 1.88, "accent", 0.02)
    # SE quarter east porch enclosed: clapboard + 8/8 sash (south end of east porch)
    box("trim", PU1-0.18, PU1, V0, V0+5.2, 0.95, 3.62)
    fe = F((PU1, V0), (PU1, V0+5.2), (0, 0))
    for s in (1.1, 2.6, 4.1): fe.win(s, 1.15, 1.75, 3.25)
    # entry stairs north (from east, per text) + ramp east simplified as steps
    B.steps(T(U0, PV1), T(PU1, PV1), 0.52, w=2.2, top=0.95, nsteps=4, ref=T(0, 0))
    # --- fenestration
    north = F((U0, V1), (U1, V1), (0, 0))   # s from west, L=9.9, door s=4.95
    north.door(4.95); north.door(4.95, h0=3.85, h1=6.05)
    for s in (2.3, 7.6):
        north.win(s); north.win(s, h0=4.35, h1=6.25)
    for s in (2.3, 4.95, 7.6): north.win(s, 0.9, 0.18, 0.78)
    east = F((U1, V0), (U1, V1), (0, 0))    # s from south, L=19
    for s in (2.6, 6.2, 9.8, 13.4, 17.0):
        east.win(s); east.win(s, h0=4.35, h1=6.25)
    west = F((U0, V1), (U0, V0), (0, 0))    # s from north, L=19; six irregular 2nd
    for s in (2.2, 5.0, 7.4, 10.6, 13.8, 16.9): west.win(s, h0=4.35, h1=6.25)
    for s in (2.6, 16.9): west.win(s)
    south = F((U1, V0), (U0, V0), (0, 0))   # s from east; asymmetric singles/pairs
    for s in (1.8, 3.1, 7.9, 9.0):
        south.win(s); south.win(s, h0=4.35, h1=6.25)
    south.door(4.95, w=0.95, h0=3.85, h1=6.0)   # center fire door
    for s in (2.4, 4.95, 7.5): south.win(s, 0.9, 0.18, 0.78)
    # steel fire escape south: landing + diagonal stair
    box("accent", -2.1, 0.0, V0-1.0, V0, 3.68, 3.82)
    quad("accent", [(-0.1,V0-0.9,3.75),(2.6,V0-0.9,0.15),(2.6,V0-0.15,0.15),(-0.1,V0-0.15,3.75)])
    # --- west sun porch (projects beyond footprint, flagged): clapboard ell
    box("trim", U0-2.0, U0, -6.2, 2.2, 0, 3.15)
    box("wall", U0-2.0, U0, -8.6, -6.2, 0, 3.15)      # brick SW bay
    quad("roof", [(U0-2.25,-8.85,3.15),(U0+0.1,-8.85,3.15),(U0+0.1,2.45,3.55),(U0-2.25,2.45,3.55)])
    fw = F((U0-2.0, 2.2), (U0-2.0, -8.6), (0, 0))     # s from north
    fw.win(3.1, 1.15, 1.25, 2.75); fw.win(4.45, 1.15, 1.25, 2.75); fw.win(6.6, 0.95, 1.25, 2.75)   # central pair + single south end
    fw.win(9.6, 0.55, 2.15, 2.75); fw.win(10.35, 0.55, 0.55, 1.35) # brick bay small windows
    fs = F((U0-2.0, -8.6), (U0, -8.6), (0, 0)); fs.win(1.0, 0.55, 2.15, 2.75)
    return B
def main():
    model = {"slug": REF, "name": "Thornton Hospital", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.55, 0.24, 0.18, 1], "roofColor": [0.30, 0.29, 0.28, 1], "accentColor": [0.16, 0.28, 0.22, 1],
             "eaveHeightM": EAVE, "totalHeightM": 10.45,
             "heightNote": "Manual model from nomination Section 7 + Photos pp.1,3 viewed (thumbnails enlarged); eave 7.0m photo ratio (Overture ML 6.51m), ridge 9.9m, central chimney 10.45m. Main body inset for N/E veranda inside 12.0x21.1m footprint; west sun porch projects beyond footprint as photographed - flagged."}
    bm.facade_texture = plain_texture("brick"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()
