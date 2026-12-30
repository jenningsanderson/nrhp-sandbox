#!/usr/bin/env python3
"""MANUAL bespoke: Holy Rosary Hospital (08001324), 1910 + 1922 annex.
Read S7 (Text PDF pp.2,5-7) + photos embedded Text PDF pp.18-28
(Photos PDF is NPS not-digitized placeholder).
Evidence: original I-shaped 1910 hospital 2 stories + attic + daylight
basement, hipped roof wide eaves/carved rafter tails, green asphalt
shingles, metal ridge ventilators, Hebron brick chimneys (1 north slope,
2 east slope), Mission curvilinear parapet across west entry bay, hipped
dormer center north slope, hipped central east bay; L-shaped 1922 annex
3 stories + daylight basement, flat roof banded straight parapet, extends
south then west; basement smooth concrete, first story Hebron brick,
upper concrete+brick, polychromatic reddish brick quoining, belt course
between 1st/2nd stories; 1/1 double-hung throughout, paired on 1910,
single on annex. West facade: projecting central entry, round-arch attic
window flanked by small 6-light fixed, paired 2nd-story windows, granite
steps, paired doors+sidelights+arched transom, king-post gable porch on
red brick posts; flanking bays paired windows 1st/2nd, 4 basement each
side. North: dormer pair 9/1, paired+single windows below. East bay
paired each story; annex counts: south upper 10, first 13, basement 12
(+door), north 6/story, west terminus 2/story + infilled centers, west
connecting 3/story, east 4 basement/1st + 6 upper, chapel bay 1-story east.
FOOTPRINT: OSM polygon 38.1x41.2m matches combined 1910+annex+chapel
plan well (axis-aligned); entry bay protrusion not in polygon, added.
Heights: Overture ML 7.79m rejected (basement+2+attic hip / basement+3
annex cannot fit); 1910 eave 10.2 ridge 13.6, annex parapet 12.8 by
photo proportion. Confidence low/provisional in manifest - identity is
the combined hospital building as nominated (1 contributing building).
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
 {'gersId':'e881bd00-1ae2-4124-b1b0-27e984a16b16','version':2,
  'outline':[[-105.8350464,46.4112947],[-105.8350469,46.411365],[-105.8350044,46.4113652],[-105.8350051,46.4114437],[-105.8350469,46.4114436],[-105.8350474,46.4115103],[-105.8351158,46.4115101],[-105.8351158,46.4115057],[-105.8351646,46.4115055],[-105.8351646,46.4115097],[-105.8352441,46.4115094],[-105.8352424,46.4112987],[-105.8352312,46.4112987],[-105.8352308,46.4112445],[-105.8354758,46.4112435],[-105.835475,46.4111401],[-105.8350631,46.4111416],[-105.8350631,46.4111379],[-105.8349788,46.4111382],[-105.8349792,46.4111943],[-105.8350598,46.411194],[-105.8350606,46.4112946],[-105.8350464,46.4112947]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "08001324", "e881bd00-1ae2-4124-b1b0-27e984a16b16"
EAVE, RIDGE, PARAPET = 10.2, 13.6, 12.8
FLOORS = [(1.0, 2.2), (3.4, 5.6), (6.8, 9.0)]          # basement,1st,2nd
ANNEX_FLOORS = FLOORS + [(9.8, 11.9)]                   # +3rd

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def wall(a, bb, h, inside, mat="wall", h0=0.0, off=0.0):
        B.c = tuple(inside); B.wall(a, bb, h, mat, h0, off)
    def rect(a, bb, t, w, h0, h1, inside, mat="accent", trim=True, mull=0):
        B.c = tuple(inside); B.rect(a, bb, t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def boxat(cx, cy, w, d, h0, h1, mat="wall"):
        g.box(mat, [cx, (h0+h1)/2, -cy], [w, h1-h0, d])
    def block(x0, x1, y0, y1, h, faces=("n", "s", "e", "w")):
        ins = ((x0+x1)/2, (y0+y1)/2)
        if "s" in faces: wall([x0, y0], [x1, y0], h, ins)
        if "n" in faces: wall([x1, y1], [x0, y1], h, ins)
        if "w" in faces: wall([x0, y1], [x0, y0], h, ins)
        if "e" in faces: wall([x1, y0], [x1, y1], h, ins)
        # concrete basement band + polychromatic belt course + parapet band
        for (a, bb) in [([x0, y0], [x1, y0]), ([x1, y1], [x0, y1]),
                        ([x0, y1], [x0, y0]), ([x1, y0], [x1, y1])]:
            B.c = ins; B.strip(a, bb, 0, 2.6, "trim", 0.05)
            B.c = ins; B.strip(a, bb, 6.15, 6.5, "trim", 0.07)
            if h > 12:
                B.c = ins; B.strip(a, bb, h-0.55, h, "trim", 0.09)
        return ins
    def flat_roof(x0, x1, y0, y1, h):
        g.quad("accent", P([x0, y0], h), P([x1, y0], h), P([x1, y1], h), P([x0, y1], h),
               u=6, v=4, normal=[0, 1, 0])
    def quoins(x, y, h1):
        for i in range(9):
            hh = 2.7 + i*1.12
            if hh > h1-0.4: break
            boxat(x, y, 0.55 if i % 2 else 0.4, 0.4 if i % 2 else 0.55, hh, hh+0.55, "trim")
    # ---- massing ----
    insA = block(-4.2, 10.8, 0.8, 24.2, EAVE)                 # 1910
    insBay = block(10.8, 14.1, 8.1, 16.8, EAVE, faces=("n", "s", "e"))
    insLeg = block(-3.3, 9.7, -10.8, 0.8, PARAPET, faces=("e", "w"))
    insBar = block(-22.1, 9.6, -16.7, -5.3, PARAPET)          # annex west bar
    insCh = block(9.6, 16.0, -17.0, -10.7, 5.4)               # chapel bay
    flat_roof(-3.3, 9.7, -10.8, 0.8, PARAPET-0.25)
    flat_roof(-22.1, 9.6, -16.7, -5.3, PARAPET-0.25)
    flat_roof(9.6, 16.0, -17.0, -10.7, 5.25)
    for (x, y, h) in [(-4.2, 24.2, EAVE), (-4.2, 0.8, EAVE), (14.1, 8.1, EAVE),
                      (14.1, 16.8, EAVE), (-22.1, -16.7, PARAPET), (-22.1, -5.3, PARAPET),
                      (16.0, -17.0, 5.4), (9.7, -10.8, PARAPET)]:
        quoins(x, y, h)
    # 1910 hipped roof, ridge N-S, wide eaves
    ov = 0.75; rx = 3.3
    B.roof_quad("roof", ([-4.2-ov, 0.8-ov], EAVE), ([-4.2-ov, 24.2+ov], EAVE),
                ([rx, 19.0], RIDGE), ([rx, 6.0], RIDGE))
    B.roof_quad("roof", ([10.8+ov, 24.2+ov], EAVE), ([10.8+ov, 0.8-ov], EAVE),
                ([rx, 6.0], RIDGE), ([rx, 19.0], RIDGE))
    g.triangle("roof", P([-4.2-ov, 24.2+ov], EAVE), P([10.8+ov, 24.2+ov], EAVE), P([rx, 19.0], RIDGE))
    g.triangle("roof", P([10.8+ov, 0.8-ov], EAVE), P([-4.2-ov, 0.8-ov], EAVE), P([rx, 6.0], RIDGE))
    # carved rafter tails under west/east eaves
    for i in range(12):
        y = 1.8 + i*1.95
        boxat(-4.55, y, 0.55, 0.14, EAVE-0.32, EAVE-0.08, "trim")
        boxat(11.15, y, 0.55, 0.14, EAVE-0.32, EAVE-0.08, "trim")
    # east bay hipped roof
    B.roof_quad("roof", ([14.1+0.5, 8.1-0.5], EAVE), ([14.1+0.5, 16.8+0.5], EAVE),
                ([11.6, 14.6], 12.1), ([11.6, 10.3], 12.1))
    g.triangle("roof", P([10.8, 16.8+0.5], EAVE), P([14.1+0.5, 16.8+0.5], EAVE), P([11.6, 14.6], 12.1))
    g.triangle("roof", P([14.1+0.5, 8.1-0.5], EAVE), P([10.8, 8.1-0.5], EAVE), P([11.6, 10.3], 12.1))
    # north dormer (hipped, wide boxed eaves, paired 9/1)
    boxat(4.5, 23.6, 3.4, 1.8, EAVE-0.4, 12.0, "wall")
    B.roof_quad("roof", ([2.6, 24.7], 12.0), ([6.4, 24.7], 12.0), ([5.4, 23.2], 12.85), ([3.6, 23.2], 12.85))
    rect([2.8, 24.55], [6.2, 24.55], 0.5, 1.9, 10.35, 11.85, insA, mull=1)
    # chimneys + ridge ventilators
    for (x, y) in [(7.2, 20.5), (9.0, 5.5), (9.0, 19.5)]:
        boxat(x, y, 0.95, 0.95, 11.2, 14.55, "wall"); boxat(x, y, 1.15, 1.15, 14.35, 14.6, "trim")
    for y in (9.5, 15.5):
        g.cylinder("accent", [rx, RIDGE-0.1, -y], 0.32, 0.85, segments=10)
    # ---- west entry bay + Mission parapet + king-post porch ----
    block(-5.1, -4.2, 10.2, 14.8, EAVE, faces=("w", "n", "s"))
    wf = ([-5.1, 14.8], [-5.1, 10.2])
    B.c = insA
    B.poly(wf[0], wf[1], 0.5, 4.6,
           [(-.5, EAVE), (.5, EAVE), (.5, 11.15), (.34, 11.95), (0, 12.45),
            (-.34, 11.95), (-.5, 11.15)], "wall", 0.03)
    B.c = insA; B.arch(wf[0], wf[1], 0.5, 1.05, 10.45, 12.05)
    for t in (0.16, 0.84):
        rect(wf[0], wf[1], t, 0.55, 10.55, 11.45, insA, mull=1)
    rect(wf[0], wf[1], 0.5, 2.1, 6.8, 9.0, insA, mull=1)       # paired 2nd
    B.c = insA; B.door(wf[0], wf[1], 0.5, w=1.9, h0=2.65, h1=5.15, double=True, transom=True)
    for t in (0.14, 0.86):                                       # sidelights / singles
        rect(wf[0], wf[1], t, 0.6, 3.4, 5.6, insA)
        rect(wf[0], wf[1], t, 0.8, 1.0, 2.2, insA)
    # porch: brick posts, gable roof, king-post truss, granite steps
    for y in (10.9, 14.1):
        boxat(-6.55, y, 0.5, 0.5, 2.4, 5.75, "wall"); boxat(-6.55, y, 0.66, 0.66, 5.6, 5.8, "trim")
    B.roof_quad("roof", ([-6.95, 10.55], 5.8), ([-5.0, 10.55], 5.8), ([-5.0, 12.5], 6.85), ([-6.95, 12.5], 6.85))
    B.roof_quad("roof", ([-5.0, 14.45], 5.8), ([-6.95, 14.45], 5.8), ([-6.95, 12.5], 6.85), ([-5.0, 12.5], 6.85))
    g.triangle("trim", P([-6.8, 10.7], 5.8), P([-6.8, 14.3], 5.8), P([-6.8, 12.5], 6.8))
    boxat(-6.85, 12.5, 0.14, 0.14, 5.8, 6.75, "accent")
    B.c = insA; B.steps(wf[0], wf[1], 0.5, w=2.6, top=2.6, n=6)
    # west flanking bays: paired 1st/2nd, 4 basement each side
    wface = ([-4.2, 24.2], [-4.2, 0.8])
    for y in (3.6, 6.8, 18.2, 21.4):
        t = (24.2-y)/23.4
        for (h0, h1) in FLOORS[1:]:
            rect(wface[0], wface[1], t, 1.95, h0, h1, insA, mull=1)
    for y in (2.8, 4.6, 6.2, 8.0, 17.0, 18.8, 20.4, 22.2):
        rect(wface[0], wface[1], (24.2-y)/23.4, 0.85, 1.0, 2.2, insA)
    # north elevation
    nf = ([10.8, 24.2], [-4.2, 24.2])
    for (h0, h1) in FLOORS[1:]:
        rect(nf[0], nf[1], 0.42, 1.95, h0, h1, insA, mull=1)
        rect(nf[0], nf[1], 0.14, 1.0, h0, h1, insA)
        rect(nf[0], nf[1], 0.72, 1.0, h0, h1, insA)
    for t in (0.16, 0.42, 0.78):
        rect(nf[0], nf[1], t, 0.9, 1.0, 2.2, insA)
    # east elevation: north bay door+windows, south bay 3/story, east bay paired
    efN = ([10.8, 16.8], [10.8, 24.2]); efS = ([10.8, 0.8], [10.8, 8.1])
    B.c = insA; B.door(efN[0], efN[1], 0.32, w=1.6, h0=2.65, h1=5.1, double=True, transom=False)
    boxat(11.35, 19.2, 1.1, 2.6, 5.45, 5.65, "roof")  # bracketed shed roof
    for (h0, h1) in FLOORS:
        rect(efN[0], efN[1], 0.32, 1.0, h0, h1, insA) if h0 > 6 else None
        rect(efN[0], efN[1], 0.68, 1.0, h0, h1, insA)
        for t in (0.22, 0.5, 0.78):
            rect(efS[0], efS[1], t, 1.0, h0, h1, insA)
    bayE = ([14.1, 8.1], [14.1, 16.8])
    for (h0, h1) in FLOORS:
        rect(bayE[0], bayE[1], 0.5, 1.95, h0, h1, insBay, mull=1)
        rect([10.8, 16.8], [14.1, 16.8], 0.5, 1.95, h0, h1, insBay, mull=1) if h0 > 3 else \
            rect([10.8, 16.8], [14.1, 16.8], 0.62, 1.0, h0, h1, insBay)
        rect([14.1, 8.1], [10.8, 8.1], 0.5, 1.95, h0, h1, insBay, mull=1) if h0 > 3 else None
    # ---- annex fenestration (single windows, S7 counts) ----
    def row(a, bb, count, floors, inside, w=1.05, skip=None):
        for (h0, h1) in floors:
            for i in range(count):
                t = (i+0.5)/count
                if skip and skip(i, h0): continue
                rect(a, bb, t, w, h0, h1, inside)
    # south: upper 10, first 12, basement 11 + door near centre
    sf = ([-22.1, -16.7], [9.6, -16.7])
    row(sf[0], sf[1], 10, ANNEX_FLOORS[2:], insBar)
    row(sf[0], sf[1], 12, [ANNEX_FLOORS[1]], insBar)
    row(sf[0], sf[1], 11, [ANNEX_FLOORS[0]], insBar, skip=lambda i, h: i == 5)
    B.c = insBar; B.door(sf[0], sf[1], 0.5, w=1.15, h0=0.15, h1=2.9, transom=True)
    boxat(-6.25, -17.35, 2.0, 1.3, 3.55, 3.75, "roof")  # gabled overhang approx
    # north of west bar: 6/story
    row([-3.3, -5.3], [-22.1, -5.3], 6, ANNEX_FLOORS, insBar)
    # west terminus: 2/story + infilled centre panels
    wfA = ([-22.1, -5.3], [-22.1, -16.7])
    for (h0, h1) in ANNEX_FLOORS:
        for t in (0.27, 0.73):
            rect(wfA[0], wfA[1], t, 1.05, h0, h1, insBar)
        rect(wfA[0], wfA[1], 0.5, 1.05, h0, h1, insBar, mat="trim", trim=False)
    # west connecting face: 3/story
    row([-3.3, 0.8], [-3.3, -5.3], 3, ANNEX_FLOORS, insLeg, w=0.85)
    # east leg: 4 basement/1st, 6 upper
    row([9.7, -10.8], [9.7, 0.3], 4, ANNEX_FLOORS[:2], insLeg)
    row([9.7, -10.8], [9.7, 0.3], 6, ANNEX_FLOORS[2:], insLeg)
    # chapel bay: east 2, north 2 (+2 infilled basement), south 2+2
    row([16.0, -17.0], [16.0, -10.7], 2, [FLOORS[1]], insCh)
    row([9.8, -10.7], [16.0, -10.7], 2, [FLOORS[1]], insCh)
    row([9.8, -10.7], [16.0, -10.7], 2, [FLOORS[0]], insCh)
    row([9.6, -17.0], [16.0, -17.0], 2, FLOORS[:2], insCh)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Holy Rosary Hospital", GERS, B,
      [0.62, 0.42, 0.32, 1], [0.25, 0.38, 0.30, 1], [0.16, 0.19, 0.23, 1],
      EAVE, RIDGE,
      "Manual bespoke from S7 + Text-PDF photos pp.18-28 viewed (Photos PDF placeholder). 1910 hipped green roof, "
      "Mission curvilinear entry parapet, king-post porch, north dormer, east hipped bay, chimneys/ventilators, paired windows; "
      "1922 L annex flat roof parapet, single windows at S7 counts, chapel bay; concrete basement band, belt course, quoining. "
      "Eave 10.2 ridge 13.6 annex parapet 12.8 by photo proportion (Overture ML 7.79 rejected). Footprint matches combined plan; "
      "entry protrusion added. No generator, no photo textures.", texture="brick")
