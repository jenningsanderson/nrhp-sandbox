#!/usr/bin/env python3
"""MANUAL bespoke: Boulder Hot Springs Hotel (79001403), Boulder MT.
Read S7 + Photos pp.1,3,5,7,9,11,13,15 (captions 2,4,6,8,10) + contact
sheet of all odd pages. Modeled in 1910 Spanish Colonial Revival stucco
form (exterior 'essentially unchanged since 1910'), NOT 1890s white
clapboard Queen Anne pointed-spire form (photo p.3). Evidence: L-plan
original enveloping 1883 core, wood frame stone foundation, east side four
gables w/ 4,2,2,4 third-floor windows, 1/1 sash, four-story bell tower
(text: NW corner; captions say north+east sides - orientation conflict
flagged, tower placed at NE corner of original block between principal
facades), balconies at tower windows + 2nd-floor sun decks N/E, long
veranda N+E turned columns later stuccoed 1/3 up w/ arched Moorish
openings, 1909-10 second structure to east at lower elevation connected
by veranda extension, curved dormers, pressed-iron coping end walls,
coarse dashed stucco, balloon dome replacing spire, composition shingle
roof. Bath house/plunge/barn/stables are contributing complex buildings,
NOT modeled. FOOTPRINT FLAG MAJOR: Microsoft ML polygon 91.5x61.8m,
2623m2 diagonal merged band (hotel+bathhouse+grounds); model is evidence
form ~48m long E-W centered in that band, principal facade north.
ORIENTATION: text east/west appears systematically mirrored vs photo
captions (p.3/p.9 north+east, p.5 north+west) and compositions; model
follows captions/photos: original block east w/ tower at its NE corner,
1910 wing west. Text-vs-caption conflict flagged in REVIEW.. Heights: original eave 10.5m, ridge 14.6m,
dome top 16.9m (manifest total 15.91, ML height 5.8 rejected).
Local u = script axis (text-east), mapped to world west; v = north.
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
 {'gersId':'9f22a359-8f0a-4d8b-bdfd-435c032e6d83','version':4,
  'outline':[[-112.094864,46.199703],[-112.094733,46.199681],[-112.094741,46.19972],[-112.095829,46.199904],[-112.095903,46.199694],[-112.095753,46.199669],[-112.095731,46.199732],[-112.095599,46.19971],[-112.09569,46.199452],[-112.095552,46.199429],[-112.09554,46.199461],[-112.095497,46.199466],[-112.095427,46.199666],[-112.09534,46.199651],[-112.0953,46.199461],[-112.095175,46.199474],[-112.095124,46.199619],[-112.095082,46.199612],[-112.095166,46.199373],[-112.094995,46.199345],[-112.094945,46.199416],[-112.094733,46.19938],[-112.094716,46.19943],[-112.094751,46.199436],[-112.094757,46.199418],[-112.094858,46.199435],[-112.09488,46.199539],[-112.094923,46.199535],[-112.094864,46.199703]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001403", "9f22a359-8f0a-4d8b-bdfd-435c032e6d83"
EAVE, TOTAL = 10.5, 16.9
EU = (-1.0, 0.0); EV = (0.0, 1.0)  # script +u (east wing in text) maps west: captions/photos preferred, see docstring
YAW = 0.0
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def panel(cu, cv, du, dv, w, h0, h1, mat="accent", off=0.07, outline=None):
        # panel centered (cu,cv) in uv, width along (du,dv), offset along normal (-dv,du)?? caller gives normal via off sign on perp
        nu, nv = -dv, du
        o = outline or [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)]
        pts3 = []
        for s, h in o:
            u = cu + du*s*w + nu*off; v = cv + dv*s*w + nv*off
            p = T(u, v); pts3.append([p[0], h, -p[1]])
        cen = [sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            g.triangle(mat, cen, pts3[i], pts3[(i+1) % len(pts3)])
    def win_ne(u, v, h0, h1, w=1.0, mat="accent"):
        panel(u, v, 1, 0, w+0.22, h0-0.07, h1+0.07, "trim", 0.05)
        panel(u, v, 1, 0, w, h0, h1, mat, 0.08)
        panel(u, v, 1, 0, 0.07, h0, h1, "trim", 0.10)
        panel(u, v, 1, 0, w, (h0+h1)/2-0.04, (h0+h1)/2+0.04, "trim", 0.10)
    def win_sw(u, v, h0, h1, w=1.0):
        panel(u, v, -1, 0, w+0.22, h0-0.07, h1+0.07, "trim", 0.05)
        panel(u, v, -1, 0, w, h0, h1, "accent", 0.08)
    def win_end(u, v, h0, h1, sign, w=1.0):
        panel(u, v, 0, sign, w+0.22, h0-0.07, h1+0.07, "trim", -0.05)
        panel(u, v, 0, sign, w, h0, h1, "accent", -0.08)
    def block(u0, u1, v0, v1, h, h0=0.0):
        # NE, SW, NW-end, SE-end walls
        panel((u0+u1)/2, v1, 1, 0, u1-u0, h0, h, "wall", 0)
        panel((u0+u1)/2, v0, -1, 0, u1-u0, h0, h, "wall", 0)
        panel(u0, (v0+v1)/2, 0, -1, v1-v0, h0, h, "wall", 0)
        panel(u1, (v0+v1)/2, 0, 1, v1-v0, h0, h, "wall", 0)
        panel((u0+u1)/2, v1, 1, 0, u1-u0, 0, 0.7, "trim", 0.06)   # stone base NE
    def slab(u0, u1, v0, v1, h0, h1, mat="trim"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def roof_gable(u0, u1, v0, v1, eave, top, over=0.45):
        vm = (v0+v1)/2
        for (a, bb, c, d) in [((u0-over, v1+over, eave), (u1+over, v1+over, eave), (u1+over, vm, top), (u0-over, vm, top)),
                              ((u1+over, v0-over, eave), (u0-over, v0-over, eave), (u0-over, vm, top), (u1+over, vm, top))]:
            g.quad("roof", P(T(a[0], a[1]), a[2]), P(T(bb[0], bb[1]), bb[2]),
                   P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=5, v=2)
        for u in (u0, u1):  # stucco gable ends w/ coping
            panel(u, vm, 0, 1 if u == u1 else -1, v1-v0, eave, eave, "wall", 0,
                  outline=[(-.5, eave), (.5, eave), (0, top)])
    def roof_hip(u0, u1, v0, v1, eave, top, inset=4.5, over=0.45):
        vm = (v0+v1)/2
        quads = [((u0-over, v1+over), (u1+over, v1+over), (u1-inset, vm), (u0+inset, vm)),
                 ((u1+over, v0-over), (u0-over, v0-over), (u0+inset, vm), (u1-inset, vm))]
        for a, bb, c, d in quads:
            g.quad("roof", P(T(*a), eave), P(T(*bb), eave), P(T(*c), top), P(T(*d), top), u=5, v=2)
        for (a, bb, c) in [((u1+over, v1+over), (u1+over, v0-over), (u1-inset, vm)),
                           ((u0-over, v0-over), (u0-over, v1+over), (u0+inset, vm))]:
            g.triangle("roof", P(T(*a), eave), P(T(*bb), eave), P(T(*c), top))
    # --- original block (NW) + east wing (SE, lower) ---
    block(-23, -3, -6, 6, EAVE)
    roof_gable(-23, -3, -6, 6, EAVE, 14.6)
    block(2, 25, -5.5, 5.5, 9.2, h0=-0.8)
    roof_hip(2, 25, -5.5, 5.5, 9.2, 12.4)
    slab(2, 25, 5.5, 5.75, 8.85, 9.2, "trim")
    # curved wall dormers on original NE facade: 4-window gablets (photos pp.9,11)
    for cu in (-19.5, -12.5):
        outline = [(-.5, 7.6), (.5, 7.6), (.5, 11.2), (.32, 12.6), (0, 13.3),
                   (-.32, 12.6), (-.5, 11.2)]
        panel(cu, 6.0, 1, 0, 6.2, 7.6, 13.3, "wall", 0.35, outline=outline)
        for i in range(4):
            win_ne(cu-2.1+i*1.4, 6.35, 8.3, 10.35, w=0.95)
            # shift windows onto dormer front
        slab(cu-3.3, cu+3.3, 5.2, 6.55, 7.35, 7.6, "roof")
    # smaller dormers between/ends + east wing dormers
    for cu, v, eave in [(-16, 6.0, EAVE), (-6.5, 6.0, EAVE), (8, 5.5, 9.2), (18, 5.5, 9.2)]:
        panel(cu, v, 1, 0, 2.2, eave-0.2, eave+1.7, "wall", 0.3,
              outline=[(-.5, eave-0.2), (.5, eave-0.2), (.5, eave+0.9), (0, eave+1.7), (-.5, eave+0.9)])
        win_ne(cu, v+0.3, eave+0.05, eave+1.05, w=0.85)
    # windows: original NE 2nd floor under dormers, east wing NE two floors
    for u in (-21, -18, -15, -12, -9, -6):
        win_ne(u, 6.0, 4.6, 6.9)
    for u in (5, 8.5, 12, 15.5, 19, 22.5):
        win_ne(u, 5.5, 5.2, 7.4); win_ne(u, 5.5, 1.6, 3.9)
    for u in (-20, -16, -12, -8, 6, 11, 16, 21):   # SW rear, plainer
        win_sw(u, -6.0 if u < 0 else -5.5, 4.6, 6.8)
        win_sw(u, -6.0 if u < 0 else -5.5, 1.5, 3.7)
    for v in (-3, 0, 3):                            # NW gable end
        win_end(-23, v, 4.6, 6.9, -1); win_end(-23, v, 1.5, 3.8, -1)
    win_end(-23, 0, 11.2, 12.6, -1, w=0.9)
    for v in (-2.5, 2.5):                           # SE end east wing
        win_end(25, v, 5.2, 7.4, 1); win_end(25, v, 1.6, 3.9, 1)
    # --- bell tower between blocks at principal corner, balloon dome ---
    block(-3.2, 2.2, 0.8, 6.4, 12.6)
    slab(-3.7, 2.7, 0.3, 6.9, 12.6, 13.0, "trim")   # belfry eave
    for h0 in (4.4, 7.6, 10.4):                    # tower windows NE + balconies
        win_ne(-0.5, 6.4, h0, h0+1.9, w=1.0)
        slab(-1.9, 0.9, 6.4, 7.35, h0-0.18, h0, "trim")
        panel(-0.5, 7.35, 1, 0, 2.8, h0, h0+0.75, "accent", 0.03)
    win_end(2.2, 3.6, 10.4, 12.3, 1, w=1.0)
    win_end(-3.2, 3.6, 10.4, 12.3, -1, w=1.0)
    c = T(-0.5, 3.6)
    g.sphere("roof", [c[0], 14.55, -c[1]], 2.65, y_scale=0.88, segments=20, rings=10)
    g.cylinder("accent", [c[0], TOTAL-0.15, -c[1]], 0.035, 1.7, segments=6)  # flagpole
    # --- long veranda NE: stucco piers, arched openings, flat roof ---
    slab(-23.5, 25.5, 5.4, 8.6, 3.85, 4.12, "roof")
    slab(-23.5, 25.5, 8.35, 8.6, 0, 1.15, "wall")   # stuccoed lower third
    u = -23.0
    while u < 25.0:
        slab(u-0.32, u+0.32, 8.05, 8.6, 0, 3.85, "wall")      # pier
        # arched dark opening between piers
        outline = [(-.5, 1.15), (.5, 1.15), (.5, 2.9)]
        for i in range(1, 7):
            ang = math.pi*i/7
            outline.append((0.5*math.cos(ang), 2.9+0.62*math.sin(ang)))
        outline.append((-.5, 2.9))
        if u+3.4 <= 25.2:
            panel(u+1.7, 8.32, 1, 0, 2.75, 1.15, 3.52, "accent", 0.02, outline=outline)
        u += 3.4
    # central entrances NE (original + east wing) behind veranda
    win_ne(-13, 6.0, 0.4, 3.4, w=1.9); win_ne(13.5, 5.5, 0.0, 3.2, w=1.9)
    # 2nd-floor sun-deck balconies NE
    for cu, v in [(-13, 6.0), (13.5, 5.5)]:
        slab(cu-3.2, cu+3.2, v, v+1.5, 4.12, 4.32, "trim")
        panel(cu, v+1.5, 1, 0, 6.4, 4.32, 5.15, "accent", 0.03)
    # chimneys
    for u, v, h in [(-20, 0, 15.2), (-8, 0, 15.2), (20, 0, 13.0)]:
        slab(u-0.45, u+0.45, v-0.45, v+0.45, h-1.6, h, "wall")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Boulder Hot Springs Hotel", GERS, B,
        [0.87, 0.79, 0.66, 1], [0.38, 0.34, 0.30, 1], [0.28, 0.32, 0.36, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7 + Photos pp.3,5,9,11,15 viewed; 1910 stucco Spanish Colonial Revival form. Original block curved 4-window dormers, bell tower balloon dome, east wing lower, arched stucco veranda NE, sun-deck balconies. Eave 10.5m dome 16.9m. ML footprint 91x62m merged complex - evidence form E-W centered, captions/photos orientation, major mismatch flagged; bathhouse/plunge/barn not modeled. No generator, no photo textures.",
        texture="stucco")
