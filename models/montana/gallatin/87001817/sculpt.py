#!/usr/bin/env python3
"""MANUAL bespoke: Hamill Apartments (87001817), 427 E Main, Bozeman, 1931,
Fred F. Willson. Read inventory S7 + Photo p.1 (caption p.2, looking N).
Evidence: 2.5-story Art Deco multi-family, full daylight basement,
rectangular plan, projecting central bay 2 stories high marking main
entrance, 2 Art Deco light fixtures in concrete either side of entrance,
symmetrical 3-bay facade (central entry + flanking side bays), 6/6 double
hung windows, central metal door single light + chevron grill repeated in
transom, ironwork enclosing flanking steps to basement units, 'Griffin'
metal lettering above door, poured-in-place concrete walls with 3in form
board pattern, diagonal patterns, pilasters, decorative cornice, beige
wrap-around concrete facade, vertical channels marking all bays, flat
built-up roof rising to 3 stories at rear, concrete foundation.
Photo p.1: paired windows in each side bay, 2 main rows over basement row,
raised stepped central parapet, vertical channel strips, side wall plain
concrete receding north. Left bay partly treed - symmetry per text.
FOOTPRINT: Overture/OSM 14.7m wide (x, front south y=-16.72) x 36.7m deep
with NW rear notch; name 'Hamill', height 10.9 lidar, but manifest join
confidence low/provisional. Central bay projection (0.9m south) is not in
the straight footprint front edge - flagged minor. Rear notch modeled.
Heights: front parapet 9.3, central stepped parapet 10.35, rear 3-story
block 10.9 = Overture lidar total. Side/rear fenestration inferred regular
apartment bays (unseen) - labelled gap.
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
 {'gersId':'a3ceb93a-0ba2-4a50-bd7c-ed2cf519ea63','version':1,
  'outline':[[-111.0313906,45.6795372],[-111.0312018,45.6795377],[-111.0312037,45.6798693],[-111.0312665,45.6798691],[-111.0312663,45.6798347],[-111.0313333,45.6798345],[-111.0313331,45.6798066],[-111.0313922,45.6798064],[-111.0313906,45.6795372]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001817", "a3ceb93a-0ba2-4a50-bd7c-ed2cf519ea63"
PARAPET, TOTAL = 9.3, 10.9
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = (0, 1.6); g = B.g
    # plan: x east, y north; front y=-16.72, rear y=19.99, x -7.73..7.08
    def seg(x0, y0, x1, y1): return [x0, y0], [x1, y1]
    def box(mat, x0, x1, y0, y1, h0, h1):
        g.box(mat, [(x0+x1)/2, (h0+h1)/2, -(y0+y1)/2], [x1-x0, h1-h0, y1-y0])
    # front block (2.5 story) and rear block rising to 3 stories, NW notch
    # walls as polygon runs
    front_poly = [(-7.61, -16.72), (7.08, -16.72), (7.02, 6.0), (-7.68, 6.0)]
    rear_poly = [(-7.68, 6.0), (7.02, 6.0), (6.93, 19.99), (2.04, 19.97),
                 (2.06, 16.17), (-3.15, 16.14), (-3.14, 13.06), (-7.73, 13.04)]
    for poly, h in [(front_poly, PARAPET), (rear_poly, TOTAL)]:
        for i in range(len(poly)):
            a, bb = poly[i], poly[(i+1) % len(poly)]
            B.wall(list(a), list(bb), h, "wall", 0, 0)
            B.strip(list(a), list(bb), 0, 0.55, "trim", 0.07)       # foundation
            B.strip(list(a), list(bb), h-0.85, h-0.55, "wall", 0.16)  # cornice step
            B.strip(list(a), list(bb), h-0.32, h, "trim", 0.10)     # coping
        # flat built-up roof slab inset
        cx = sum(p[0] for p in poly)/len(poly); cy = sum(p[1] for p in poly)/len(poly)
        inset = [[p[0]+(cx-p[0])*0.04, p[1]+(cy-p[1])*0.04] for p in poly]
        for i in range(1, len(inset)-1):
            g.triangle("roof", P(inset[0], h-0.45), P(inset[i], h-0.45),
                       P(inset[i+1], h-0.45), normal=[0, 1, 0])
    # projecting central bay, 2 stories + stepped Deco parapet
    bay = [(-1.75, -17.62), (1.75, -17.62), (1.75, -16.6), (-1.75, -16.6)]
    for i in range(4):
        a, bb = bay[i], bay[(i+1) % 4]
        B.wall(list(a), list(bb), 9.85, "wall", 0, 0)
    box("wall", -1.35, 1.35, -17.62, -16.75, 9.85, 10.35)   # raised centre
    box("trim", -1.5, 1.5, -17.7, -16.7, 10.28, 10.42)
    box("roof", -1.7, 1.7, -17.58, -16.65, 9.72, 9.86)
    f = seg(-7.61, -16.72, 7.08, -16.72)
    def tf(x): return (x+7.61)/14.69
    bf = seg(-1.75, -17.62, 1.75, -17.62)
    def tbf(x): return (x+1.75)/3.5
    # vertical channels / pilasters marking bays (front)
    for x in (-7.15, -2.25, 2.25, 6.65):
        B.rect(f[0], f[1], tf(x), 0.42, 0.55, 8.45, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], tf(x), 0.14, 0.55, 8.45, mat="trim", trim=False, mullions=0)
    for x in (-1.55, 1.55):
        B.rect(bf[0], bf[1], tbf(x), 0.34, 0.4, 9.7, mat="wall", trim=False, mullions=0)
        B.rect(bf[0], bf[1], tbf(x), 0.12, 0.4, 9.7, mat="trim", trim=False, mullions=0)
    # decorative cornice dentils front
    for i in range(30):
        B.rect(f[0], f[1], (i+0.5)/30, 0.22, 8.48, 8.78, mat="trim", trim=False, mullions=0)
    # diagonal Deco panels between floors in side bays + central bay
    def chevron(face, t, w, h, flip=1):
        B.poly(face[0], face[1], t, w, [(-.5, h), (0, h+0.42*flip), (.5, h),
                                        (.5, h-0.16), (0, h+0.26*flip), (-.5, h-0.16)],
               "trim", 0.10)
    for x in (-4.7, 4.7):
        chevron(f, tf(x), 2.6, 5.18); chevron(f, tf(x), 2.6, 8.05)
    chevron(bf, 0.5, 1.9, 5.18)
    # front windows: paired 6/6 in side bays, 2 rows + basement row
    for x in (-5.85, -3.55, 3.55, 5.85):
        for h0, h1 in [(2.65, 4.65), (5.65, 7.65)]:
            B.rect(f[0], f[1], tf(x), 1.05, h0, h1, mullions=1)
        B.rect(f[0], f[1], tf(x), 0.95, 0.75, 1.85, mullions=1)  # daylight basement
    # central bay paired windows above entrance
    for x in (-0.72, 0.72):
        for h0, h1 in [(3.95, 5.55), (6.35, 7.95)]:
            B.rect(bf[0], bf[1], tbf(x), 0.82, h0, h1, mullions=0)
    B.rect(bf[0], bf[1], 0.5, 0.18, 3.8, 8.2, mat="trim", trim=False, mullions=0)
    # entrance: metal door, chevron transom, Griffin band, light fixtures, steps
    B.rect(bf[0], bf[1], 0.5, 1.25, 0.35, 2.72, mat="accent", mullions=0)
    B.rect(bf[0], bf[1], 0.5, 1.25, 2.78, 3.32, mat="accent", trim=False, mullions=2)
    chevron(bf, 0.5, 1.25, 2.86)
    B.rect(bf[0], bf[1], 0.5, 1.7, 3.42, 3.72, mat="trim", trim=False, mullions=4)  # GRIFFIN band
    for x in (-1.28, 1.28):
        box("accent", x-0.11, x+0.11, -17.85, -17.6, 2.35, 2.95)  # Deco light fixtures
    for i in range(2):
        box("trim", -1.0, 1.0, -18.35+i*0.36, -17.98+i*0.36, 0, 0.16+i*0.16)
    # flanking basement steps with iron rails (accent)
    for x0, x1 in [(-3.4, -2.0), (2.0, 3.4)]:
        box("trim", x0, x1, -17.55, -16.72, 0, 0.32)
        box("accent", x0, x0+0.07, -17.55, -16.72, 0.85, 0.93)
        box("accent", x1-0.07, x1, -17.55, -16.72, 0.85, 0.93)
    # side elevations: inferred regular apartment bays, pilaster channels
    for side_x, y0, y1, rows in [(7.05, -14.5, 18.5, [(2.65, 4.65), (5.65, 7.65), (8.55, 10.05)]),
                                 (-7.70, -14.5, 11.5, [(2.65, 4.65), (5.65, 7.65)])]:
        face = seg(side_x, y0, side_x, y1)
        n = int((y1-y0)//3.9)
        for i in range(n):
            y = y0+2.0+i*3.9; t = (y-y0)/(y1-y0)
            for h0, h1 in rows:
                if y > 6 and h1 > 8 and side_x < 0: continue
                if y <= 6 and h1 > 8: continue
                B.rect(face[0], face[1], t, 1.0, h0, h1, mullions=1)
            B.rect(face[0], face[1], t, 0.9, 0.75, 1.85, mullions=0)
            B.rect(face[0], face[1], min(0.99, t+1.95/(y1-y0)), 0.30, 0.55, 8.4,
                   mat="wall", trim=False, mullions=0)
    # rear (north) + notch faces: inferred windows
    r = seg(6.93, 19.99, 2.04, 19.97)
    for t in (0.25, 0.55, 0.85):
        for h0, h1 in [(2.65, 4.65), (5.65, 7.65), (8.55, 10.05)]:
            B.rect(r[0], r[1], t, 1.0, h0, h1, mullions=1)
    nf = seg(-3.15, 16.14, 2.06, 16.17)
    for t in (0.3, 0.7):
        for h0, h1 in [(5.65, 7.65), (8.55, 10.05)]:
            B.rect(nf[0], nf[1], t, 1.0, h0, h1, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Hamill Apartments", GERS, B,
      [0.90, 0.84, 0.70, 1], [0.38, 0.37, 0.35, 1], [0.20, 0.22, 0.24, 1], PARAPET, TOTAL,
      "Manual bespoke from S7+Photo p.1 viewed. Beige poured-concrete Art Deco, projecting central bay with stepped parapet, vertical channels/pilasters, diagonal chevron panels, decorative cornice, paired 6/6 windows, daylight basement, chevron-grill metal door/transom, Griffin band, Deco light fixtures, flat roof rising to 3 stories at rear (10.9 lidar). Central bay projection not in straight footprint edge (flagged minor); join provisional per manifest; side/rear bays inferred. No generator, no photo textures.",
      texture="clapboard")
