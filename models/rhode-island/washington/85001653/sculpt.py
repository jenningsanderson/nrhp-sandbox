#!/usr/bin/env python3
"""Northrup, Stephen, House (85001653), North Kingstown, Washington County, RI.
Evidence: Two-storey shingled flank-gable house, early-18th-century original with mid/late-18th-century section added at chimney end and mid-19th-century rear ell; facade west to Featherbed Lane, slightly asymmetrical five-bay front, doorway just north of centre matched by large chimney projecting from ridge, older south section longer (Section 7).
Evidence: Photo p.1 viewed: dark shingle two-storey facade, white-trimmed regular windows, central-offset door and large brick chimney.
Match: Reassigned by size: rejected nearest 60e7f0a0 score 21.8 dist 18.2m area 13.3m2 as shed; chosen b03c5d5b score 17.5 dist 22.5m area 237.3m2, rotated house-plus-ell footprint. Identity: assumptive/reassigned, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 55 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="85001653"; NAME="Northrup, Stephen, House"; GERS="b03c5d5b-7804-4762-9456-a916446899ee"
ANG=55; EAVE=5.6; TOTAL=8.2
WALL=[0.37, 0.3, 0.25]; ROOF=[0.33, 0.31, 0.29]; ACCENT=[0.57, 0.35, 0.29]; TEXTURE="shingle"  # stage-5: dark shingle walls, accent = brick chimney/door, glazing roof-dark, trim white
ANCHOR=(-71.44743332500, 41.55119736250)
FOOTPRINTS=[
 {'gersId': 'b03c5d5b-7804-4762-9456-a916446899ee', 'version': 1, 'outline': [[-71.4472811, 41.5511896], [-71.447411, 41.5512499], [-71.4474028, 41.5512598], [-71.4474714, 41.5512917], [-71.4475708, 41.5511717], [-71.4475022, 41.5511399], [-71.4474786, 41.5511683], [-71.4473487, 41.551108], [-71.4472811, 41.5511896]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009c27e840a0dc51c09af27c618dc64440b937bf61a2dc51c02e36525b8fc64440e3885a3fa2dc51c0bc4c5eae8fc644404d39155fa3dc51c03307f7b990c644404029ffffa4dc51c088fd54cb8cc64440d67844e0a3dc51c0a70293c08bc644403b2a487da3dc51c0c48bcfae8cc644401f1a715ca1dc51c03048fab48ac644409c27e840a0dc51c09af27c618dc64440",-71.44743332500,41.55119736250)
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
    # stage-5: 16 m main block kept (footprint u-extent -8.9..7.1 verifies it);
    # older south section longer (u -8..1) than north addition (1..8)
    walls_seg(s, -8, 8, -4, 4, 0, 5.6); s.roof_gable(-8, 8, -4, 4, 5.6, 8.2, axis="u")
    walls_seg(s, -2.6, 2.6, 4, 8.4, 0, 4.2)  # rear ell lowered below ridge sightline
    s.roof_gable(-2.6, 2.6, 4, 8.4, 4.2, 5.9, axis="v")
    # stage-7: section seam board moved from u=1.0 (bisecting the window
    # above the offset door) to u=2.2, between that bay and the next window
    # at u=3.5; still marks the older-south/north-addition junction zone
    s.box(2.08, 2.32, -4.14, -3.96, 0, 5.6, mat="trim")
    s.chimney(1, 0, 6.6, 9.6, w=1.35, mat="accent")  # large brick chimney aligned with offset door
    door(s, ((-8, -4), (8, -4)), 9/16, w=1.15, h1=2.55, inside=(0, 0))
    for u in (-6, -3.5, 3.5, 6.5):
        win(s, ((-8, -4), (8, -4)), (u+8)/16, 1.05, 0.9, 2.65, inside=(0, 0))
        win(s, ((-8, -4), (8, -4)), (u+8)/16, 1.05, 3.4, 5.05, inside=(0, 0))
    win(s, ((-8, -4), (8, -4)), 9/16, 1.05, 3.4, 5.05, inside=(0, 0))
    for u in (-6, -3, 0, 3, 6):
        win(s, ((-8, 4), (8, 4)), (u+8)/16, 1.0, 0.9, 2.65, inside=(0, 0))
        win(s, ((-8, 4), (8, 4)), (u+8)/16, 1.0, 3.4, 5.05, inside=(0, 0))
    for u in (-8, 8):
        for v in (-2, 2):
            win(s, ((u, -4), (u, 4)), (v+4)/8, 0.95, 0.9, 2.65, inside=(0, 0))
            win(s, ((u, -4), (u, 4)), (v+4)/8, 0.95, 3.4, 5.05, inside=(0, 0))
        win(s, ((u, -4), (u, 4)), 0.5, 0.8, 5.9, 7.2, inside=(0, 0))
    for v in (5.6, 7.4):
        win(s, ((-2.6, 4), (-2.6, 8.4)), (v-4)/4.4, 0.9, 0.9, 2.6, inside=(0, 6.2))
        win(s, ((2.6, 4), (2.6, 8.4)), (v-4)/4.4, 0.9, 0.9, 2.6, inside=(0, 6.2))
    win(s, ((-2.6, 8.4), (2.6, 8.4)), 0.5, 0.95, 0.9, 2.6, inside=(0, 6.2))
    door(s, ((-2.6, 8.4), (2.6, 8.4)), 0.22, w=1.0, h1=2.35, inside=(0, 6.2))
    s.band(-8, 8, -4, 4, 0, 0.5, mat="roof", off=0.07)
    s.band(-8, 8, -4, 4, 5.3, 5.62, mat="trim", off=0.1)
    s.steps(((-8, -4), (8, -4)), 9/16, w=1.9, top=0.4, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 8.2m from two storeys and photo; no Overture height on chosen footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
