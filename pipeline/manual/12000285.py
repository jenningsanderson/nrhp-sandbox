#!/usr/bin/env python3
"""MANUAL bespoke model: Unemployment Compensation Commission Building
(12000285), Helena, completed 1961, 1974 west wing. TEXT-ONLY: no Photos
PDF in cache (.cache-nrhp-photos/12000285.pdf absent; photo synthesis
render missing) - sculpted from Section 7 narrative only, labeled as such.
Cache-first, no NPS fetch attempted for missing photo per batch rules
(text cache present). NOT generic generator; no photo textures.
Evidence: 5-story L-shaped modern curtain-wall building facing Capitol
(north Lockey Ave, east Roberts St), originally rectangular, 1974 westerly
wing distinguishable/compatible; concrete panels/aggregate, corrugated
aluminum panels + vertical louvers, flat built-up roof, concrete
foundation; north+east primary, south+west secondary; site rises west
(upper 4 floors revealed) and south (parking at ~2nd floor) - grade not
modeled, flat datum; heavy cornice projects above original curtain wall;
vertical circulation tower anchors east end, rises ~1 story above central
curtain wall, solid east face but for continuous vertical ribbon of fixed
lights near northern edge, building name in large letters on tower north
wall (lettering not modeled); north ground central recessed, short ribbon
windows a few feet above grade; window units typically 10 lights (8 fixed
+ 2 awning), aluminum frames; 1974 wing north: entry double full-height
glass doors + sidelights, 4 tall transoms meeting 2nd-floor ribbon,
vertical corrugated panels separate 3 ribbon bays/floor, wide solid
aggregate band between floors, central fixed + flanking casements,
aluminum corner panel far west, heavy projecting cornice; west elevation
3 long bays north + short bay south, wide solid pilaster, south projection
4 floors 1 bay, ribbon 3-over-3, ground covered entry solid/transparent
panels corrugated metal roof + original projecting flat overhang aluminum
fascia; south: solid aggregate end walls (west wing + projecting bay),
original curtain wall repeats north enframed in concrete but vertical
aluminum louvers (zigzag profile) cover each floor, upper 4 floors over
recessed mostly-solid concrete ground floor with hopper/louvered openings,
east side of projecting wing ribbon 4 lights/floor, solid wall wraps
above roofline with cornice extension + metal coping.
Footprint Overture/OSM L 52.0x28.4m axis-aligned matches text L (original
east block + 1974 west wing projecting south); name Walt Sullivan Bldg.
Height: cornice 17.9m (5 stories), tower 20.6m (+~1 story text);
Overture ML 11.88m rejected vs 5-story text - FLAGGED. Provisional match.
Local: u=x east, v=y north (plan coords directly)."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_common import Builder, footprint, ROOT
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "12000285", "a13e1528-10d5-4d05-9ab1-c73e9154f919"
pts, _ = footprint(GERS); B = Builder(pts)
def T(u, v): return [u, v]
def gl(u, v, h): return [u, h, -v]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=6, v=2)
def box(mat, u0, u1, v0, v1, h0, h1, top=None):
    quad(mat, [(u0,v0,h0),(u1,v0,h0),(u1,v0,h1),(u0,v0,h1)])
    quad(mat, [(u1,v1,h0),(u0,v1,h0),(u0,v1,h1),(u1,v1,h1)])
    quad(mat, [(u1,v0,h0),(u1,v1,h0),(u1,v1,h1),(u1,v0,h1)])
    quad(mat, [(u0,v1,h0),(u0,v0,h0),(u0,v0,h1),(u0,v1,h1)])
    quad(top or mat, [(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
# original east block / 1974 west wing (footprint edges)
OX0, OX1, OY0, OY1 = -8.82, 27.67, -6.72, 11.56
WX0, WX1, WY0, WY1 = -24.35, -8.82, -16.81, 8.13
CORNICE, TOWER = 17.2, 20.6
FLOORS = [3.6, 7.0, 10.4, 13.8]   # upper floor sill bands; top 17.2
class F:
    def __init__(self, a, b, ref_uv=(0, 0)):
        self.a, self.b = list(a), list(b); self.ref = tuple(ref_uv)
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def ribbon(self, s, w, h0):
        """Curtain ribbon bay: glass + aluminum mullions (10-light unit rhythm)."""
        self.rect(s, w, h0+0.55, h0+2.85, "accent", 0.07)
        n = max(3, round(w/1.15))
        for i in range(n+1):
            self.rect(s-w/2+w*i/n, 0.09, h0+0.55, h0+2.85, "trim", 0.10)
        self.rect(s, w, h0+1.05, h0+1.14, "trim", 0.10)   # awning sash rail
    def corrugated(self, s, w, h0, h1):
        self.rect(s, w, h0, h1, "roof", 0.06)
        n = max(2, int(w/0.32))
        for i in range(n):
            self.rect(s-w/2+w*(i+0.5)/n, 0.07, h0, h1, "trim", 0.09)
def curtain(f, bays, louver=False):
    """Upper 4 floors: aggregate spandrel bands + ribbon bays + corrugated piers."""
    for h0 in FLOORS:
        f.strip(h0, h0+0.55, "wall", 0.10)                 # aggregate band
        for s, w in bays:
            f.ribbon(s, w, h0)
            if louver:                                     # south vertical louvers
                n = int(w/0.55)
                for i in range(n):
                    f.rect(s-w/2+0.3+i*0.55, 0.16, h0+0.5, h0+2.9, "roof", 0.20)
    # corrugated piers between bays, full curtain height
    edges = sorted(set([round(s-w/2, 2) for s, w in bays] + [round(s+w/2, 2) for s, w in bays]))
    for e in edges[1:-1]:
        f.corrugated(e, 0.85, FLOORS[0], CORNICE)
def heavy_cornice(a, b):
    f = F(a, b); f.strip(CORNICE, CORNICE+0.7, "wall", 0.55); f.strip(CORNICE+0.7, CORNICE+0.85, "trim", 0.60)
def build():
    box("wall", OX0, OX1, OY0, OY1, 0, CORNICE, top="roof")       # original block
    box("wall", WX0, WX1, WY0, WY1, 0, CORNICE, top="roof")       # 1974 west wing (L overlap at junction)
    # tower: east end, +1 story, solid aggregate
    box("wall", 21.2, OX1, OY0+0.4, OY1, CORNICE-3.4, TOWER, top="roof")
    for a, b in [((21.2,OY1),(OX1,OY1)), ((OX1,OY1),(OX1,OY0+0.4)), ((OX1,OY0+0.4),(21.2,OY0+0.4))]:
        f = F(a, b); f.strip(TOWER-0.55, TOWER-0.1, "wall", 0.4); f.strip(TOWER-0.1, TOWER, "trim", 0.45)
    # heavy cornice: original north/south + wing north/west/south-solid
    heavy_cornice((OX0, OY1), (21.2, OY1)); heavy_cornice((OX0, OY0), (21.2, OY0))
    heavy_cornice((WX0, WY1), (WX1, WY1)); heavy_cornice((WX0, WY1), (WX0, WY0))
    heavy_cornice((WX0, WY0), (-19.03, WY0))
    # --- north original curtain (x -8.8..21.2): 6 bays
    north = F((OX0, OY1), (21.2, OY1))
    bays = [(2.6+i*4.85, 3.9) for i in range(6)]
    curtain(north, bays)
    north.strip(0, 3.6, "wall", 0.03)                              # recessed ground
    for s, w in bays[:5]: north.rect(s, w*0.8, 1.7, 2.75, "accent", 0.08)  # short ribbon, few ft above grade
    B.door(north.a, north.b, 27.6/north.L, w=2.6, h0=0.1, h1=3.1, mat="accent", ref=north.ref, transom_h=0.4)
    # tower north: name panel (blank) + narrow slot; east vertical ribbon
    tn = F((21.2, OY1), (OX1, OY1)); tn.rect(3.2, 5.2, 18.6, 19.7, "trim", 0.08)
    east = F((OX1, OY1), (OX1, OY0+0.4))                           # s from north
    east.rect(1.6, 1.15, 0.6, TOWER-1.0, "accent", 0.08)           # continuous vertical ribbon near N edge
    for i in range(12): east.rect(1.6, 1.15, 1.8+i*1.55, 1.9+i*1.55, "trim", 0.11)
    east.strip(0, 0.6, "roof", 0.06)
    # --- south original curtain with louvers, recessed solid ground
    south = F((21.2, OY0), (OX0, OY0))
    sbays = [(2.6+i*4.85, 3.9) for i in range(6)]
    curtain(south, sbays, louver=True)
    south.strip(0, 3.6, "roof", 0.02)
    for i in range(6): south.rect(2.6+i*4.85, 1.3, 2.35, 3.0, "accent", 0.08)  # hopper windows
    # --- 1974 wing north: 3 ribbon bays/floor + entry
    wn = F((WX0, WY1), (WX1, WY1))                                 # L=15.53
    curtain(wn, [(2.9, 4.3), (7.76, 4.3), (12.6, 4.3)])
    wn.strip(0, 3.6, "wall", 0.03)
    for s in (2.9, 12.6): wn.rect(s, 3.6, 1.15, 3.25, "accent", 0.08)
    B.door(wn.a, wn.b, 0.5, w=2.4, h0=0.1, h1=3.15, mat="accent", ref=wn.ref)
    for ds in (-1.85, 1.85): wn.rect(7.76+ds, 1.05, 0.1, 3.15, "accent", 0.08)  # full-height sidelights
    wn.rect(7.76, 4.6, 3.25, 4.15, "accent", 0.09)                 # 4 tall transoms
    wn.corrugated(0.45, 0.9, 0, CORNICE)                           # aluminum corner panel far west
    # --- west elevation: 3 long bays + short bay + solid pilaster
    west = F((WX0, WY1), (WX0, WY0))                               # s from north, L=24.94
    curtain(west, [(3.2, 4.6), (8.6, 4.6), (14.0, 4.6), (18.6, 2.4)])
    west.strip(0, 3.6, "wall", 0.03)
    west.rect(22.6, 3.4, 0, CORNICE, "wall", 0.22)                 # wide solid pilaster south
    for s in (3.2, 8.6, 14.0): west.rect(s, 3.8, 1.15, 3.25, "accent", 0.08)
    # covered entry SW ground: corrugated roof + original overhang above
    box("trim", WX0-1.5, WX0, -15.6, -12.4, 0, 3.0, top="roof")
    box("roof", WX0-1.85, WX0+0.1, -15.95, -12.05, 3.0, 3.22)
    box("trim", WX0-1.7, WX0+0.1, -15.8, -12.2, 3.55, 3.75)
    # --- south wing solid aggregate + projecting bay east ribbon
    sw = F((WX0, WY0), (-7.84, WY0))
    sw.strip(0, CORNICE, "wall", 0.05)
    for h0 in FLOORS: sw.strip(h0, h0+0.18, "roof", 0.07)  # aggregate reveals on solid south wall
    proj_e = F((-7.84, WY0+0.1), (-7.84, OY0))                     # east face of projecting wing
    curtain(proj_e, [(5.0, 3.4)])
    proj_e.strip(0, 3.6, "wall", 0.03); proj_e.rect(5.0, 2.8, 1.15, 3.25, "accent", 0.08)
    # junction faces: wing north step + original west above wing roofline none (same height)
    step = F((OX0, OY1), (OX0, WY1)); step.strip(0, CORNICE, "wall", 0.05)
    return B
def main():
    model = {"slug": REF, "name": "Unemployment Compensation Commission Building", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination text only (no Photos PDF in cache)", "photoPage": "", "photoPdfPage": 0,
             "wallColor": [0.74, 0.70, 0.63, 1], "roofColor": [0.58, 0.60, 0.61, 1], "accentColor": [0.25, 0.36, 0.42, 1],
             "eaveHeightM": CORNICE+0.85, "totalHeightM": TOWER,
             "heightNote": "Manual TEXT-ONLY model from nomination Section 7 (no Photos PDF in cache, labeled); cornice 18.05m for 5 stories, east tower 20.6m (+~1 story text); Overture ML 11.88m rejected vs 5-story text, flagged. L footprint 52.0x28.4m original+1974 wing; grade slope not modeled."}
    bm.facade_texture = plain_texture("ashlar"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()
