#!/usr/bin/env python3
"""MANUAL bespoke model: US Post Office--Dillon Main (86000683), 1930s federal.
Read Section 7 (.cache-nrhp-text/86000683.txt) and viewed Photos PDF
pp.1 (front SE, view NW), 3 (front+NE side, view W), 5 (SW side+addition,
view N). NOT generic generator; no photo textures.
Evidence: 2-story red brick on raised sandstone basement, flat built-up
roof, symmetrical 5-bay front (SE): centered round-arched entry bay
(gauged brick arch, sandstone keystone/springers, fan-pattern arched
panel with 10-light window, fluted pilasters, entablature, double glass
doors), flanked by Palladian windows (12/12 sash + 5-light sidelights,
pilasters, panels below to water table, same arch), flat-arched end
windows 8/12 with sandstone lintels, panels + wrought-iron balconets;
5 smaller flat-arched 8/8 2nd windows aligned over bays, sandstone
sills/keystones; narrow sandstone frieze with bronze letters (lettering
not modeled), molded cornice, solid brick parapet, sandstone coping;
sandstone terrace 8ft forward spanning entry+flanking bays, 5 steps,
lantern piers; sides identical 5 bays (8/12 1st, 8/8 2nd); 1963 rear
addition 1-story red brick to 2nd sill line, flat coping, SW 2 fixed
3-light + door at junction, rear 4 metal windows, NE loading platform
brick-enclosed flat metal roof + marquee, metal shed N corner (photo:
brick chimney at rear of original roof). Footprint Overture/OSM rotated
rectangle 22.7 (front) x 29.1m (depth incl. addition): original
v=-14.55..+5.0, addition v=+5.0..+14.55 inside footprint.
Height: parapet 9.7m by photo ratio vs 22.7m front; Overture ML 7.32m
rejected as too low for raised basement+tall 1st+2nd+parapet - FLAGGED.
Local: u SW(-)..NE(+) along front, v front/SE(-)..rear/NW(+)."""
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
 {'gersId':'22a5c24b-5518-4ae5-a8ee-09237654fa20','version':2,
  'outline':[[-112.6385298,45.2160608],[-112.638242,45.2158946],[-112.6380577,45.216053],[-112.6383455,45.2162191],[-112.6385298,45.2160608]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "86000683", "22a5c24b-5518-4ae5-a8ee-09237654fa20"
pts, _ = footprint(GERS); B = Builder(pts)
E = (0.637, 0.771); N = (-0.771, 0.637)
def T(u, v): return [u*E[0]+v*N[0], u*E[1]+v*N[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=4, v=2)
def box(mat, u0, u1, v0, v1, h0, h1):
    quad(mat, [(u0,v0,h0),(u1,v0,h0),(u1,v0,h1),(u0,v0,h1)])
    quad(mat, [(u1,v1,h0),(u0,v1,h0),(u0,v1,h1),(u1,v1,h1)])
    quad(mat, [(u1,v0,h0),(u1,v1,h0),(u1,v1,h1),(u1,v0,h1)])
    quad(mat, [(u0,v1,h0),(u0,v0,h0),(u0,v0,h1),(u0,v1,h1)])
    quad(mat, [(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
U0, U1, V0, V1, VA = -11.35, 11.35, -14.55, 14.55, 5.0
PARAPET, CORNICE = 9.7, 8.85
class F:
    def __init__(self, a, b, ref_uv=(0, 0)):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=1.25, h0=1.85, h1=4.55, mull=2):
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="accent", trim=True, mullions=mull, ref=self.ref)
        for f in (0.33, 0.55, 0.77):
            B.rect(self.a, self.b, s/self.L, w, h0+(h1-h0)*f-0.03, h0+(h1-h0)*f+0.03, "trim", 0.09, self.ref)
        B.rect(self.a, self.b, s/self.L, w+0.3, h1+0.08, h1+0.30, "trim", 0.07, self.ref)  # lintel/flat arch
        B.rect(self.a, self.b, s/self.L, 0.24, h1+0.05, h1+0.42, "trim", 0.10, self.ref)  # keystone
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def arch(self, s, w, h0, h1): B.arch(self.a, self.b, s/self.L, w, h0, h1, mat="accent", trim=True, ref=self.ref, mullion=True)
    def door(self, s, w=1.7, h0=1.15, h1=3.55): B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, mat="accent", ref=self.ref)
def palladian(f, s):
    """12/12 center + 5-light sidelights under semicircular arch, panel below."""
    f.arch(s, 2.5, 1.85, 5.55)
    for ds in (-0.95, 0.95): f.rect(s+ds, 0.42, 1.95, 4.45, "accent", 0.095)
    for ds in (-0.62, 0.62): f.rect(s+ds, 0.14, 1.90, 4.90, "trim", 0.11)  # sidelight pilasters over arch
    f.rect(s, 2.3, 4.48, 4.60, "trim", 0.11)
    for i in range(4): f.rect(s, 1.15, 2.5+i*0.55, 2.56+i*0.55, "trim", 0.10)
    f.rect(s, 2.3, 1.22, 1.78, "trim", 0.07)      # recessed panel to water table
    for ds in (-1.32, 1.32): f.rect(s+ds, 0.20, 1.22, 4.55, "trim", 0.09)  # pilasters
def build():
    # original 2-story block + rear 1-story addition
    box("wall", U0, U1, V0, VA, 0, CORNICE)
    box("wall", U0, U1, VA, V1, 0, 5.85)
    box("roof", U0+0.25, U1-0.25, V0+0.25, VA-0.25, CORNICE-0.15, CORNICE)   # flat roof behind parapet
    box("roof", U0-0.08, U1+0.08, VA, V1+0.08, 5.72, 5.92)                   # addition coping/roof
    # parapet (solid brick) + sandstone coping + cornice + frieze, original only
    for a, b in [((U0,V0),(U1,V0)), ((U1,V0),(U1,VA)), ((U1,VA),(U0,VA)), ((U0,VA),(U0,V0))]:
        f = F(a, b); f.strip(CORNICE, PARAPET, "wall", 0.02); f.strip(PARAPET-0.16, PARAPET, "trim", 0.10)
        f.strip(CORNICE-0.28, CORNICE, "trim", 0.22); f.strip(CORNICE-0.62, CORNICE-0.28, "trim", 0.08)
        f.strip(0, 1.15, "trim", 0.06)          # sandstone basement
        f.strip(1.15, 1.32, "trim", 0.14)       # water table
    # addition base
    for a, b in [((U0,VA),(U0,V1)), ((U0,V1),(U1,V1)), ((U1,V1),(U1,VA))]:
        F(a, b).strip(0, 0.55, "roof", 0.06)
    front = F((U0, V0), (U1, V0))               # s from SW, L=22.7, bays 2.27/6.81/11.35/15.89/20.43
    bays = [2.27, 6.81, 11.35, 15.89, 20.43]
    # entry bay: arch + fan panel + pilasters/entablature + double doors
    front.arch(11.35, 2.7, 3.75, 5.75)
    front.rect(11.35, 2.15, 4.42, 4.54, "trim", 0.11)  # fanlight bar in arched panel
    front.rect(11.35, 2.2, 3.62, 3.92, "trim", 0.09)
    for ds in (-1.25, 1.25): front.rect(11.35+ds, 0.26, 1.32, 3.75, "trim", 0.10)
    front.door(11.35)
    palladian(front, 6.81); palladian(front, 15.89)
    for s in (2.27, 20.43):
        front.win(s, 1.45, 1.95, 4.65)
        front.rect(s, 1.5, 1.28, 1.82, "trim", 0.07)     # panel below
        front.rect(s, 1.55, 1.52, 1.60, "accent", 0.16)  # balconet rail at end windows
    for s in bays: front.win(s, 1.15, 6.05, 7.65, mull=2)
    # terrace 8ft forward spanning entry+flanking bays, steps, lantern piers
    box("trim", -7.6, 7.6, V0-2.45, V0, 0, 1.12)
    B.steps(T(U0, V0-2.45), T(U1, V0-2.45), 0.5, w=3.0, top=1.12, nsteps=5, ref=T(0, 0))
    for u in (-3.4, 3.4):
        box("trim", u-0.32, u+0.32, V0-2.2, V0-1.55, 1.12, 1.95)
        p = T(u, V0-1.88); B.g.cylinder("accent", [p[0], 1.95, -p[1]], 0.09, 0.85, segments=8)
        box("accent", u-0.20, u+0.20, V0-2.08, V0-1.68, 2.80, 3.25)
    # sides identical 5 bays over original depth (s from front)
    for a, b in [((U0, V0), (U0, VA)), ((U1, VA), (U1, V0))]:
        f = F(a, b)
        for i in range(5):
            s = 2.0 + i*3.85 if a[1] == V0 else f.L - (2.0 + i*3.85)
            f.win(s, 1.2, 1.95, 4.65); f.win(s, 1.1, 6.05, 7.65)
    # rear of original above addition: 5 windows
    rear2 = F((U1, VA), (U0, VA))
    for s in bays: rear2.win(s, 1.1, 6.05, 7.65)
    # addition: SW 2 fixed windows + door at junction; rear 4; NE loading platform
    sw = F((U0, VA), (U0, V1))
    sw.door(1.1, w=0.95, h0=0.25, h1=2.45)
    for s in (4.2, 7.4): sw.win(s, 1.25, 2.1, 4.3, mull=2)
    rear = F((U0, V1), (U1, V1))
    for s in (3.6, 8.4, 13.2, 18.0): rear.win(s, 1.35, 2.1, 4.3, mull=2)
    # loading platform NE: brick enclosure + flat metal roof/marquee projecting
    box("wall", U1, U1+1.7, 7.0, 13.2, 0, 2.5)
    box("roof", U1-0.1, U1+2.1, 6.7, 13.5, 3.55, 3.75)
    for v in (7.3, 12.9):
        p = T(U1+1.85, v); B.g.cylinder("accent", [p[0], 2.5, -p[1]], 0.08, 1.05, segments=8)
    # brick chimney rear of original roof (photo p.3)
    box("wall", 7.8, 8.9, 3.4, 4.5, CORNICE-0.4, 10.9)
    box("trim", 7.7, 9.0, 3.3, 4.6, 10.75, 10.9)
    return B
def main():
    model = {"slug": REF, "name": "US Post Office--Dillon Main", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.52, 0.26, 0.20, 1], "roofColor": [0.36, 0.34, 0.32, 1], "accentColor": [0.20, 0.24, 0.28, 1],
             "eaveHeightM": CORNICE, "totalHeightM": 10.9,
             "heightNote": "Manual model from nomination Section 7 + Photos pp.1,3,5 viewed; parapet 9.7m by photo ratio vs 22.7m front (Overture ML 7.32m rejected, flagged), chimney 10.9m photo. Original+1963 rear addition inside 22.7x29.1m footprint; loading platform projects NE per text."}
    bm.facade_texture = plain_texture("brick"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()
