#!/usr/bin/env python3
"""MANUAL bespoke: Collins, Timothy Edwards, Mansion (80002402), Great Falls, 1891 Queen Anne.
Read S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10; interiors 11-19 viewed in contact sheet).
Evidence: detached 3.5-story Queen Anne, steeply pitched hip roof, dormers align with bay
windows below, hipped extensions N+S on axis, ashlar string course encircles building,
sweeping 100-ft verandah from south entrance to east bay window, soaring paneled brick
chimneys, L-shaped porch, red stone foundation rising 4-5ft, 50x40ft foundation, first two
zones brick now cream stucco, tile shingles/clapboard upper zones, porte-cochere south side,
attic gables varied. Photo p.1 (1937 Tribune): curved verandah SE, balustrade+round columns,
diamond-pane bay window above verandah, balustraded balcony dormer with arched window above
bay, large gabled dormer with arched window left, two tall brick chimneys, flat porte-cochere
left. P.5 SW corner: curved verandah, round oculus window 2nd floor, gabled dormer arched,
porte-cochere behind, basement round openings in porch base, steps. P.3 NW corner: plain
stucco N/W elevations, string course, tall chimneys, small north porch/bay, irregular windows.
Servant's quarters (30x40ft, south) is a separate contributing building - NOT modeled;
only matched main house. Footprint 20.8x23.2m incl. verandah/porte-cochere outline vs
50x40ft (15.2x12.2m) foundation: core inset to foundation size, verandah wraps S+E to
footprint edges, porte-cochere fills south protrusion. Heights by photo proportion/story
count (foundation 1.4 + 2 tall zones + attic): eave 8.6, ridge 12.4, chimneys 13.6;
Overture ML height 4.82 rejected as main-block fragment (flagged). Principal facade south
(2nd Ave NW) + east bay/verandah return."""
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
 {'gersId':'534cfb90-8c9a-480e-b5ac-573839a27d05','version':2,
  'outline':[[-111.329684,47.510086],[-111.329681,47.509921],[-111.329601,47.509922],[-111.3296,47.509878],[-111.329514,47.509879],[-111.329515,47.509915],[-111.329407,47.509916],[-111.32941,47.510088],[-111.329684,47.510086]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002402", "534cfb90-8c9a-480e-b5ac-573839a27d05"
EAVE, RIDGE = 8.6, 12.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -8.6, 6.6, -5.4, 6.8   # 15.2 x 12.2 m foundation
    S = ([X0, Y0], [X1, Y0]); E = ([X1, Y0], [X1, Y1]); N = ([X1, Y1], [X0, Y1]); W = ([X0, Y1], [X0, Y0])
    for seg in (S, E, N, W):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.4, "roof", 0.10)        # red stone foundation
        B.strip(seg[0], seg[1], 4.75, 5.05, "trim", 0.13)    # ashlar string course
        B.strip(seg[0], seg[1], 8.25, EAVE, "trim", 0.16)    # cornice
    # east bay window projection (two-story, under balcony dormer)
    bay = [([X1, -4.6], [8.3, -3.6]), ([8.3, -3.6], [8.3, -0.4]), ([8.3, -0.4], [X1, 0.6])]
    for seg in bay:
        B.wall(seg[0], seg[1], 7.9, "wall"); B.strip(seg[0], seg[1], 0, 1.4, "roof", 0.08)
        B.strip(seg[0], seg[1], 4.75, 5.05, "trim", 0.10)
    B.rect(bay[1][0], bay[1][1], 0.5, 2.2, 5.35, 7.55, mullions=2)   # diamond-pane bay window
    B.rect(bay[1][0], bay[1][1], 0.5, 2.0, 1.9, 4.3, mullions=2)
    B.rect(bay[0][0], bay[0][1], 0.5, 0.9, 5.5, 7.4); B.rect(bay[2][0], bay[2][1], 0.5, 0.9, 5.5, 7.4)
    B.rect(bay[0][0], bay[0][1], 0.5, 0.9, 2.0, 4.2); B.rect(bay[2][0], bay[2][1], 0.5, 0.9, 2.0, 4.2)
    # north hipped entrance extension
    B.box("wall", -2.2, 1.2, Y1, 8.7, 0, 4.6); B.box("roof", -2.2, 1.2, Y1, 8.7, 0, 1.2)
    B.hip(-2.2, 1.2, Y1 - 0.2, 8.7, 4.6, 6.0, 1.2)
    nf = ([-2.2, 8.7], [1.2, 8.7]); B.door(nf[0], nf[1], 0.5, w=1.2, h0=1.35, h1=3.9)
    B.steps(nf[0], nf[1], 0.5, w=2.0, top=1.3, n=4)
    # steep hip roof over core
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, 4.6, over=0.45)
    # dormers: south large gabled (arched), west gabled, north small
    def dormer(cx, cy, face, w=2.4):
        # face segment for window; box body + gable cap oriented by face dir
        a, bb = face; n, L = B.outward(a, bb)
        B.box("wall", cx - w/2, cx + w/2, cy - w/2, cy + w/2, EAVE - 0.6, 10.7)
        # gable roof: ridge along outward normal
        yaw = math.atan2(-n[1], n[0])
        # two slabs as boxes rotated is crude; use hip cap instead (steep)
        B.hip(cx - w/2, cx + w/2, cy - w/2, cy + w/2, 10.7, 11.9, w/2 - 0.1, over=0.22)
        B.arch(a, bb, 0.5, 1.15, 8.95, 10.65)
    dormer(-4.5, Y0 + 0.7, ([-5.7, Y0 - 0.55], [-3.3, Y0 - 0.55]), 2.4)
    dormer(2.8, Y0 + 0.7, ([1.6, Y0 - 0.55], [4.0, Y0 - 0.55]), 2.4)
    dormer(X0 + 0.7, 2.5, ([X0 - 0.55, 3.7], [X0 - 0.55, 1.3]), 2.4)
    dormer(-3.5, Y1 - 0.7, ([-2.3, Y1 + 0.55], [-4.7, Y1 + 0.55]), 2.2)
    # east balcony dormer over bay: platform, balustrade, gabled dormer behind
    B.box("trim", 6.4, 9.3, -4.7, 0.7, 7.75, 7.95)
    for (a, bb) in [([9.3, -4.7], [9.3, 0.7]), ([6.4, -4.7], [9.3, -4.7]), ([9.3, 0.7], [6.4, 0.7])]:
        B.strip(a, bb, 8.75, 8.9, "trim", 0.0)
        nn, L = B.outward(a, bb); cnt = max(3, int(L / 0.28))
        for i in range(cnt):
            t = (i + 0.5) / cnt; x = a[0] + (bb[0]-a[0])*t; y = a[1] + (bb[1]-a[1])*t
            B.box("trim", x-0.04, x+0.04, y-0.04, y+0.04, 7.95, 8.75)
    dormer(6.9, -2.0, ([8.15, -3.2], [8.15, -0.8]), 2.4)
    # verandah: south + east strips + curved SE corner (arc centre at bay/core corner)
    B.box("roof", X0 - 0.4, 6.6, -8.8, Y0, 0, 1.35)          # porch base south
    B.box("roof", 6.6, 10.3, Y0, 3.6, 0, 1.35)               # porch base east
    B.box("roof", X0 - 0.5, 6.7, -8.9, Y0 + 0.1, 4.55, 4.78) # verandah roof south
    B.box("roof", 6.6, 10.4, Y0, 3.7, 4.55, 4.78)            # verandah roof east
    # curved corner slabs (segment quads)
    cc = (6.6, Y0)
    for i in range(6):
        a0 = -math.pi/2 + i * math.pi/12; a1 = -math.pi/2 + (i+1) * math.pi/12
        p = lambda r, a: [cc[0] + r*math.cos(a), cc[1] + r*math.sin(a)]
        for h0, h1, mat in [(0, 1.35, "roof"), (4.55, 4.78, "roof")]:
            g.quad(mat, P(p(3.7, a0), h0), P(p(3.7, a1), h0), P(p(3.7, a1), h1), P(p(3.7, a0), h1))
            g.quad(mat, P(p(0.2, a0), h1), P(p(3.8, a0), h1), P(p(3.8, a1), h1), P(p(0.2, a1), h1), normal=[0,1,0])
    # columns + balustrade along south, arc, east
    def rail(a, bb, gap=None):
        B.strip(a, bb, 2.25, 2.42, "trim", 0.0)
        nn, L = B.outward(a, bb); cnt = max(2, int(L / 0.30))
        for i in range(cnt):
            t = (i + 0.5) / cnt
            if gap and gap[0] < t < gap[1]: continue
            x=a[0]+(bb[0]-a[0])*t; y=a[1]+(bb[1]-a[1])*t; B.box("trim", x-0.045, x+0.045, y-0.045, y+0.045, 1.35, 2.25)
    for x in (-8.7, -5.5, -2.2, 1.2, 4.4, 6.6):
        B.column(x, -8.55, 1.35, 4.55, r=0.17)
    for y in (-2.0, 0.8, 3.4):
        B.column(10.05, y, 1.35, 4.55, r=0.17)
    for i in range(4):
        a = -math.pi/2 + i * math.pi/8
        B.column(cc[0] + 3.45*math.cos(a), cc[1] + 3.45*math.sin(a), 1.35, 4.55, r=0.17)
    rail([-8.7, -8.55], [6.6, -8.55], gap=(0.44, 0.60))
    rail([10.05, -2.0], [10.05, 3.4]); rail([10.05, -5.4], [10.05, -2.0])
    # south entrance door + steps through verandah
    B.door(S[0], S[1], 0.52, w=1.5, h0=1.35, h1=4.1, double=True)
    B.steps([-2.2, -8.8], [1.2, -8.8], 0.5, w=2.6, top=1.3, n=4)
    # porte-cochere south (footprint protrusion): flat roof on columns
    for x, y in [(-3.9, -12.6), (2.1, -12.6), (-3.9, -9.2), (2.1, -9.2)]:
        B.column(x, y, 0, 4.35, r=0.18)
    B.box("roof", -4.3, 2.5, -13.0, -8.8, 4.35, 4.62)
    B.hip(-4.3, 2.5, -13.0, -8.8, 4.62, 5.15, 1.6, over=0.15)
    # windows: south/east behind verandah + upper; west/north plain (NW photo)
    for t in (0.14, 0.30, 0.72, 0.88):
        B.rect(S[0], S[1], t, 1.15, 1.95, 4.25); B.rect(S[0], S[1], t, 1.15, 5.45, 7.85)
    B.disc(S[0], S[1], 0.93, 0.65, 6.6, mat="accent", ring=True)   # oculus (p.5)
    for t in (0.62, 0.80, 0.94):
        B.rect(E[0], E[1], t, 1.1, 1.95, 4.25); B.rect(E[0], E[1], t, 1.1, 5.45, 7.85)
    for t in (0.18, 0.42, 0.78):
        B.rect(W[0], W[1], t, 1.05, 5.5, 7.8)
    for t in (0.30, 0.62):
        B.rect(W[0], W[1], t, 1.05, 1.9, 4.1)
    for t in (0.16, 0.82):
        B.rect(N[0], N[1], t, 1.05, 5.5, 7.8); B.rect(N[0], N[1], t, 1.05, 1.9, 4.1)
    for t in (0.25, 0.5, 0.75):  # basement windows
        B.rect(S[0], S[1], t, 0.8, 0.35, 1.05, trim=False)
    # soaring paneled brick chimneys
    for x, y in [(-6.2, 3.8), (4.6, 2.2), (-1.0, 5.2)]:
        B.chimney(x, y, 8.0, 13.6, w=0.95, mat="roof")
        B.box("trim", x-0.55, x+0.55, y-0.55, y+0.55, 12.55, 12.75)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Collins, Timothy Edwards, Mansion", GERS, B,
        [0.82, 0.76, 0.64, 1], [0.36, 0.27, 0.23, 1], [0.15, 0.18, 0.22, 1], EAVE, 13.6,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Cream stucco over brick, red stone foundation 1.4m, ashlar string course, steep hip ridge 12.4m eave 8.6m by story/photo proportion (Overture ML 4.82 rejected, flagged), curved S+E verandah with round columns/balustrade, diamond bay + balustraded balcony dormer east, gabled arched dormers, porte-cochere south, paneled brick chimneys 13.6m. Core 15.2x12.2m foundation inset in verandah-inclusive footprint (flagged); servant quarters separate, not modeled. No generator, no photo textures.",
        texture="ashlar")
