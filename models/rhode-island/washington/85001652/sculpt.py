#!/usr/bin/env python3
"""Pierce, Joseph, Farm (85001652), North Kingstown, Washington County, RI.
Evidence: Clapboarded 1.5-storey gambrel-roofed 18th-century house, basically cruciform plan from additions: southern wing oldest mid-18th century, north extension late-18th/early-19th with brick fireplace backed on fieldstone chimney, 19th-century one-storey gable wing milk room/dairy at northeast, west expansion 20th century, stone foundation (Section 7).
Evidence: Outbuildings vertical-board/board-and-batten barn, tool shed, hen/pump houses; photo p.1 viewed: gambrel main block left, lower wing right with door, clapboard walls. Modelled house only within merged farm footprint.
Match: Polygon candidates all score 30.0: chosen nearest 743b2a48 dist 59.5m area 360.5m2 as merged farm cluster containing cruciform house; rejected de8942a6 (451.5m2 west), fe12d20e/141a5f35 eastern outbuildings. Identity: complex/merged and assumptive within 18-acre polygon, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="85001652"; NAME="Pierce, Joseph, Farm"; GERS="743b2a48-e2f4-4065-8cc7-638a6e3886ac"
ANG=0; EAVE=3.2; TOTAL=6.8
WALL=[0.94, 0.92, 0.88]; ROOF=[0.37, 0.35, 0.33]; ACCENT=[0.56, 0.34, 0.28]; TEXTURE="clapboard"  # stage-5: accent = brick chimney/door; fieldstone chimney + stone foundation roof-grey; glazing roof-dark
ANCHOR=(-71.44466549500, 41.52222732000)
FOOTPRINTS=[
 {'gersId': '743b2a48-e2f4-4065-8cc7-638a6e3886ac', 'version': 1, 'outline': [[-71.4447739, 41.5221964], [-71.4447416, 41.52209], [-71.4445958, 41.5221148], [-71.4446122, 41.522169], [-71.4445874, 41.5221732], [-71.4445883, 41.5221761], [-71.4445793, 41.5221777], [-71.4445903, 41.5222139], [-71.4445993, 41.5222124], [-71.4446137, 41.52226], [-71.4445706, 41.5222673], [-71.4445825, 41.5223067], [-71.4445896, 41.5223055], [-71.4445995, 41.5223382], [-71.4447569, 41.5223114], [-71.4447492, 41.5222862], [-71.4448029, 41.5222771], [-71.4447913, 41.5222388], [-71.4447993, 41.5222374], [-71.4447863, 41.5221943], [-71.4447739, 41.5221964]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000052a7f22c77dc51c0620be654d7c24440edca78a576dc51c0c9c859d8d3c24440183cf14174dc51c0f86063a8d4c24440c499ba8674dc51c015fe0c6fd6c24440adcdb51e74dc51c0806c4892d6c24440cb2b7c2274dc51c05d209caad6c24440a17ebcfc73dc51c0aa1908b8d6c244409ba7df2a74dc51c02002b3e7d7c24440c4549f5074dc51c068c81ddbd7c24440a136058d74dc51c026016a6ad9c24440d7f03ed873dc51c097a2a6a7d9c24440ee77280a74dc51c0a87d29f2dac244401209f02774dc51c0ae8218e8dac244405914765174dc51c0cb3967fadbc24440e70aa5e576dc51c0fba99619dbc24440053b59c576dc51c079133246dac244409f2a95a677dc51c090f9dbf9d9c24440e7c2ed7577dc51c0e45993b8d8c2444028b27b9777dc51c0c1dfd4acd8c244405e0df56077dc51c02d544843d7c2444052a7f22c77dc51c0620be654d7c24440",-71.44466549500,41.52222732000)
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

def gambrel_u(s, u0, u1, v0, v1, eave, brk, ridge, vb_frac=0.28):
    """Gambrel roof ridge along u, slopes panelled along u (stage-5)."""
    vm = (v0+v1)/2; vb = (v1-v0)*vb_frac
    n = max(1, int(_math.ceil((u1-u0)/1.8)))
    for i in range(n):
        a = u0+(u1-u0)*i/n; b = u0+(u1-u0)*(i+1)/n
        s.B.roof_quad("roof", (s.T(a-0.3, v0-0.3), eave), (s.T(b+0.3, v0-0.3), eave),
                      (s.T(b+0.3, vm-vb), brk), (s.T(a-0.3, vm-vb), brk))
        s.B.roof_quad("roof", (s.T(a-0.3, vm-vb), brk), (s.T(b+0.3, vm-vb), brk),
                      (s.T(b+0.3, vm), ridge), (s.T(a-0.3, vm), ridge))
        s.B.roof_quad("roof", (s.T(b+0.3, v1+0.3), eave), (s.T(a-0.3, v1+0.3), eave),
                      (s.T(a-0.3, vm+vb), brk), (s.T(b+0.3, vm+vb), brk))
        s.B.roof_quad("roof", (s.T(b+0.3, vm+vb), brk), (s.T(a-0.3, vm+vb), brk),
                      (s.T(a-0.3, vm), ridge), (s.T(b+0.3, vm), ridge))
    for u in (u0, u1):
        pts = [(v0, eave), (vm-vb, brk), (vm, ridge), (vm+vb, brk), (v1, eave)]
        for i in (1, 2, 3):
            s.B.g.triangle("wall", _P(s.T(u, pts[0][0]), pts[0][1]),
                           _P(s.T(u, pts[i][0]), pts[i][1]), _P(s.T(u, pts[i+1][0]), pts[i+1][1]))

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.8)
    # stage-5 hierarchy: dominant southern gambrel, subordinate north extension,
    # low west expansion, distinct one-storey NE dairy wing (no cross-gable)
    walls_seg(s, -5.5, 5.5, -11, -1, 0, 3.2)
    # stage-7: gambrel break made legible — stage-5 lower/upper slopes were
    # both ~33deg (plain-gable read); now lower ~45deg, upper ~22deg, break
    # raised to 5.5m and pulled toward the eaves (vb_frac 0.24 -> 0.30)
    gambrel_u(s, -5.5, 5.5, -11, -1, 3.2, 5.5, 6.7, vb_frac=0.30)
    walls_seg(s, -3.8, 3.8, -1, 6.5, 0, 2.9)
    s.roof_gable(-3.8, 3.8, -1, 6.5, 2.9, 5.0, axis="v")
    walls_seg(s, -7.5, -3.8, 0, 5.5, 0, 2.6)
    s.roof_gable(-7.5, -3.8, 0, 5.5, 2.6, 4.2, axis="v")
    walls_seg(s, 3.8, 7.6, 2.5, 7.5, 0, 2.5)  # NE milk-room/dairy wing
    s.roof_gable(3.8, 7.6, 2.5, 7.5, 2.5, 4.1, axis="v")
    s.band(3.8, 7.6, 2.5, 7.5, 2.28, 2.52, mat="trim", off=0.09)
    # fieldstone chimney (older wing, roof-grey) vs brick chimney (north ext.)
    s.chimney(0, -3, 4.8, 7.6, w=1.25, mat="roof")
    s.chimney(0, 2.5, 4.2, 6.4, w=0.9, mat="accent")
    # principal (south gambrel) facade: enlarged regular windows + door
    door(s, ((-5.5, -11), (5.5, -11)), 0.62, w=1.15, h1=2.5, side=0.3, inside=(0, -6))
    for u in (-4.2, -2.1, 0.2, 4.3):
        win(s, ((-5.5, -11), (5.5, -11)), (u+5.5)/11, 1.05, 0.9, 2.55, inside=(0, -6))
    for v in (-9, -6, -3):
        win(s, ((-5.5, -11), (-5.5, -1)), (v+11)/10, 1.0, 0.9, 2.55, inside=(0, -6))
        win(s, ((5.5, -11), (5.5, -1)), (v+11)/10, 1.0, 0.9, 2.55, inside=(0, -6))
    for u in (-5.5, 5.5):
        win(s, ((u, -11), (u, -1)), 0.5, 0.85, 3.7, 5.1, inside=(0, -6))
    for v in (1.5, 4.5):
        win(s, ((-3.8, -1), (-3.8, 6.5)), (v+1)/7.5, 0.95, 0.9, 2.5, inside=(0, 2.75))
        win(s, ((3.8, -1), (3.8, 6.5)), (v+1)/7.5, 0.95, 0.9, 2.5, inside=(0, 2.75))
    win(s, ((-3.8, 6.5), (3.8, 6.5)), 0.5, 0.95, 0.9, 2.5, inside=(0, 2.75))
    door(s, ((3.8, 7.5), (7.6, 7.5)), 0.5, w=1.05, h1=2.3, inside=(5.7, 5))
    for v in (3.8, 6.2):
        win(s, ((7.6, 2.5), (7.6, 7.5)), (v-2.5)/5, 0.85, 0.85, 2.2, inside=(5.7, 5))
    win(s, ((-7.5, 0), (-7.5, 5.5)), 0.5, 0.9, 0.9, 2.35, inside=(-5.65, 2.75))
    s.band(-5.5, 5.5, -11, -1, 0, 0.6, mat="roof", off=0.08)  # stone foundation
    s.band(-3.8, 3.8, -1, 6.5, 0, 0.55, mat="roof", off=0.08)
    s.band(-5.5, 5.5, -11, -1, 2.92, 3.22, mat="trim", off=0.09)
    s.steps(((-5.5, -11), (5.5, -11)), 0.62, w=1.9, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/gambrel ridge 6.8m from 1.5 storeys and photo; no Overture height on chosen footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
