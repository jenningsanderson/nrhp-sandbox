#!/usr/bin/env python3
"""Miller, William Davis, House (85000627), Wakefield, South Kingstown, Washington County, RI.
Evidence: 1934-35 neo-Georgian/French Norman, 2.5-storey U-plan whitewashed rose brick, high hipped textured-slate roofs, five brick chimneys, low stone foundation, five-bay main block, recessed hyphens to two-bay flanking dependencies, east/west axis (Section 7).
Evidence: North entrance front: central three-bay pediment with oculus, Regency latticework portico; south street elevation symmetrical five-bay centre forward of wings, central roof oculus, low stone terrace and four double French doors; sash generally 4/6, segmental brick arches. Photos pp.1,3 viewed north and south.
Match: Chosen top 80d02f22 score 42.0 (>=34) dist 28.0m area 426.2m2, polygon-overlap 1.00; U-plan footprint north of NRHP point converges with main house, rejected southern polygon candidates as estate/neighbour buildings. Identity: strong, held pending judge.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 10 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="85000627"; NAME="Miller, William Davis, House"; GERS="80d02f22-f3de-4745-bea7-21c6549003b4"
ANG=10; EAVE=6.8; TOTAL=9.8
WALL=[0.89, 0.79, 0.72]; ROOF=[0.37, 0.41, 0.46]; ACCENT=[0.79, 0.63, 0.55]; TEXTURE="brick"  # stage-5: whitewashed rose walls, accent = pale rose brick chimneys/arches, glazing roof-slate
ANCHOR=(-71.50689672500, 41.43613354000)
FOOTPRINTS=[
 {'gersId': '80d02f22-f3de-4745-bea7-21c6549003b4', 'version': 4, 'outline': [[-71.5070016, 41.4361217], [-71.5069989, 41.4361173], [-71.5070211, 41.4361099], [-71.5070347, 41.4361328], [-71.5071456, 41.4360959], [-71.5071304, 41.4360703], [-71.507099, 41.4360808], [-71.5070634, 41.4360207], [-71.5069617, 41.4360546], [-71.5069459, 41.4360279], [-71.5067597, 41.43609], [-71.5067755, 41.4361167], [-71.5066694, 41.436152], [-71.5066928, 41.4361915], [-71.5066785, 41.4361963], [-71.5067305, 41.436284], [-71.5068179, 41.4362548], [-71.5067797, 41.4361904], [-71.5068128, 41.4361794], [-71.5068154, 41.4361838], [-71.5070016, 41.4361217]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000042c1d6b672e051c0b849fbd5d2b74440e9a683ab72e051c0235c12b1d2b7444072b8a00873e051c01dfbfe72d2b74440fb9bab4173e051c0415b1833d3b74440dc93d11275e051c0b8358efdd1b74440acb310d374e051c0e2a0ce26d1b7444065355d4f74e051c0ee34e37ed1b74440e9ff0bba73e051c08470bb86cfb74440c6747c0f72e051c09b221ba3d0b74440d85537cd71e051c0605221c3cfb74440929b3cc06ee051c06b0e10ccd1b7444080ba81026fe051c0a6de09acd2b7444093b87d456de051c0e10a28d4d3b744409847a3a76de051c087a5811fd5b7444087c5a86b6de051c06f91c547d5b74440b058c3456ee051c050e27327d8b74440c16158b46fe051c08c5c8132d7b74440b5711f146fe051c0226a4716d5b744406e4cf49e6fe051c02e1801bad4b74440fc06dca96fe051c0c305eaded4b7444042c1d6b672e051c0b849fbd5d2b74440",-71.50689672500,41.43613354000)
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
    # stage-5 massing: main block, recessed hyphens, lowered/slimmed dependencies
    walls_seg(s, -8, 8, -8, 3, 0, 6.8); hip_seg(s, -8, 8, -8, 3, 6.8, 9.8, 4.0)
    for a, b in ((-13, -8), (8, 13)):
        walls_seg(s, a, b, -5.5, 1.5, 0, 4.7); hip_seg(s, a, b, -5.5, 1.5, 4.7, 6.3, 1.9)
    for a, b in ((-19, -13), (13, 19)):
        walls_seg(s, a, b, -7, 3.5, 0, 5.5); hip_seg(s, a, b, -7, 3.5, 5.5, 7.5, 2.6)
    # stage-5 north three-bay pediment with oculus, breaking the roof line
    walls_seg(s, -4.5, 4.5, 2.4, 3.6, 6.1, 7.1, sides="NEW")
    s.roof_gable(-4.5, 4.5, 2.4, 3.6, 7.1, 9.0, axis="v", over=0.22)
    s.B.g.triangle("wall", _P(s.T(-4.7, 3.68), 7.1), _P(s.T(4.7, 3.68), 7.1), _P(s.T(0, 3.68), 9.12))
    s.box(-4.8, 4.8, 3.45, 3.72, 6.82, 7.12, mat="trim")  # pediment cornice
    old = _inside(s, (0, -2))
    s.B.disc(s.T(-4.5, 3.68), s.T(4.5, 3.68), 0.5, 1.15, 7.95, "roof", off=0.14, ring=True)
    s.B.c = old
    # Regency lattice portico: posts, lattice side/frieze panels, flat roof
    for u in (-2.6, 2.6):
        s.column(u, 5.7, 0, 3.35, r=0.15); s.column(u, 3.35, 0, 3.35, r=0.13)
        for i in range(7):  # lattice verticals on side panels
            v = 3.55 + i*0.32; s.box(u-0.035, u+0.035, v-0.035, v+0.035, 0.25, 3.2, mat="trim")
        for hh in (0.9, 1.7, 2.5):  # lattice horizontals
            s.box(u-0.035, u+0.035, 3.45, 5.65, hh-0.035, hh+0.035, mat="trim")
    for i in range(13):  # front lattice frieze under portico roof
        u = -2.4 + i*0.4; s.box(u-0.035, u+0.035, 5.62, 5.72, 2.55, 3.3, mat="trim")
    s.box(-3.0, 3.0, 3.0, 6.0, 3.35, 3.62, mat="trim")
    s.box(-3.15, 3.15, 2.9, 6.12, 3.62, 3.78, mat="roof")
    door(s, ((-8, 3), (8, 3)), 0.5, w=1.5, h1=2.85, side=0.4, inside=(0, -2))
    # five-bay north/south fronts, segmental arches, regular sash
    for u in (-6, -3, 3, 6):
        win(s, ((-8, 3), (8, 3)), (u+8)/16, 1.05, 3.9, 5.9, inside=(0, -2), arch=True)
        win(s, ((-8, 3), (8, 3)), (u+8)/16, 1.05, 0.9, 2.9, inside=(0, -2), arch=True)
    win(s, ((-8, 3), (8, 3)), 0.5, 1.05, 3.9, 5.9, inside=(0, -2), arch=True)
    for u in (-6, -3, 0, 3, 6):
        win(s, ((-8, -8), (8, -8)), (u+8)/16, 1.1, 3.9, 5.9, inside=(0, -2), arch=True)
    for u in (-4.5, -1.5, 1.5, 4.5):  # glazed French-door pairs to terrace
        win(s, ((-8, -8), (8, -8)), (u+8)/16, 1.35, 0.2, 2.9, mull=2, inside=(0, -2), arch=True)
    # south central roof oculus in a small slate gablet
    walls_seg(s, -0.85, 0.85, -8.45, -7.3, 6.55, 7.75, sides="SEW")
    s.roof_shed_v(-0.85, 0.85, -8.45, -7.3, 7.8, 8.35, over=0.15)
    old = _inside(s, (0, -2))
    s.B.disc(s.T(-0.85, -8.45), s.T(0.85, -8.45), 0.5, 0.95, 7.15, "roof", off=0.14, ring=True)
    s.B.c = old
    for a, b in ((-19, -13), (13, 19)):
        for u in (a+1.8, b-1.8):
            win(s, ((a, 3.5), (b, 3.5)), (u-a)/6, 1.0, 3.3, 5.0, inside=((a+b)/2, -1.75), arch=True)
            win(s, ((a, 3.5), (b, 3.5)), (u-a)/6, 1.0, 0.9, 2.7, inside=((a+b)/2, -1.75), arch=True)
            win(s, ((a, -7), (b, -7)), (u-a)/6, 1.0, 3.3, 5.0, inside=((a+b)/2, -1.75), arch=True)
            win(s, ((a, -7), (b, -7)), (u-a)/6, 1.0, 0.9, 2.7, inside=((a+b)/2, -1.75), arch=True)
    for a, b in ((-13, -8), (8, 13)):
        win(s, ((a, 1.5), (b, 1.5)), 0.5, 1.0, 1.0, 2.9, inside=((a+b)/2, -2), arch=True)
        win(s, ((a, -5.5), (b, -5.5)), 0.5, 1.0, 1.0, 2.9, inside=((a+b)/2, -2), arch=True)
    for u, v in ((-16, -1.75), (-6, -2), (0, -2), (6, -2), (16, -1.75)):
        s.chimney(u, v, 6.8, 10.35, w=0.95, mat="accent")  # pale brick
    s.band(-8, 8, -8, 3, 0, 0.55, mat="trim", off=0.08)       # stone foundation
    s.band(-8, 8, -8, 3, 0.55, 0.78, mat="accent", off=0.1)   # molded-brick water table
    s.band(-8, 8, -8, 3, 6.35, 6.82, mat="trim", off=0.1)     # cornice
    s.box(-9, 9, -9.4, -8, 0, 0.35, mat="trim")               # south stone terrace
    s.rail(((-9, -9.3), (9, -9.3)), 0.35, 1.15, n=25)
    s.steps(((-8, 3), (8, 3)), 0.5, w=2.6, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/hip ridge 9.8m from 2.5 storeys and photos; Overture ML height 7.44m under-reads high slate roof.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
