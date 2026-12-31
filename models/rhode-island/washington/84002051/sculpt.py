#!/usr/bin/env python3
"""Gladstone Springhouse and Bottling Plant (84002051), Narrangansett, Washington County, RI.
Evidence: 1899 springhouse: round low stone base about 30ft diameter, tall flared conical shingle roof, south dormer as small temple front with pediment, pilaster corner posts, vertical wainscot boarding and flush door (Section 7, photo p.1).
Evidence: Bottling plant about 25ft southwest: rectangular clapboard Colonial Revival, gambrel roof, long full-length dormers front/back, pedimented entrance projections east and south, 4/1 upper and large 1/1 lower windows, concrete-block garage/bottling addition west with rolling doors.
Match: Chosen top 376ce3e0 score 32.7 dist 7.3m area 434.1m2 as merged footprint containing springhouse west lobe plus adjacent eastern commercial mass; bottling plant is separate candidate f1de5621 (29.6, 10.4m, 150.1m2) southwest, included as second FOOTPRINTS entry and modelled. Rejected small square ab2c421c/d27797fd south as not converging with documented southwest bottling-plant relation. Identity: complex/merged, held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 fix round implementing JUDGE.md concrete fixes (candidate)."""
import sys
from pathlib import Path
REF="84002051"; NAME="Gladstone Springhouse and Bottling Plant"; GERS="376ce3e0-58cc-41a7-ac8c-5e84fd23c4e7"
ANG=0; EAVE=3.2; TOTAL=6.2
WALL=[0.95, 0.93, 0.88]; ROOF=[0.42, 0.4, 0.38]; ACCENT=[0.56, 0.54, 0.49]; TEXTURE="clapboard"  # stage-5: accent = stucco-covered stone / concrete block, glazing uses roof-dark
ANCHOR=(-71.45643152609, 41.42649411304)
FOOTPRINTS=[
 {'gersId': '376ce3e0-58cc-41a7-ac8c-5e84fd23c4e7', 'version': 4, 'outline': [[-71.4565471, 41.4264545], [-71.4565495, 41.4264421], [-71.4565109, 41.426438], [-71.4565123, 41.4264309], [-71.4564034, 41.4264191], [-71.4564123, 41.4263727], [-71.4562497, 41.4263551], [-71.4562104, 41.4265604], [-71.4562616, 41.4265659], [-71.456264, 41.4265534], [-71.4563413, 41.4265617], [-71.4563451, 41.4265423], [-71.45639, 41.4265472], [-71.4564009, 41.4265582], [-71.4564301, 41.4265613], [-71.4564507, 41.4265497], [-71.4564542, 41.426532], [-71.4564921, 41.4265361], [-71.456502, 41.4264847], [-71.4565405, 41.4264889], [-71.4565428, 41.4264768], [-71.4565556, 41.4264744], [-71.4565586, 41.4264592], [-71.4565471, 41.4264545]]},
 {'gersId': 'f1de5621-11f7-475b-b522-885ba49a0a59', 'version': 4, 'outline': [[-71.4565468, 41.4264313], [-71.4566517, 41.4264422], [-71.4566463, 41.4264718], [-71.4567786, 41.4264855], [-71.4567917, 41.4264147], [-71.4566905, 41.4264042], [-71.4566938, 41.4263859], [-71.4565577, 41.4263719], [-71.4565468, 41.4264313]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000180000005ae5531138dd51c0b35da10f96b6444054e0641b38dd51c09c919ca795b644401f717e7937dd51c0c5e2378595b6444031ae5d7f37dd51c07ec0a84995b6444020329bb635dd51c0e371ace694b644407f7fefdb35dd51c02034716193b64440d413f13133dd51c0cd7dcdcd92b6444016061b8d32dd51c064e2fb8799b64440ec9ada6333dd51c05e0b1fb699b64440e695eb6d33dd51c0b27f434d99b644401bd423b234dd51c0f39ce39299b64440260c14c234dd51c0296e26f098b644402c0e677e35dd51c0a619411999b644405cd71eac35dd51c09a6b877599b644403e1a982636dd51c0a09e888f99b64440202fff7c36dd51c02fcf392e99b64440cc47ad8b36dd51c04759bf9998b644407918a42a37dd51c01d0824bc98b64440c0232a5437dd51c0485ff70c97b644402b33a5f537dd51c0b3cd323097b644405ace4aff37dd51c05a40b2ca96b6444090b3fa3438dd51c0654a90b696b6444048ed8f4138dd51c0068a0e3796b644405ae5531138dd51c0b35da10f96b64440",-71.45643152609,41.42649411304)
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
    # stage-5 massing: springhouse cone with flared base; bottling gambrel
    s.cyl(-4.5, 0.5, 4.6, 0, 0.55, mat="accent", seg=24)
    s.cone(-4.5, 0.5, 5.1, 0.5, 2.3, seg=24); s.cone(-4.5, 0.5, 3.95, 1.95, 6.0, seg=24)
    s.box(-4.8, -4.2, 0.2, 0.8, 5.95, 6.2, mat="accent")
    walls_seg(s, -27, -16, -12, -4, 0, 3.2); gambrel_u(s, -27, -16, -12, -4, 3.2, 4.9, 6.0)
    walls_seg(s, -30, -27, -11, -5, 0, 2.8, mat="accent")
    s.roof_gable(-30, -27, -11, -5, 2.8, 4.2, axis="u")
    # stage-5 temple-front dormer at photo scale: wide pediment, pilasters
    walls_seg(s, -7.3, -1.7, -5.6, -2.8, 0, 3.4, sides="SEW")
    s.roof_gable(-7.3, -1.7, -5.6, -2.8, 3.4, 4.65, axis="v", over=0.25)
    s.B.g.triangle("trim", _P(s.T(-7.55, -5.75), 3.4), _P(s.T(-1.45, -5.75), 3.4), _P(s.T(-4.5, -5.75), 4.75))
    s.box(-7.6, -1.4, -5.85, -5.6, 3.22, 3.45, mat="trim")  # entablature
    for u in (-7.15, -1.85):  # pilaster corner posts with capitals/bases
        s.box(u-0.24, u+0.24, -5.9, -5.45, 0, 3.25, mat="trim")
        s.box(u-0.36, u+0.36, -5.95, -5.4, 2.95, 3.25, mat="trim")
        s.box(u-0.36, u+0.36, -5.95, -5.4, 0, 0.35, mat="trim")
    for u in (-6.2, -5.5, -3.5, -2.8):  # vertical wainscot boarding lines
        s.box(u-0.035, u+0.035, -5.68, -5.58, 0.1, 3.2, mat="accent")
    door(s, ((-7.3, -5.6), (-1.7, -5.6)), 0.5, w=1.25, h1=2.65, mat="trim", inside=(-4.5, -4.2))
    win(s, ((-7.3, -5.6), (-1.7, -5.6)), 0.5, 0.7, 2.85, 3.3, inside=(-4.5, -4.2))
    s.steps(((-7.3, -5.6), (-1.7, -5.6)), 0.5, w=2.2, top=0.3, n=2)
    # stage-5 continuous full-length dormers front and back (4/1 windows)
    for face, vf, vb_, hs, hb in (("S", -11.7, -9.7, 5.05, 5.65), ("N", -4.3, -6.3, 5.05, 5.65)):
        lo, hi = min(vf, vb_), max(vf, vb_)
        walls_seg(s, -26.2, -16.8, lo, hi, 3.15, 5.0, sides=face)
        walls_seg(s, -26.2, -16.8, lo, hi, 3.15, 5.0, sides="EW")
        s.roof_shed_v(-26.2, -16.8, lo, hi, hs if face == "S" else hb, hb if face == "S" else hs, over=0.18)
        for u in (-24.9, -22.9, -20.9, -18.9):
            win(s, ((-26.2, vf), (-16.8, vf)), (u+26.2)/9.4, 0.95, 3.5, 4.8, inside=(-21.5, -8))
    # pedimented entrance projections south and east; large 1/1 lower windows
    walls_seg(s, -22.5, -20.5, -13.0, -12.0, 0, 2.9, sides="SEW")
    s.roof_gable(-22.5, -20.5, -13.0, -12.0, 2.9, 3.85, axis="v", over=0.2)
    s.B.g.triangle("trim", _P(s.T(-22.65, -13.15), 2.9), _P(s.T(-20.35, -13.15), 2.9), _P(s.T(-21.5, -13.15), 3.95))
    door(s, ((-22.5, -13.0), (-20.5, -13.0)), 0.5, w=1.1, h1=2.45, inside=(-21.5, -8))
    walls_seg(s, -16.0, -15.0, -9.1, -6.9, 0, 2.9, sides="NES")
    s.roof_gable(-16.0, -15.0, -9.1, -6.9, 2.9, 3.85, axis="u", over=0.2)
    door(s, ((-15.0, -9.1), (-15.0, -6.9)), 0.5, w=1.1, h1=2.45, inside=(-21.5, -8))
    for u in (-25.6, -24.0, -19.0, -17.4):
        win(s, ((-27, -12), (-16, -12)), (u+27)/11, 1.25, 0.7, 2.55, inside=(-21.5, -8))
    for u in (-25.0, -21.5, -18.0):
        win(s, ((-27, -4), (-16, -4)), (u+27)/11, 1.25, 0.7, 2.55, inside=(-21.5, -8))
    # concrete-block garage: rolling doors with panel lines, west face
    for v in (-9.4, -6.6):
        door(s, ((-30, -11), (-30, -5)), (v+11)/6, w=2.1, h0=0.15, h1=2.55, mat="trim", inside=(-28.5, -8))
        a, b = s.T(-30, -11), s.T(-30, -5); old = _inside(s, (-28.5, -8))
        for hh in (0.75, 1.35, 1.95):
            s.B.poly(a, b, (v+11)/6, 2.1, [(-.5, hh-.04), (.5, hh-.04), (.5, hh+.04), (-.5, hh+.04)], "accent", 0.18)
        s.B.c = old
    s.band(-27, -16, -12, -4, 0, 0.5, mat="accent", off=0.07)
    s.band(-27, -16, -12, -4, 2.95, 3.22, mat="trim", off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m bottling plant, conical springhouse apex 5.9m/finial 6.2m from 30ft diameter and photo proportions; Overture ML height 4.83m is merged-mass average, not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
