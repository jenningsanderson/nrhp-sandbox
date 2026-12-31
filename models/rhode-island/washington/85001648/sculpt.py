#!/usr/bin/env python3
"""Slocum, Joseph, House (85001648), North Kingstown, Washington County, RI.
Evidence: Mid-18th-century plain five-bay 1.5-storey gable-roofed farmhouse, oriented south, Slocum Road west, central-chimney plan around massive stone centre chimney; clapboard except east wall shingled, enclosed porch west, shed-roofed extension north, 2/2 sash (Section 7).
Evidence: Photo p.1 viewed: steep roof, large central chimney, west enclosed porch with many lights, south front windows, weathered siding.
Match: All candidates score 0.0, nearest 87.7m: chosen f6553b21 area 170.2m2 as only house-scale footprint whose 10m south front fits five bays with north shed extension making 18.7m depth; rejected 18c9a335 (122.1m2, 8m front), 6ccf7451 (131.3m2, 18m front) and small sheds. NRHP point ~88m south, identity weak/assumptive, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="85001648"; NAME="Slocum, Joseph, House"; GERS="f6553b21-6939-456d-8a18-7d81d10f1e0a"
ANG=0; EAVE=3.1; TOTAL=6.0
WALL=[0.92, 0.9, 0.84]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.54, 0.52, 0.48]; TEXTURE="clapboard"  # stage-5: accent = concrete-stabilised stone chimney/foundation, glazing roof-dark
ANCHOR=(-71.51698740000, 41.52732147500)
FOOTPRINTS=[
 {'gersId': 'f6553b21-6939-456d-8a18-7d81d10f1e0a', 'version': 1, 'outline': [[-71.5170305, 41.5272373], [-71.5169124, 41.527251], [-71.5169443, 41.5274056], [-71.5170624, 41.527392], [-71.5170305, 41.5272373]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003622180717e151c09d5d08837cc344406639bf1715e151c043e4f4f57cc34440a2968b9d15e151c017ddd50682c34440717fe48c17e151c00516c09481c344403622180717e151c09d5d08837cc34440",-71.51698740000,41.52732147500)
T,_th=uv_transform(ANG)

# --- stage-5 fix helpers (hand-specified per building; primitives only) ---
import math as _math
from sculpt_lib import P as _P
def _inside(s, inside):
    old = s.B.c
    if inside is not None: s.B.c = s.T(*inside)
    return old
def walls_seg(s, u0, u1, v0, v1, h0, h1, mat="wall", sides="NESW", panel=1.7):
    """Segment long walls into ~panel-metre bays so painter-sorted renders
    cannot bowtie a single wall triangle across the openings (stage-5)."""
    old = _inside(s, ((u0+u1)/2, (v0+v1)/2))
    for side, (p, q) in {"N": ((u0, v1), (u1, v1)), "S": ((u1, v0), (u0, v0)),
                         "E": ((u1, v0), (u1, v1)), "W": ((u0, v1), (u0, v0))}.items():
        if side not in sides: continue
        n = max(1, int(_math.ceil(_math.hypot(q[0]-p[0], q[1]-p[1]) / panel)))
        for i in range(n):
            a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n)
            b = (p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n)
            s.seg(a, b, h0, h1, mat)
    s.B.c = old
def win(s, seg, t, w, h0, h1, mat="roof", mull=1, inside=None, arch=False):
    """Proud opening: trim frame, dark glazing, trim sash bars (stage-5)."""
    old = _inside(s, inside); a, b = s.T(*seg[0]), s.T(*seg[1])
    s.B.poly(a, b, t, w+0.2, [(-.5, h0-.07), (.5, h0-.07), (.5, h1+.07), (-.5, h1+.07)], "trim", 0.10)
    s.B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, 0.14)
    if arch:  # segmental brick arch head in accent
        o = [(-.5, h1)] + [(0.5*_math.cos(_math.pi*i/8), h1 + (w/2)*0.55*_math.sin(_math.pi*i/8)) for i in range(1, 8)] + [(-.5, h1)]
        s.B.poly(a, b, t, w+0.24, o, "accent", 0.12)
    L = _math.hypot(b[0]-a[0], b[1]-a[1]) or 1
    for k in range(mull):
        tt = t + (k-(mull-1)/2) * (w/max(mull, 1)) / L
        s.B.poly(a, b, tt, 0.07, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.17)
    s.B.poly(a, b, t, w, [(-.5, (h0+h1)/2-.035), (.5, (h0+h1)/2-.035),
                           (.5, (h0+h1)/2+.035), (-.5, (h0+h1)/2+.035)], "trim", 0.17)
    s.B.c = old
def door(s, seg, t, w=1.1, h0=0.0, h1=2.4, mat="accent", side=0.0, inside=None):
    """Proud door with optional glazed sidelights (stage-5)."""
    old = _inside(s, inside); a, b = s.T(*seg[0]), s.T(*seg[1])
    s.B.poly(a, b, t, w+0.24+2*side, [(-.5, h0-.04), (.5, h0-.04), (.5, h1+.1), (-.5, h1+.1)], "trim", 0.10)
    if side:
        L = _math.hypot(b[0]-a[0], b[1]-a[1]) or 1
        for sgn in (-1, 1):
            tt = t + sgn*(w/2+side/2+0.06)/L
            s.B.poly(a, b, tt, side, [(-.5, h0+.15), (.5, h0+.15), (.5, h1-.15), (-.5, h1-.15)], "roof", 0.14)
            for hh in (h0+(h1-h0)/3, h0+2*(h1-h0)/3):
                s.B.poly(a, b, tt, side, [(-.5, hh-.03), (.5, hh-.03), (.5, hh+.03), (-.5, hh+.03)], "trim", 0.17)
    s.B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, 0.14)
    s.B.poly(a, b, t, w*0.62, [(-.5, h1-.85), (.5, h1-.85), (.5, h1-.18), (-.5, h1-.18)], "trim", 0.16)
    s.B.c = old
def hip_seg(s, u0, u1, v0, v1, eave, ridge, inset, over=0.3):
    """Hipped roof, long slopes panelled along u (stage-5)."""
    u0 -= over; u1 += over; v0 -= over; v1 += over
    vm = (v0+v1)/2; a, b = u0+inset, u1-inset
    n = max(1, int(_math.ceil((b-a)/1.8)))
    xs = [u0, a] + [a+(b-a)*i/n for i in range(1, n)] + [b, u1]
    for x0, x1 in zip(xs, xs[1:]):
        t0, t1 = min(max(x0, a), b), min(max(x1, a), b)
        s.B.roof_quad("roof", (s.T(x0, v0), eave), (s.T(x1, v0), eave), (s.T(t1, vm), ridge), (s.T(t0, vm), ridge))
        s.B.roof_quad("roof", (s.T(x1, v1), eave), (s.T(x0, v1), eave), (s.T(t0, vm), ridge), (s.T(t1, vm), ridge))
    s.B.g.triangle("roof", _P(s.T(u1, v0), eave), _P(s.T(u1, v1), eave), _P(s.T(b, vm), ridge))
    s.B.g.triangle("roof", _P(s.T(u0, v1), eave), _P(s.T(u0, v0), eave), _P(s.T(a, vm), ridge))

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.8)
    # stage-5 massing: main block (shingled east wall), subordinate shed extension
    walls_seg(s, -5, 5, -9, -1, 0, 3.1, sides="NSW")
    # stage-7: shingled east wall lightened from roof-dark (0.36, near-black
    # in shaded render) to accent weathered-shingle grey (0.54), still
    # distinct from the light clapboard wall texture on the other faces
    walls_seg(s, -5, 5, -9, -1, 0, 3.1, mat="accent", sides="E")
    s.roof_gable(-5, 5, -9, -1, 3.1, 6.0, axis="u")
    walls_seg(s, -3.6, 3.6, -1, 3.6, 0, 2.3)  # shrunk/lowered north shed extension
    s.roof_shed_v(-3.6, 3.6, -1, 3.6, 3.2, 2.45, over=0.22)  # proper shed pitch
    # west enclosed porch: many-light glazing under low shed roof
    walls_seg(s, -7.0, -5, -8.5, -2.5, 0, 0.65, mat="accent", sides="NSW")
    s.roof_shed_u(-7.0, -5, -8.5, -2.5, 2.5, 3.05, over=0.2)
    for u, v in ((-6.95, -8.45), (-6.95, -2.55)):
        s.column(u, v, 0.6, 2.5, r=0.11)
    for v in (-7.4, -5.9, -4.4):
        win(s, ((-7.0, -8.5), (-7.0, -2.5)), (v+8.5)/6, 1.2, 0.75, 2.25, mull=2, inside=(-6, -5.5))
    win(s, ((-7.0, -8.5), (-5, -8.5)), 0.5, 1.1, 0.75, 2.25, mull=2, inside=(-6, -5.5))
    win(s, ((-5, -2.5), (-7.0, -2.5)), 0.5, 1.1, 0.75, 2.25, mull=2, inside=(-6, -5.5))
    # openings: regular five-bay south front, 2/2 sash
    s.chimney(0, -5, 4.4, 6.9, w=1.15, mat="accent")  # reduced stone chimney
    door(s, ((-5, -9), (5, -9)), 0.5, w=1.1, h1=2.4, inside=(0, -5))
    for u in (-4, -2, 2, 4):
        win(s, ((-5, -9), (5, -9)), (u+5)/10, 0.95, 0.9, 2.5, inside=(0, -5))
    for u in (-5, 5):
        win(s, ((u, -9), (u, -1)), 0.5, 0.9, 0.9, 2.5, inside=(0, -5))
        win(s, ((u, -9), (u, -1)), 0.5, 0.8, 3.6, 5.0, inside=(0, -5))
    for u in (-2.2, 0, 2.2):
        win(s, ((-3.6, 3.6), (3.6, 3.6)), (u+3.6)/7.2, 0.9, 0.85, 2.1, inside=(0, 1.3))
    for v in (0.6, 2.4):
        win(s, ((3.6, -1), (3.6, 3.6)), (v+1)/4.6, 0.85, 0.85, 2.1, inside=(0, 1.3))
    s.band(-5, 5, -9, -1, 0, 0.45, mat="accent", off=0.07)
    s.band(-5, 5, -9, -1, 2.85, 3.12, mat="trim", off=0.09)
    s.steps(((-5, -9), (5, -9)), 0.5, w=1.8, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1m/ridge 6.0m from 1.5 storeys and steep roof in photo; Overture ML height 3.73m under-reads ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
