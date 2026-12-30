#!/usr/bin/env python3
"""MANUAL bespoke: Charlie and Nancy Russell Honeymoon Cabin (05001408), 1887.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: small rectangular FRONT-GABLED cabin facing tracks west (WNW in
footprint axes); lean-to shed kitchen addition rear (east); asphalt shingles
main roof, rolled roofing shed; two metal pipes from ridge (centre + east
end); dark-brown stained original BOARD-AND-BATTEN siding; modern concrete
foundation; facade centred wood-panelled door flanked by single 2-over-2
double-hung windows, door/trim/frames/muntins white; north elevation: 2-over-2
in east half of gabled portion + one-light fixed window in west half of lean-to
north wall (photo p.5 confirms both); rear five-panel door at west end of
lean-to SOUTH wall (photo p.7), south main wall blank, lean-to east wall blank
(photo p.9). Text's closing 'north elevation contains no fenestration' contradicts
its own preceding sentence + p.5; read as south main wall (photo-confirmed).
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon ~9.6x9.5m near-square. Depth
(WNW-ESE) 9.6m fits main+lean-to, but width 9.5m is ~2x the cabin: photo p.3
door+2 windows span ~4.4m. Model is 4.4m wide centred laterally on footprint;
true lateral offset within polygon unknown. Heights by photo proportion
(eave 2.75, ridge 4.85); Overture has no height, manifest 5.0/6.72 generic
rejected. Local: u WNW->ESE (front u=-4.8), v SSW->NNE.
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
 {'gersId':'baa51687-9d04-45a8-ab1c-9aaa13f02cd3','version':1,
  'outline':[[-111.698811,47.269817],[-111.698844,47.269734],[-111.698721,47.269712],[-111.698688,47.269795],[-111.698811,47.269817]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "05001408", "baa51687-9d04-45a8-ab1c-9aaa13f02cd3"
EU = (0.968, -0.250)   # toward ESE (rear)
EV = (0.262, 0.965)    # toward NNE
YAW = math.atan2(-EU[1], EU[0])
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 2.75, 4.85
W = 2.2  # half width

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    # foundation (modern concrete) main+lean, slightly proud
    lbox("trim", -4.85, 4.85, -W-0.06, W+0.06, 0, 0.45)
    # main block walls u -4.8..2.2
    faces = {"front": S(-4.8, -W, -4.8, W), "north": S(-4.8, W, 2.2, W),
             "south": S(2.2, -W, -4.8, -W), "rear_gable_wall": S(2.2, W, 2.2, -W)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.4, 0)
    # lean-to u 2.2..4.8: east wall 2.25 high, side walls trapezoidal to 3.0 at main
    e = S(4.8, W, 4.8, -W); B.wall(e[0], e[1], 2.25, "wall", 0.4, 0)
    for v, sgn in [(W, 1), (-W, -1)]:
        a, bb = T(2.2, v), T(4.8, v)
        n = [sgn*EV[0], sgn*EV[1]]
        g.quad("wall", P(a, 0.4), P(bb, 0.4), P(bb, 2.25), P(a, 3.0),
               u=1.2, v=1.1, normal=[n[0], 0, -n[1]])
    # board-and-batten: vertical battens as geometry on front/north/south/lean
    def battens(seg, h1, step=0.44):
        n, L = B.outward(seg[0], seg[1])
        k = int(L/step)
        for i in range(k+1):
            B.poly(seg[0], seg[1], i/k, 0.09, [(-.5,0.45),(.5,0.45),(.5,h1),(-.5,h1)], "wall", 0.045)
    battens(faces["front"], EAVE); battens(faces["north"], EAVE)
    battens(faces["south"], EAVE); battens(e, 2.25)
    battens(S(2.2, W, 4.8, W), 2.45); battens(S(4.8, -W, 2.2, -W), 2.45)
    # main gable roof, ridge along u, overhangs; gable triangles front/rear
    for sgn in (1, -1):
        B.roof_quad("roof", (T(-5.05, sgn*(W+0.28)), EAVE), (T(2.45, sgn*(W+0.28)), EAVE),
                    (T(2.45, 0), RIDGE), (T(-5.05, 0), RIDGE))
    for u in (-4.8, 2.2):
        g.triangle("wall", P(T(u, -W), EAVE), P(T(u, W), EAVE), P(T(u, 0), RIDGE))
        # gable battens (short verticals, heights follow slope approx)
        seg = S(u, -W, u, W)
        for i in range(1, 10):
            v = -W + i*(2*W/10); h = RIDGE - (RIDGE-EAVE)*abs(v)/W
            B.poly(seg[0], seg[1], i/10, 0.09, [(-.5,EAVE),(.5,EAVE),(.5,h-0.05),(-.5,h-0.05)], "wall", 0.045)
    # lean-to shed roof (rolled roofing), slopes down to east, fascia
    B.roof_quad("roof", (T(2.15, -W-0.22), 2.95), (T(2.15, W+0.22), 2.95),
                (T(4.92, W+0.22), 2.3), (T(4.92, -W-0.22), 2.3))
    B.strip(*S(5.0, W+0.22, 5.0, -W-0.22), 2.08, 2.3, "wall", 0)
    # two metal ridge pipes: centre + east end of gable
    for u in (-1.3, 2.0):
        c = T(u, 0); g.cylinder("accent", [c[0], RIDGE-0.1, -c[1]], 0.055, 0.62, segments=8)
    # facade: centred white panelled door flanked by 2-over-2 windows (p.3)
    f = faces["front"]
    def white_door(seg, t, w=0.92):
        B.poly(seg[0], seg[1], t, w+0.22, [(-.5, 0.42), (.5, 0.42), (.5, 2.52), (-.5, 2.52)], "trim", 0.06)
        B.poly(seg[0], seg[1], t, w, [(-.5, 0.45), (.5, 0.45), (.5, 2.45), (-.5, 2.45)], "trim", 0.09)
        for h0, h1 in [(0.62, 1.05), (1.18, 1.55), (1.68, 2.28)]:  # panel mouldings
            B.poly(seg[0], seg[1], t, w*0.66, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.105)
            B.poly(seg[0], seg[1], t, w*0.56, [(-.5, h0+0.05), (.5, h0+0.05),
                   (.5, h1-0.05), (-.5, h1-0.05)], "trim", 0.115)
    white_door(f, 0.5)
    B.steps(f[0], f[1], 0.5, w=1.15, top=0.45, n=2)
    for t in (0.185, 0.815):
        B.rect(f[0], f[1], t, 0.82, 1.05, 2.42, mullions=1)
    # north: main 2-over-2 east half; lean-to one-light fixed, west half (p.5)
    nseg = faces["north"]
    B.rect(nseg[0], nseg[1], (0.9+4.8)/7.0, 0.82, 1.05, 2.42, mullions=1)
    ln = S(2.2, W, 4.8, W)
    B.rect(ln[0], ln[1], 0.30, 0.85, 1.45, 2.05, mullions=0)
    # south: rear five-panel door west end of lean-to (p.7); main south blank
    ls = S(4.8, -W, 2.2, -W)
    white_door(ls, (4.8-2.85)/2.6, w=0.88)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Russell, Charlie and Nancy, Honeymoon Cabin", GERS, B,
        [0.23, 0.16, 0.11, 1], [0.30, 0.29, 0.28, 1], [0.13, 0.15, 0.17, 1],
        EAVE, 5.37,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Dark-brown board-and-batten (battens as geometry), front gable ridge 4.85m eave 2.75m by photo proportion, lean-to shed kitchen rear, white panelled doors/2-over-2 windows, concrete foundation, 2 ridge pipes (total 5.37 incl pipes). FOOTPRINT FLAG: polygon 9.6x9.5m near-square, cabin 9.6 deep x 4.4 wide centred laterally, offset unknown. No generator, no photo textures.",
        texture="none")
