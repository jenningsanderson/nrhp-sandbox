#!/usr/bin/env python3
"""MANUAL bespoke: IOOF Lodge (86002761), 520 Main St, Thompson Falls, 1901.
Read inventory/S7 text + Photos p.1 (caption p.2, looking SW: north front in
shadow right, east side left).
Evidence: rectangular two-story brick, flat composition roof, front (north)
originally recessed entry splitting four display windows, four double-hung
above; now flush entry, modern display windows, modern casements in old
sills bricked above/below (all 2nd floor: 4 front, 5 east, 1 south); signs
over front entry + IOOF sign + east wall sign (modeled blank, no lettering);
east side entrance under metal canopy, stone/mortar foundation exposed south
w/ basement door + 2 boarded windows, 1st-floor entrance via wood steps SW
corner, 2 bricked areas above; west modern casement bricked in old sill,
bricked sill above, 2nd-floor door + fire escape, cinder-block chimney up
west side near older brick interior stack, another stack near east; header/
stretcher brick cornice, decorative corbelling defines high parapet + marks
floor break.
Footprint: ML rectangle 12.0x9.6m rotated ~10deg; front = north long edge
(street frontage + photo), east = short edge w/ canopy at rear (south) end.
Heights: parapet 7.3m by photo proportion (tall storefront + lodge floor);
Overture ML height 5.55m rejected as too low for 2 tall stories + parapet.
Local: u west->east along front, v north->south inward."""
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
 {'gersId':'75ec4ec6-350d-45da-9b2c-fb962312605e','version':4,
  'outline':[[-115.341816,47.5931162],[-115.3419741,47.5931362],[-115.3419979,47.5930506],[-115.3418399,47.5930306],[-115.341816,47.5931162]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002761", "75ec4ec6-350d-45da-9b2c-fb962312605e"
EU = (0.982, -0.183); EV = (-0.183, -0.982); ORIGIN = (-5.0, 5.8)  # NW corner
def T(u, v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V, PAR = 12.0, 9.57, 7.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"front": S(0,0,U,0), "east": S(U,0,U,V), "rear": S(U,V,0,V), "west": S(0,V,0,0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PAR, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)          # stone foundation
        B.strip(seg[0], seg[1], 3.85, 4.12, "wall", 0.13)      # corbelled floor band
        for h0, h1, off in [(6.55,6.82,0.14),(6.82,7.05,0.26),(7.05,PAR,0.17)]:
            B.strip(seg[0], seg[1], h0, h1, "wall", off)       # header/stretcher cornice
    # flat composition roof behind parapet
    a, bb, c, d = T(0,0), T(U,0), T(U,V), T(0,V)
    g.quad("roof", P(a,7.0), P(bb,7.0), P(c,7.0), P(d,7.0), u=6, v=5, normal=[0,1,0])
    def casement_in_old_sill(seg, t):
        # tall old opening: brick infill above/below, smaller modern casement centre
        B.rect(seg[0], seg[1], t, 1.18, 4.52, 4.64, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 1.18, 6.26, 6.38, mat="trim", trim=False, mullions=0)
        n_, L_ = B.outward(seg[0], seg[1])
        for dt in (-0.56, 0.56):
            B.rect(seg[0], seg[1], t+dt/L_, 0.09, 4.64, 6.26, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 1.02, 4.66, 5.18, mat="wall", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 1.02, 5.92, 6.24, mat="wall", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 1.02, 5.18, 5.92, mat="accent", trim=False, mullions=1)
    f = faces["front"]
    for u in (1.9, 4.4, 7.6, 10.1): casement_in_old_sill(f, u/U)
    # storefront: 4 display windows split by flush central entry, sign band above
    for u in (1.7, 4.1, 7.9, 10.3):
        B.rect(f[0], f[1], u/U, 1.9, 0.55, 3.05, mullions=1)
    B.door(f[0], f[1], 0.5, w=1.5, h0=0.12, h1=3.0, double=True, transom=True)
    B.rect(f[0], f[1], 0.5, 11.2, 3.25, 3.82, mat="trim", trim=False, mullions=0)  # blank sign band
    # projecting blank sign over entry (perpendicular blade, no lettering)
    c = T(6.0, -0.75); yaw = math.atan2(-EU[1], EU[0])
    g.box("trim", [c[0], 3.5, -c[1]], [0.1, 0.75, 1.15], yaw=yaw)
    B.steps(f[0], f[1], 0.5, w=2.2, top=0.24, n=2)
    # east side: 5 upper casements, ground mostly blank + sign panel, canopy door rear
    e = faces["east"]
    for v in (1.2, 2.9, 4.6, 6.3, 8.0): casement_in_old_sill(e, v/V)
    B.rect(e[0], e[1], 0.32, 2.6, 2.2, 3.1, mat="trim", trim=False, mullions=0)  # blank wall sign
    B.door(e[0], e[1], 0.88, w=1.05, h0=0.35, h1=2.6, transom=False)
    # metal canopy over east side entrance (photo rear-left shed canopy)
    c = T(U+0.62, 8.42)
    g.box("accent", [c[0], 2.82, -c[1]], [1.35, 0.09, 2.1], yaw=yaw)
    for dv in (-0.95, 0.95):  # short brackets, canopy wall-hung as photographed
        p = T(U+0.55, 8.42+dv); g.box("accent", [p[0], 2.55, -p[1]], [0.08, 0.55, 0.08], yaw=yaw)
    B.rect(e[0], e[1], 0.62, 1.1, 1.0, 2.7, mullions=0)
    # rear (south): 1 upper casement, basement door + boarded windows, SW steps entry
    r = faces["rear"]
    casement_in_old_sill(r, 0.42)
    B.door(r[0], r[1], 0.72, w=1.0, h0=0.05, h1=2.0, transom=False)   # basement door
    for t in (0.3, 0.55):
        B.rect(r[0], r[1], t, 1.0, 0.7, 2.1, mat="accent", trim=False, mullions=0)
        B.rect(r[0], r[1], t, 1.0, 1.32, 1.48, mat="wall", trim=False, mullions=0)  # boarding
    B.door(r[0], r[1], 0.93, w=1.05, h0=0.75, h1=3.1, transom=False)  # SW-corner entry
    B.steps(r[0], r[1], 0.93, w=1.6, top=0.75, n=4)
    for t in (0.82, 0.93):  # bricked-in former windows above
        B.rect(r[0], r[1], t, 1.0, 4.7, 6.2, mat="wall", trim=False, mullions=0)
        B.rect(r[0], r[1], t, 1.16, 4.62, 4.78, mat="trim", trim=False, mullions=0)
    # west: casement in old sill ground, bricked sill above, 2nd-floor door + fire escape
    w = faces["west"]
    B.rect(w[0], w[1], 0.55, 1.15, 0.95, 3.2, mat="trim", trim=False, mullions=0)
    B.rect(w[0], w[1], 0.55, 1.0, 1.6, 2.7, mullions=1)
    B.rect(w[0], w[1], 0.55, 1.0, 4.7, 6.2, mat="wall", trim=False, mullions=0)
    B.door(w[0], w[1], 0.22, w=1.05, h0=4.15, h1=6.35, transom=False)
    def out_box(u, v, ww, dd, h0, h1, mat="accent"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [ww, h1-h0, dd], yaw=yaw)
    out_box(-0.6, 2.1, 1.2, 2.0, 4.02, 4.15)                 # fire-escape landing
    for i in range(8): out_box(-0.6, 3.3+i*0.42, 1.0, 0.44, 3.75-i*0.46, 3.88-i*0.46)
    out_box(-1.15, 2.1, 0.07, 2.0, 4.95, 5.05)
    out_box(-1.15, 4.9, 0.07, 3.6, 2.6, 2.7)
    # cinder-block chimney up west side + interior stacks near west/east
    out_box(-0.35, 7.6, 0.75, 0.75, 0, 8.1, mat="trim")
    out_box(1.2, 7.6, 0.7, 0.7, 6.9, 8.0, mat="wall")
    out_box(10.6, 4.5, 0.7, 0.7, 6.9, 7.95, mat="wall")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "IOOF Lodge", GERS, B,
      [0.55,0.38,0.30,1],[0.34,0.33,0.32,1],[0.18,0.22,0.26,1], PAR, 8.1,
      "Manual bespoke from S7+Photos p.1 viewed. Two-story brick, flat roof, corbelled cornice/parapet 7.3m, floor band, 4 front display windows + flush entry + blank sign band/blade, modern casements bricked into old sills (4 front/5 east/1 south), east canopy entrance, south basement door/boarded windows/SW steps, west fire escape + cinder chimney to 8.1m. Overture ML height 5.55m rejected, flagged. No generator, no photo textures, signs blank.",
      texture="brick")
