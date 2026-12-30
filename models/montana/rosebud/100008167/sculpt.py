#!/usr/bin/env python3
"""MANUAL bespoke: Poker Jim Butte Fire Lookout (100008167), built 1955.
NPS Text+Photos PDFs both 1,965-byte 'Unknown Asset' placeholders (listed
2022, not digitized). Evidence: USFS Custer Gallatin page - 'sits atop a
30-foot tower and was constructed in 1955', 4,348 ft atop Poker Jim Butte;
FFLA Lookout Network Autumn 2013 cover photo (star trails at Poker Jim,
viewed): heavy tapered tower with X-braced tiers, catwalk with balustrade
railing around cab, window-walled cab, wide flat overhanging roof slab -
consistent with post-1953 R-6-type 15x15ft cab (inference labeled).
Model: 30ft (9.14m) tower to catwalk, 4.57m cab, window band all faces,
door south, flat overhang roof to 12.55m, switchback stair flights.
FOOTPRINT: ML square 7.36x7.74m is tower-base/cab projection, not a solid
building; legs spread 6.0m at base inside it, cab 4.57m. Manifest height
5.0/6.36m rejected vs documented 30ft tower + cab. Principal faces: all
(360-degree lookout); door/stair on south inferred.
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
 {'gersId':'50de6561-f772-4f9c-b888-01c3eed0ca24','version':4,
  'outline':[[-106.365683,45.324783],[-106.365589,45.324783],[-106.365589,45.324853],[-106.365683,45.324853],[-106.365683,45.324783]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100008167", "50de6561-f772-4f9c-b888-01c3eed0ca24"
TOWER, CAB, EAVE, TOTAL = 9.14, 2.285, 12.0, 13.2  # total incl lightning rod; roof cap 12.55  # 30ft tower; cab half-width

def beam(g, p1, p2, w, mat="roof"):
    """Square-section beam between 3D points [x,h,-y]."""
    d = [p2[i]-p1[i] for i in range(3)]; L = math.sqrt(sum(v*v for v in d)) or 1
    d = [v/L for v in d]
    ref = [0,1,0] if abs(d[1]) < 0.9 else [1,0,0]
    u = [d[1]*ref[2]-d[2]*ref[1], d[2]*ref[0]-d[0]*ref[2], d[0]*ref[1]-d[1]*ref[0]]
    ul = math.sqrt(sum(v*v for v in u)) or 1; u = [v/ul*w/2 for v in u]
    v = [d[1]*u[2]-d[2]*u[1], d[2]*u[0]-d[0]*u[2], d[0]*u[1]-d[1]*u[0]]
    vl = math.sqrt(sum(x*x for x in v)) or 1; v = [x/vl*w/2 for x in v]
    def corner(p, su, sv): return [p[i]+su*u[i]+sv*v[i] for i in range(3)]
    cs = [(1,1),(1,-1),(-1,-1),(-1,1)]
    for i in range(4):
        a, b = cs[i], cs[(i+1)%4]
        g.quad(mat, corner(p1,*a), corner(p1,*b), corner(p2,*b), corner(p2,*a))

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def leg(sx, sy, h):  # tapered: half-spread 3.0 at base -> 2.2 at top
        s = 3.0 + (2.2-3.0)*(h/TOWER); return [sx*s, h, -sy*s]
    corners = [(1,1),(1,-1),(-1,-1),(-1,1)]
    for sx, sy in corners:
        beam(g, leg(sx,sy,0), leg(sx,sy,TOWER), 0.40)                 # legs
        g.box("trim", [sx*3.0, 0.22, -sy*3.0], [0.85,0.45,0.85])      # footings
    tiers = [0.25, 3.05, 6.05, TOWER]
    for h0, h1 in zip(tiers, tiers[1:]):
        for i in range(4):
            a, bb = corners[i], corners[(i+1)%4]
            beam(g, leg(*a,h1), leg(*bb,h1), 0.16)                    # girt
            beam(g, leg(*a,h0), leg(*bb,h1), 0.17)                    # X brace
            beam(g, leg(*bb,h0), leg(*a,h1), 0.17)
    # switchback stair flights inside tower, alternating faces (inferred)
    for k, (h0, h1) in enumerate(zip([0,3.05,6.05],[3.05,6.05,TOWER])):
        n = 11
        for i in range(n):
            t = i/(n-1); h = h0 + (h1-h0)*t
            s = 3.0 + (2.2-3.0)*(h/TOWER) - 0.55
            along = -s + 2*s*t if k % 2 == 0 else s - 2*s*t
            if k == 0:   pos = [along, h, s]        # south face (z=+)
            elif k == 1: pos = [s, h, -along]       # east face
            else:        pos = [along, h, -s]       # north face
            g.box("trim", pos, [0.85,0.09,0.30] if k != 1 else [0.30,0.09,0.85])
    for k, (h0, h1) in enumerate(zip([0,3.05,6.05],[3.05,6.05,TOWER])):
        s0 = 3.0 + (2.2-3.0)*(h0/TOWER) - 0.55; s1 = 3.0 + (2.2-3.0)*(h1/TOWER) - 0.55
        a0 = -s0 if k % 2 == 0 else s0; a1 = s1 if k % 2 == 0 else -s1
        if k == 0:   p1, p2 = [a0,h0,s0], [a1,h1,s1]
        elif k == 1: p1, p2 = [s0,h0,-a0], [s1,h1,-a1]
        else:        p1, p2 = [a0,h0,-s0], [a1,h1,-s1]
        beam(g, p1, p2, 0.12, mat="trim")  # stair stringer/handrail line
    # catwalk platform + balustrade railing (cover photo)
    B.box("roof", -2.95, 2.95, -2.95, 2.95, TOWER, TOWER+0.22)
    for seg in [([-2.95,-2.95],[2.95,-2.95]),([2.95,-2.95],[2.95,2.95]),
                ([2.95,2.95],[-2.95,2.95]),([-2.95,2.95],[-2.95,-2.95])]:
        B.strip(seg[0], seg[1], TOWER+1.02, TOWER+1.12, "trim", 0.0)  # top rail
        B.strip(seg[0], seg[1], TOWER+0.55, TOWER+0.62, "trim", 0.0)  # mid rail
        for i in range(15):
            t = i/14
            x = seg[0][0]+(seg[1][0]-seg[0][0])*t; y = seg[0][1]+(seg[1][1]-seg[0][1])*t
            g.box("trim", [x, TOWER+0.62, -y], [0.07,0.85,0.07])
    # cab: siding below, window band all faces, door south
    cfaces = {"south": ([-CAB,-CAB],[CAB,-CAB]), "east": ([CAB,-CAB],[CAB,CAB]),
              "north": ([CAB,CAB],[-CAB,CAB]), "west": ([-CAB,CAB],[-CAB,-CAB])}
    for name, seg in cfaces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", TOWER+0.22, 0)
        B.strip(seg[0], seg[1], TOWER+0.22, TOWER+1.05, "wall", 0.05)  # lower siding
        if name == "south":
            B.door(seg[0], seg[1], 0.22, w=0.95, h0=TOWER+0.25, h1=TOWER+2.35, transom=False)
            for t in (0.55, 0.82):
                B.rect(seg[0], seg[1], t, 1.05, TOWER+1.15, EAVE-0.28, mullions=0)
        else:
            for t in (0.20, 0.50, 0.80):
                B.rect(seg[0], seg[1], t, 1.15, TOWER+1.15, EAVE-0.28, mullions=0)
    # wide flat overhanging roof slab + shallow cap (cover photo)
    B.box("roof", -2.85, 2.85, -2.85, 2.85, EAVE, EAVE+0.28)
    B.hip(-2.45, 2.45, -2.45, 2.45, EAVE+0.28, 12.55, 1.9, mat="roof", over=0.0)
    g.cylinder("accent", [1.2, 12.3, 1.2], 0.09, 0.75, segments=8)  # stovepipe
    # lightning rod
    beam(g, [0, 12.5, 0], [0, TOTAL, 0], 0.045, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Poker Jim Butte Fire Lookout", GERS, B,
      [0.72,0.74,0.68,1], [0.30,0.38,0.34,1], [0.16,0.22,0.26,1], EAVE, TOTAL,
      "Manual bespoke; NPS Text/Photos PDFs are 'Unknown Asset' placeholders (not digitized) - from USFS text (30ft tower, built 1955) + FFLA cover photo viewed. Tapered X-braced tower 9.14m, catwalk w/ balustrade, 4.57m window-walled cab (R-6-type inference), flat overhang roof, roof cap 12.55m, rod tip 13.2m; manifest 6.36m rejected. ML square footprint is tower/cab projection, legs inside it. No generator, no photo textures.",
      texture="clapboard")
