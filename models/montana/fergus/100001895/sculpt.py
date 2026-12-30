#!/usr/bin/env python3
"""MANUAL bespoke: Draft Horse Barn, Fergus County Fairgrounds (100001895), 1917.
TEXT-ONLY: Photos PDF fetch returned the NPS not-digitized placeholder
(1965-byte PNG); sculpted from Section 7 text + photo-log captions only.
Evidence: 100'x56' gable-roofed one-story, poured concrete foundation,
variegated red structural clay tile, roof rises 7' at side elevations to
15'6" ridge, corrugated metal, two decorative metal ridge ventilators,
gable ends N/S, south facade false-front: 20' central bay with semicircular
parapet (~20' wide, rises ~8' above main wall face, header-brick coping)
framing fanlight (inner 4 triangular + outer 8 trapezoidal lights,
segmental-arch soldier/rowlock lintel), 18' flanking bays, heavy corner
pilasters >3' wide extending ~2' above wall face with stretcher capital,
stretcher coping between parapet and pilasters, two sliding white wood
doors >8' wide 7' tall, double British brace diagonal paneling, segmental
arch lintels with keystone, doors slide inward on metal track; rear north
gable: two 4-light awning windows ~4' apart centre, two sliding doors
(vertical paneling), wood frieze board + rake overhang; sides: overhanging
eaves, exposed rafter tails, fascia + wide frieze board as continuous
lintel, windows 1'8"x2'4" four-light awning deeply recessed, east 16 in
pairs (central pair elongated 4/4 double-hung office windows), west 10
south of entrance in pairs + 4 north evenly spaced, west entrance offset
~12' north, door ~2' wider than gable doors, double British brace.
FOOTPRINT: OSM rectangle 18.4x30.7m rotated 9.5deg vs text 17.1x30.5m;
footprint kept (width +1.3m flagged). Heights from text: side eave
7ft=2.13m + exposed foundation modelled 2.55m to frieze top, ridge
15.5ft=4.72m, parapet top 4.95m (7+8ft), pilasters 3.15m, ventilators
to ~5.65m total. Overture ML height 3.85 / manifest total 7.05 rejected
against explicit text dimensions (flagged).
Local: u along facade (ENE), v to rear (NNW); facade v=-15.35.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'c7999216-8a1b-4dec-b58c-fb2cfba16c57','version':2,
  'outline':[[-109.430187,47.08364],[-109.430254,47.083914],[-109.430492,47.083888],[-109.430426,47.083614],[-109.430187,47.08364]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100001895", "c7999216-8a1b-4dec-b58c-fb2cfba16c57"
A = math.radians(9.5); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V = 9.2, 15.35; EAVE, RIDGE = 2.55, 4.72

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [abs(u1-u0), h1-h0, abs(v1-v0)], yaw=-A)
    def beam(mat, u0, v0, h0, u1, v1, h1, w=0.09):
        # thin diagonal strip in a vertical plane (door braces, fanlight spokes)
        du, dv, dh = u1-u0, v1-v0, h1-h0; L = math.hypot(du, dv, dh) or 1
        # perpendicular in plane of face: use horizontal perp to (du,dv) if any
        pu, pv = (-dv, du); pl = math.hypot(pu, pv)
        if pl < 1e-6: pu, pv, pl = (1, 0, 1)
        pu, pv = pu/pl*w/2, pv/pl*w/2
        a = P(T(u0+pu, v0+pv), h0); bb = P(T(u0-pu, v0-pv), h0)
        c = P(T(u1-pu, v1-pv), h1); d = P(T(u1+pu, v1+pv), h1)
        g.quad(mat, a, bb, c, d)
    # walls + concrete foundation
    faces = {"south": S(-U, -V, U, -V), "east": S(U, -V, U, V),
             "north": S(U, V, -U, V), "west": S(-U, V, -U, -V)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.06)
    # gable roof, ridge along v, eave overhang; north gable wall, south hidden by parapet
    B.roof_quad("roof", (T(U+0.5, -V-0.3), EAVE), (T(U+0.5, V+0.45), EAVE),
                (T(0, V+0.45), RIDGE), (T(0, -V-0.3), RIDGE))
    B.roof_quad("roof", (T(-U-0.5, V+0.45), EAVE), (T(-U-0.5, -V-0.3), EAVE),
                (T(0, -V-0.3), RIDGE), (T(0, V+0.45), RIDGE))
    g.triangle("wall", P(T(-U, V), EAVE), P(T(U, V), EAVE), P(T(0, V), RIDGE))
    g.triangle("wall", P(T(U, -V), EAVE), P(T(-U, -V), EAVE), P(T(0, -V), RIDGE))
    box("accent", -0.14, 0.14, -V-0.3, V+0.45, RIDGE-0.05, RIDGE+0.1)  # ridge cap
    # frieze boards + fascia + rafter tails on sides, frieze on rear
    for name in ("east", "west", "north"):
        seg = faces[name]; B.strip(seg[0], seg[1], 2.32, EAVE, "trim", 0.09)
    for side in (1, -1):
        for i in range(26):
            v = -V + 0.6 + i*(2*V-1.2)/25
            box("trim", side*U, side*(U+0.48), v-0.06, v+0.06, EAVE-0.16, EAVE-0.02)
    # two ridge ventilators
    for v in (-8.0, 8.0):
        c = T(0, v)
        g.cylinder("accent", [c[0], RIDGE-0.05, -c[1]], 0.46, 0.8, segments=12)
        g.cone("accent", [c[0], RIDGE+0.72, -c[1]], 0.68, 0.5, segments=12)
        box("accent", -0.08, 0.08, v-0.08, v+0.08, RIDGE+1.15, RIDGE+1.42)

    def sliding_door(seg, t, w, brace=True, vertical=False):
        B.poly(seg[0], seg[1], t, w+0.16, [(-.5, 0.04), (.5, 0.04), (.5, 2.32), (-.5, 2.32)], "accent", 0.05)
        B.poly(seg[0], seg[1], t, w, [(-.5, 0.1), (.5, 0.1), (.5, 2.26), (-.5, 2.26)], "trim", 0.08)
        # face coordinates for braces
        n, L = B.outward(seg[0], seg[1])
        cx = seg[0][0] + (seg[1][0]-seg[0][0])*t; cy = seg[0][1] + (seg[1][1]-seg[0][1])*t
        # convert centre back to local uv (inverse rotation)
        cu = cx*EU[0] + cy*EU[1]; cv = cx*EV[0] + cy*EV[1]
        # direction along face in uv
        du = (seg[1][0]-seg[0][0])/L; dv = (seg[1][1]-seg[0][1])/L
        fu, fv = du*EU[0]+dv*EU[1], du*EV[0]+dv*EV[1]
        ou, ov = n[0]*EU[0]+n[1]*EU[1], n[0]*EV[0]+n[1]*EV[1]
        def pt(s, h): return (cu+fu*s+ou*0.13, cv+fv*s+ov*0.13, h)
        if brace:  # double British brace: X + centre cross (Union Jack)
            for s0, h0, s1, h1 in [(-w/2, 0.16, w/2, 2.2), (w/2, 0.16, -w/2, 2.2),
                                   (-w/2, 1.18, w/2, 1.18), (0, 0.16, 0, 2.2)]:
                a, bb = pt(s0, h0), pt(s1, h1)
                beam("accent", a[0], a[1], a[2], bb[0], bb[1], bb[2], 0.11)
        if vertical:
            for s in (-w/3, 0, w/3):
                a, bb = pt(s, 0.16), pt(s, 2.2)
                beam("accent", a[0], a[1], a[2], bb[0], bb[1], bb[2], 0.08)
        # segmental arch lintel: arc strip above door
        for i in range(9):
            ang = math.pi*i/8; s = math.cos(ang)*w/2; h = 2.34 + math.sin(ang)*0.34
            a = pt(s, h); box("accent", a[0]-0.16, a[0]+0.16, a[1]-0.07, a[1]+0.07, h-0.09, h+0.09)
    def at(u0, u1, u): return (u-u0)/(u1-u0)

    # --- south facade ---
    seg = faces["south"]
    B.strip(seg[0], seg[1], EAVE, EAVE+0.16, "wall", 0.14)          # stretcher coping
    B.strip(seg[0], seg[1], 2.42, 2.52, "accent", 0.16)              # door track
    sliding_door(seg, at(-U, U, -5.6), 2.55)
    sliding_door(seg, at(-U, U, 5.6), 2.55)
    for u in (-8.55, 8.55):                                          # corner pilasters
        box("wall", u-0.55, u+0.55, -V-0.42, -V+0.25, 0, 3.15)
        box("wall", u-0.68, u+0.68, -V-0.5, -V+0.25, 2.82, 3.0)      # capital course
        box("trim", u-0.62, u+0.62, -V-0.48, -V+0.25, 3.15, 3.28)    # cap
    # semicircular parapet, central bay u[-3.05,3.05], base EAVE top 4.95
    outline = [(-0.5, EAVE)]
    for i in range(17):
        ang = math.pi - math.pi*i/16
        outline.append((0.5*math.cos(ang), EAVE + 2.4*math.sin(ang)**0.92))
    outline.append((0.5, EAVE))
    B.poly(seg[0], seg[1], 0.5, 6.1, outline, "wall", 0.22)
    B.poly(seg[0], seg[1], 0.5, 6.1, outline, "wall", -0.25)         # back face
    for i in range(17):                                              # header coping along arc
        ang = math.pi - math.pi*i/16
        u = 3.05*math.cos(ang); h = EAVE + 2.4*math.sin(ang)**0.92
        box("accent", u-0.2, u+0.2, -V-0.34, -V+0.3, h-0.05, h+0.13)
    # fanlight: semicircle glass + radial spokes + two rows of lights
    fan = [(-0.5, 3.05)]
    for i in range(13):
        ang = math.pi - math.pi*i/12
        fan.append((0.5*math.cos(ang), 3.05 + 1.32*math.sin(ang)))
    fan.append((0.5, 3.05))
    B.poly(seg[0], seg[1], 0.5, 2.95, fan, "accent", 0.30)
    for i in range(9):
        ang = math.pi*i/8
        beam("trim", 0, -V-0.36, 3.08, 1.42*math.cos(ang), -V-0.36, 3.08+1.3*math.sin(ang), 0.07)
    for i in range(13):                                              # inner arc (row divider)
        ang = math.pi*i/12
        u = 0.78*math.cos(ang); h = 3.08 + 0.72*math.sin(ang)
        box("trim", u-0.09, u+0.09, -V-0.4, -V-0.3, h-0.05, h+0.05)
    box("trim", -1.55, 1.55, -V-0.4, -V-0.28, 2.94, 3.08)            # fanlight sill
    for i in range(9):                                               # segmental lintel under fanlight
        ang = math.pi*i/8; u = 1.55*math.cos(ang); h = 2.78 + 0.2*math.sin(ang)
        box("accent", u-0.17, u+0.17, -V-0.36, -V-0.2, h-0.08, h+0.08)

    # --- rear north ---
    seg = faces["north"]
    sliding_door(seg, at(U, -U, -5.6), 2.55, brace=False, vertical=True)
    sliding_door(seg, at(U, -U, 5.6), 2.55, brace=False, vertical=True)
    for u in (-0.62, 0.62):
        B.rect(seg[0], seg[1], at(U, -U, u), 0.55, 1.62, 2.34, mat="accent", trim=True, mullions=1)

    # --- side windows ---
    def side_win(seg, v, tall=False):
        h0, h1 = (1.05, 2.34) if tall else (1.62, 2.34)
        B.rect(seg[0], seg[1], at(-V, V, v) if seg is faces["east"] else at(V, -V, v),
               0.55, h0, h1, mat="accent", trim=True, mullions=1)
    seg = faces["east"]   # 16 windows in pairs; central pair = office 4/4
    east_vs = []
    for pair_c in (-12.6, -9.4, -6.2, -3.0, 5.4, 8.6, 11.8):
        east_vs += [pair_c-0.62, pair_c+0.62]
    for v in east_vs:
        side_win(seg, v)
    side_win(seg, 1.45, tall=True); side_win(seg, 2.7, tall=True)    # office pair at cross alley
    seg = faces["west"]   # 10 south of entrance in pairs + 4 north
    for pair_c in (-12.6, -9.4, -6.2, -3.0, -0.2):
        side_win(seg, pair_c-0.62); side_win(seg, pair_c+0.62)
    for v in (7.6, 10.0, 12.4, 14.2):
        side_win(seg, v)
    sliding_door(seg, at(V, -V, 3.66), 3.15)                         # west entrance, wider door
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Draft Horse Barn, Fergus County Fairgrounds", GERS, B,
      [0.58, 0.30, 0.24, 1], [0.46, 0.47, 0.46, 1], [0.20, 0.22, 0.25, 1], EAVE, 6.14,
      "Manual bespoke, TEXT-ONLY (Photos PDF = NPS not-digitized placeholder). "
      "S7 dimensions: 56x100ft, eave 7ft, ridge 15.5ft, semicircular parapet+fanlight, "
      "corner pilasters, white double-British-brace sliding doors, 16E/14W barn sash, "
      "2 ridge ventilators. Footprint 18.4x30.7m vs text 17.1x30.5m kept, flagged. "
      "No generator, no photo textures.", texture="brick")
