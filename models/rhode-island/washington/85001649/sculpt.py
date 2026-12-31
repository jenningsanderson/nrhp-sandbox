#!/usr/bin/env python3
"""Sanford, Esbon, House (85001649), North Kingstown, Washington County, RI.
Evidence: Probably 1832, 1.5-storey five-bay gable-roofed Federal/Greek Revival house, centre-hall plan with deceptive central chimney on flank-gable roof, kitchen ell from centre of back with third chimney, granite-block foundation (Section 7).
Evidence: Front doorway centred with three-light sidelights, overdoor panel framed by flat pilasters, recessed bolection-moulded panels on corner posts; gable entry porch on north wall of ell, ell roof raised half-storey. Photo p.1 viewed: white clapboard, stone wall/fence front, large central chimney.
Match: Chosen top d2daee02 score 36.6 (>=34) dist 3.4m area 158.1m2; footprint main block plus ell converges, rejected 0c0c231d north neighbour/outbuilding cluster. Identity: strong, held pending judge.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="85001649"; NAME="Sanford, Esbon, House"; GERS="d2daee02-41df-4ba0-9dc5-552762127497"
ANG=0; EAVE=3.4; TOTAL=6.6
WALL=[0.96, 0.95, 0.92]; ROOF=[0.31, 0.3, 0.29]; ACCENT=[0.56, 0.33, 0.27]; TEXTURE="clapboard"  # stage-5: whitened clapboard, accent = brick chimneys/door, granite foundation + glazing roof-grey
ANCHOR=(-71.44802300000, 41.55104946000)
FOOTPRINTS=[
 {'gersId': 'd2daee02-41df-4ba0-9dc5-552762127497', 'version': 4, 'outline': [[-71.448119, 41.5510169], [-71.4480246, 41.5510078], [-71.4480277, 41.5509898], [-71.447924, 41.5509798], [-71.4479072, 41.5510769], [-71.4480109, 41.5510869], [-71.4480137, 41.5510709], [-71.4480506, 41.5510744], [-71.4480474, 41.5510928], [-71.4481049, 41.5510984], [-71.448119, 41.5510169]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d76d50fbaddc51c08b85c6b887c644406c335f6facdc51c0a36b706c87c64440efcc5f7cacdc51c0fdb671d586c64440fcc56cc9aadc51c0d9e08e8186c6444026e9f582aadc51c0608a17b089c6444019f0e835acdc51c08460fa038ac644403d6aa741acdc51c07ea3c27d89c64440017d6cdcacdc51c0d7d41e9b89c64440b38300cfacdc51c0d18778358ac644405aab2cc0addc51c0607072648ac64440d76d50fbaddc51c08b85c6b887c64440",-71.44802300000,41.55104946000)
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
    # stage-5 massing: main block; kitchen ell shrunk with raised-half-storey step
    walls_seg(s, -8, 2, -4.5, 4.5, 0, 3.4); s.roof_gable(-8, 2, -4.5, 4.5, 3.4, 6.6, axis="u")
    walls_seg(s, 2, 7.6, -2.6, 2.6, 0, 2.55)                    # ell lower storey
    s.band(2, 7.6, -2.6, 2.6, 2.5, 2.72, mat="trim", off=0.1)    # raised-roof step band
    walls_seg(s, 2.4, 7.6, -2.35, 2.35, 2.72, 3.55)             # raised half-storey
    s.roof_gable(2.4, 7.6, -2.35, 2.35, 3.55, 5.15, axis="u")
    walls_seg(s, 4.0, 6.0, 2.6, 4.0, 0, 2.35, sides="EW")       # ell north entry porch
    s.roof_gable(4.0, 6.0, 2.6, 4.0, 2.35, 3.3, axis="v")
    for u in (4.15, 5.85): s.column(u, 3.9, 0, 2.35, r=0.11)
    door(s, ((4.0, 2.6), (6.0, 2.6)), 0.5, w=1.0, h1=2.2, inside=(4.8, 0))
    # chimneys: deceptive central stack + documented third chimney in the ell
    s.chimney(-3, 0, 5.0, 7.55, w=1.1, mat="accent")
    s.chimney(6.2, 0, 4.0, 6.25, w=0.95, mat="accent")
    # front door: three-light sidelights, flat pilaster pairs, overdoor panel
    door(s, ((-8, -4.5), (2, -4.5)), 0.5, w=1.15, h1=2.55, side=0.34, inside=(-3, 0))
    for u in (-4.35, -4.05, -1.95, -1.65):
        s.box(u-0.09, u+0.09, -4.78, -4.48, 0, 3.15, mat="trim")
    s.box(-4.45, -1.55, -4.78, -4.48, 2.7, 3.18, mat="trim")
    s.box(-3.85, -2.15, -4.84, -4.72, 2.78, 3.1, mat="accent")  # overdoor panel
    for u in (-7.85, 1.85):  # bolection-panelled corner posts
        s.box(u-0.16, u+0.16, -4.72, -4.44, 0, 3.4, mat="trim")
        s.box(u-0.09, u+0.09, -4.8, -4.7, 0.7, 2.7, mat="accent")
    for u in (-6.5, -4.9, -1.1, 0.6):
        win(s, ((-8, -4.5), (2, -4.5)), (u+8)/10, 0.95, 0.9, 2.6, inside=(-3, 0))
    for u in (-8, 2):
        for v in (-2, 2):
            win(s, ((u, -4.5), (u, 4.5)), (v+4.5)/9, 0.9, 0.9, 2.6, inside=(-3, 0))
        win(s, ((u, -4.5), (u, 4.5)), 0.5, 0.8, 3.9, 5.3, inside=(-3, 0))
    for u in (3.6, 5.2, 6.8):
        win(s, ((2, -2.6), (7.6, -2.6)), (u-2)/5.6, 0.85, 0.85, 2.35, inside=(4.8, 0))
        win(s, ((2.4, -2.35), (7.6, -2.35)), (u-2.4)/5.2, 0.75, 2.85, 3.45, inside=(4.8, 0))
    win(s, ((7.6, -2.6), (7.6, 2.6)), 0.5, 0.9, 0.85, 2.35, inside=(4.8, 0))
    win(s, ((7.6, -2.35), (7.6, 2.35)), 0.5, 0.75, 2.85, 3.45, inside=(4.8, 0))
    s.band(-8, 2, -4.5, 4.5, 0, 0.55, mat="roof", off=0.08)   # granite-block foundation
    s.band(2, 7.6, -2.6, 2.6, 0, 0.5, mat="roof", off=0.08)
    s.band(-8, 2, -4.5, 4.5, 3.12, 3.42, mat="trim", off=0.1)
    s.steps(((-8, -4.5), (2, -4.5)), 0.5, w=2.2, top=0.4, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/ridge 6.6m from 1.5 storeys and photo; Overture ML height 4.44m under-reads ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
