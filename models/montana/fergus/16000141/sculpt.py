#!/usr/bin/env python3
"""MANUAL bespoke: Stafford's Grocery (16000141), Winifred, 1914.
Read S7 + nomination photos in Text PDF pp.31 (north facade), 34 (east
wall), 35 (rear addition), 40 (facade+east). Separate Photos PDF fetch
returned a 1965-byte PNG placeholder, not a PDF; photos are embedded in
the Text PDF. Evidence: one-story sandstone Western Commercial, faces
north to Main St, historic section 25x80 ft, cut sandstone facade /
rubble east+west, shed roof, thick stepped parapet, concrete cornice
wrapping corners, recessed arcaded entry with angled plate glass,
paired plate glass flush each side, 5 purple prism-glass transoms,
board-and-batten lower facade, WINIFRED GROCERY sign band, east wall
five 9-light windows + cinderblock-infilled door at south end with cut
stone lintels, west wall blank, late-1960s/70s steel-sided rear (south)
addition ~3/4 height, false front, shed roof sloping east, door offset
east. Photo p.31: sign band high, transom row, brown lower panels,
recessed grey door. p.34: small high east windows, parapet steps down
to south. p.35: beige ribbed-metal addition, white door east.
FOOTPRINT: ML polygon 9.09x35.59 m vs 25 ft (7.62 m) historic width;
length fits 80 ft historic (24.38 m) + ~11.2 m addition. Model uses
footprint width (flagged oversize) and that split. Parapet 4.7 m by
photo proportion (door+transom+sign+stone above); Overture ML height
3.68 m too low for the storefront stack, flagged.
Plan: x east, y north; facade y=+17.8, historic to y=-6.6, addition to
y=-17.8.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'cd829d05-ffde-4b35-9dc2-9215b26ba7b5','version':4,
  'outline':[[-109.376485,47.558977],[-109.376368,47.558977],[-109.376364,47.559299],[-109.376481,47.559299],[-109.376485,47.558977]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "16000141", "cd829d05-ffde-4b35-9dc2-9215b26ba7b5"
X0, X1, YF, YS, YA = -4.4, 4.4, 17.8, -6.6, -17.8
PAR = 4.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # historic stone block walls; parapet higher at north, stepping south
    # north facade in two piers + upper band, leaving recessed entry open
    B.wall([X0, YF], [-1.85, YF], PAR, "wall")
    B.wall([1.85, YF], [X1, YF], PAR, "wall")
    B.wall([-1.85, YF], [1.85, YF], PAR, "wall", 2.95, 0)
    B.wall([-0.85, YF-1.1], [0.85, YF-1.1], 2.95, "wall")      # recess back
    B.wall([X1, YS], [X0, YS], 4.15, "wall")                   # south (mostly hidden)
    # east wall in 3 stepped parapet segments (photo p.34)
    for (y0, y1, h) in [(YS, 1.5, 4.15), (1.5, 9.5, 4.42), (9.5, YF, PAR)]:
        B.wall([X1, y0], [X1, y1], h, "wall")
        B.wall([X0, y1], [X0, y0], h, "wall")                  # west blank, same steps
        B.strip([X1, y0], [X1, y1], h-0.16, h, "trim", 0.09)   # metal coping
        B.strip([X0, y1], [X0, y0], h-0.16, h, "trim", 0.09)
    # shed roof sloping down to south behind parapet
    g.quad("roof", P([X0, YF], 4.28), P([X1, YF], 4.28),
           P([X1, YS], 3.95), P([X0, YS], 3.95), u=3, v=8, normal=[0, 1, 0])
    # concrete cornice wrapping facade corners
    f = ([X0, YF], [X1, YF])
    B.strip(f[0], f[1], PAR-0.34, PAR-0.08, "trim", 0.14)
    for sx in (X1, X0):
        seg = ([sx, YF], [sx, YF-2.2]) if sx > 0 else ([sx, YF-2.2], [sx, YF])
        B.strip(seg[0], seg[1], PAR-0.34, PAR-0.08, "trim", 0.14)
    # sign band (geometry panel; lettering not modeled, no textures)
    B.rect(f[0], f[1], 0.5, 6.6, 3.62, 4.18, mat="trim", trim=False, mullions=0)
    for i in range(7):  # raised-letter ticks on sign band
        B.rect(f[0], f[1], 0.5 + (i-3)*0.085, 0.34, 3.78, 4.02,
               mat="accent", trim=False, mullions=0)
    # prism-glass transom row: five units above storefront
    for i in range(5):
        B.rect(f[0], f[1], 0.5 + (i-2)*0.145, 1.12, 3.02, 3.56,
               mat="accent", mullions=2)
    # recessed arcaded entry: angled plate glass from door to flush pairs
    # door recessed 1.1 m; angled panes as wall segments with glass overlay
    B.door([X0, YF-1.1], [X1, YF-1.1], 0.5, w=1.05, h0=0.05, h1=2.25,
           transom=True)
    for sgn in (-1, 1):
        a = [sgn*0.62, YF-1.1]; bb = [sgn*1.85, YF]
        B.wall(a, bb, 2.95, "trim", 0, 0)
        B.rect(a, bb, 0.5, 1.25, 0.95, 2.9, mat="accent", mullions=0)
        B.rect(a, bb, 0.5, 1.25, 0.05, 0.9, mat="accent", trim=False, mullions=0)
        # flush paired plate glass each side + board-and-batten lower zone
        B.rect(f[0], f[1], 0.5 + sgn*0.315, 2.35, 0.95, 2.95, mat="accent", mullions=1)
        B.rect(f[0], f[1], 0.5 + sgn*0.315, 2.35, 0.05, 0.9,
               mat="accent", trim=False, mullions=4)
    B.steps(f[0], f[1], 0.5, w=2.2, top=0.18, n=2)
    # east wall: five small high 9-light windows + infilled door south end
    e = ([X1, YS], [X1, YF])
    for y in (13.5, 9.0, 4.5, 0.0, -3.5):
        t = (y - YS) / (YF - YS)
        B.rect(e[0], e[1], t, 0.95, 2.35, 3.35, mat="accent", mullions=2)
        B.rect(e[0], e[1], t, 1.35, 3.42, 3.68, mat="trim", trim=False, mullions=0)
    B.rect(e[0], e[1], 0.045, 1.15, 0.05, 2.25, mat="trim", trim=False, mullions=0)
    B.rect(e[0], e[1], 0.045, 1.55, 2.32, 2.62, mat="trim", trim=False, mullions=0)
    # rear steel-sided addition: trim-clad box, false front south, door east
    add = [([X0, YS], [X1, YS]), ([X1, YS], [X1, YA]),
           ([X1, YA], [X0, YA]), ([X0, YA], [X0, YS])]
    for a, bb in add:
        B.wall(a, bb, 3.45, "trim")
        for i in range(9):  # vertical metal ribs
            B.rect(a, bb, (i+0.5)/9, 0.09, 0.1, 3.4, mat="wall", trim=False, mullions=0)
    B.strip(add[2][0], add[2][1], 3.45, 3.72, "trim", 0.1)     # false front
    g.quad("roof", P([X0, YS], 3.62), P([X1, YS], 3.62),
           P([X1, YA], 3.38), P([X0, YA], 3.38), u=3, v=4, normal=[0, 1, 0])
    B.door(add[2][0], add[2][1], 0.30, w=1.15, h0=0.05, h1=2.35, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Stafford's Grocery", GERS, B,
        [0.76, 0.63, 0.44, 1], [0.35, 0.33, 0.31, 1], [0.30, 0.26, 0.20, 1],
        PAR, PAR,
        "Manual bespoke from S7+Text-PDF photos pp.31,34,35,40 viewed (Photos PDF placeholder). Sandstone Western Commercial, stepped parapet 4.7m by photo proportion (Overture ML 3.68m rejected, flagged), recessed arcaded entry, prism transoms, sign band, 5 east 9-light windows, blank west, steel rear addition. ML footprint 9.09m wide vs 25ft/7.62m historic width flagged. No generator, no photo textures.",
        texture="stone")
