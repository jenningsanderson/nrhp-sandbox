#!/usr/bin/env python3
"""Gardner, Ezekial, House (85001654), North Kingstown, Washington County, RI.
Evidence: Mid-18th-century 1.5-storey south-facing house, tall gambrel roof over one-storey base, dormers north, central-chimney five-room plan, front door with sidelights centred in clapboarded five-bay facade of original section, one-storey gable wing west about 1800 (Section 7).
Evidence: Early-20th-century barn/garage west in Colonial Revival style repeats gambrel roof. Photo p.1 viewed: white clapboard, gambrel main right, lower west wing left, two brick chimneys.
Match: Polygon candidates all score 30.0: chosen nearest e04c42ec dist 74.5m area 387.7m2 as merged house/wing/barn footprint; rejected aef5145b (506.6m2) and 4c940e24 (317.8m2, 126.7m) as other farm masses within 97-acre polygon. Identity: complex/merged, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="85001654"; NAME="Gardner, Ezekial, House"; GERS="e04c42ec-d97d-47b7-829b-d6bf5be7ea85"
ANG=0; EAVE=3.0; TOTAL=6.6
WALL=[0.96, 0.95, 0.92]; ROOF=[0.39, 0.36, 0.33]; ACCENT=[0.56, 0.34, 0.28]; TEXTURE="clapboard"  # stage-5: whitened clapboard, accent = brick chimneys/doors, glazing/foundation roof-grey
ANCHOR=(-71.47688935417, 41.52967435000)
FOOTPRINTS=[
 {'gersId': 'e04c42ec-d97d-47b7-829b-d6bf5be7ea85', 'version': 4, 'outline': [[-71.4769638, 41.5295715], [-71.4768782, 41.529582], [-71.4768738, 41.5295616], [-71.476805, 41.5295701], [-71.4768143, 41.529613], [-71.4767987, 41.5296149], [-71.4768077, 41.529656], [-71.4767896, 41.5296749], [-71.4767987, 41.5297165], [-71.4768238, 41.52973], [-71.4768274, 41.5297463], [-71.4768188, 41.5297474], [-71.4768298, 41.5297977], [-71.4768384, 41.5297966], [-71.4768424, 41.5298149], [-71.4769639, 41.5298], [-71.4769508, 41.5297401], [-71.4770588, 41.5297269], [-71.4770427, 41.5296533], [-71.476984, 41.5296605], [-71.4769737, 41.5296134], [-71.476949, 41.5296164], [-71.4769436, 41.5295917], [-71.4769676, 41.5295887], [-71.4769638, 41.5295715]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000000e982c9386de51c064b2b8ffc8c34440394b242c85de51c06f46cd57c9c344406fd4af1985de51c0d59bacacc8c344406f641ef983de51c04038faf3c8c34440f830202084de51c0aa44d95bcac344409fd1b1de83de51c0b67cc96bcac34440c87e710484de51c0aa108fc4cbc34440abc486b883de51c08c811a63ccc344409fd1b1de83de51c067d311c0cdc3444016bdf84784de51c0e4da5031cec344408d35125784de51c0a8d60cbacec344408d07003384de51c00d1247c3cec344408730236184de51c07e7f3969d0c34440875e358584de51c01844ff5fd0c344402756fc9584de51c07d3782f9d0c34440d9f7979386de51c0ddb5847cd0c3444044f3a55c86de51c09c700a86cec344403711a22188de51c0dea74f17cec34440ead21ade87de51c0f7dbe8adcbc34440c72de6e786de51c0d3bd4eeacbc3444056a3b2bc86de51c0fe42345fcac344400937195586de51c06fb65e78cac344405602733e86de51c0d4dd2ba9c9c344401ad01ca386de51c0636a0190c9c344400e982c9386de51c064b2b8ffc8c34440",-71.47688935417,41.52967435000)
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

def dormer2(s, u, v, w=1.3, h_base=3.55, h=1.35, depth=1.5):
    """North-slope gabled dormer with proud window (stage-5)."""
    walls_seg(s, u-w/2, u+w/2, v-depth, v, h_base, h_base+h, sides="NEW")
    s.roof_gable(u-w/2, u+w/2, v-depth, v, h_base+h, h_base+h+0.72, axis="v", over=0.14)
    win(s, ((u-w/2, v), (u+w/2, v)), 0.5, w*0.6, h_base+0.22, h_base+h-0.18, inside=(u, v-depth/2))

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.8)
    # stage-5: steepened main gambrel, west wing, reduced/detailed secondary barn
    walls_seg(s, -6, 6, -10, -2, 0, 3.0)
    # stage-7: gambrel breaks strengthened — stage-5 main lower/upper slopes
    # were both ~42-44deg (near-gable read); now main lower ~58deg / upper
    # ~28deg and barn lower ~55deg / upper ~26deg, breaks raised and pulled
    # toward the eaves, ridges/eaves unchanged
    gambrel_u(s, -6, 6, -10, -2, 3.0, 5.5, 6.95, vb_frac=0.34)
    walls_seg(s, -13, -6, -9, -3, 0, 2.7); s.roof_gable(-13, -6, -9, -3, 2.7, 4.85, axis="u")
    walls_seg(s, -4.2, 4.2, 5, 11.6, 0, 3.1)  # barn/garage, secondary mass
    gambrel_u(s, -4.2, 4.2, 5, 11.6, 3.1, 5.25, 6.3, vb_frac=0.32)
    s.chimney(0, -6, 5.2, 7.85, w=1.1, mat="accent")
    s.chimney(-9.5, -6, 3.9, 5.9, w=0.9, mat="accent")
    door(s, ((-6, -10), (6, -10)), 0.5, w=1.15, h1=2.55, side=0.32, inside=(0, -6))
    for u in (-4.5, -2.25, 2.25, 4.5):
        win(s, ((-6, -10), (6, -10)), (u+6)/12, 1.0, 0.9, 2.55, inside=(0, -6))
    for u in (-11.2, -7.8):
        win(s, ((-13, -9), (-6, -9)), (u+13)/7, 0.95, 0.9, 2.45, inside=(-9.5, -6))
    door(s, ((-13, -9), (-6, -9)), 0.5, w=1.05, h1=2.35, inside=(-9.5, -6))
    for u in (-3.2, 0, 3.2):
        dormer2(s, u, -2.7)  # readable north dormers
    # barn detail: paired panelled doors, windows, gambrel trim
    for u in (-2.1, 2.1):
        door(s, ((-4.2, 5), (4.2, 5)), (u+4.2)/8.4, w=2.0, h0=0.15, h1=2.75, mat="trim", inside=(0, 8.3))
        a, b = s.T(-4.2, 5), s.T(4.2, 5); old = _inside(s, (0, 8.3))
        for hh in (0.95, 1.75):
            s.B.poly(a, b, (u+4.2)/8.4, 2.0, [(-.5, hh-.04), (.5, hh-.04), (.5, hh+.04), (-.5, hh+.04)], "accent", 0.18)
        s.B.poly(a, b, (u+4.2)/8.4, 0.09, [(-.5, 0.15), (.5, 0.15), (.5, 2.75), (-.5, 2.75)], "accent", 0.18)
        s.B.c = old
    # stage-7: barn loft windows relocated off the south/north roof slopes
    # (stage-5 placed them at h3.7-4.9 on the eave faces, floating on the
    # gambrel slope) onto the east/west gambrel gable-end walls, centred
    for u in (-4.2, 4.2):
        win(s, ((u, 5), (u, 11.6)), 0.5, 0.9, 3.7, 4.9, inside=(0, 8.3))
    for u in (-2.1, 2.1):
        win(s, ((-4.2, 11.6), (4.2, 11.6)), (u+4.2)/8.4, 0.95, 1.0, 2.5, inside=(0, 8.3))
    for v in (6.8, 9.8):
        win(s, ((-4.2, 5), (-4.2, 11.6)), (v-5)/6.6, 0.9, 1.0, 2.5, inside=(0, 8.3))
        win(s, ((4.2, 5), (4.2, 11.6)), (v-5)/6.6, 0.9, 1.0, 2.5, inside=(0, 8.3))
    s.band(-4.2, 4.2, 5, 11.6, 2.85, 3.12, mat="trim", off=0.09)
    s.band(-6, 6, -10, -2, 0, 0.45, mat="roof", off=0.07)
    s.band(-6, 6, -10, -2, 2.75, 3.05, mat="trim", off=0.1)
    s.steps(((-6, -10), (6, -10)), 0.5, w=2.1, top=0.35, n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0m/gambrel ridge 6.6m from 1.5 storeys and photo; Overture ML height 6.18m supports ridge scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
