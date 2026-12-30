#!/usr/bin/env python3
"""MANUAL bespoke: Glacier County Courthouse (13000446), 1938-39 PWA Modern.
Read S7 (Text PDF pp.3-6) + photos embedded Text PDF pp.40-48,53-54
(Photos PDF is NPS not-digitized placeholder).
Evidence: three-story (daylight basement + two above) T-shaped flat-roofed
pale tan brick building, gray terra cotta; north facade raised three-story
central entry bay half-story higher than wings, recessed two-story entry
with chamfered terra cotta surround, wooden double doors, mezzanine
18-light leaded windows (center fixed, casements flanking, stained glass),
terra cotta panel inscribed GLACIER COUNTY COURTHOUSE with stars, stylized
terra cotta eagle relief wings outstretched above surround, cast-iron
1938 numerals high in third story, wrought-iron light fixtures flanking
door, concrete steps; flanks step down/back with narrow fluted terra
cotta recesses + single narrow windows 2nd/3rd; wings symmetrical, two
recesses between wide pilasters each side, fluted terra cotta spandrels,
paired windows 2nd/3rd, shorter paired basement windows with iron bars,
concrete watertable/sills. East/west elevations mirror: entry-bay bay with
single recess, central bay 3 recesses (paired center, tripled sides),
south stem (T base) courtroom bay nearly 3.5 stories with soldier-coursed
brick recesses, tall paired windows + large fixed transoms at 3rd,
southernmost bay single terra cotta recess. South rear recesses paired.
2009 one-story tan brick detention addition south/east + west ell fill
(modeled simplified low massing); 2011 sheriff's office NE corner is a
separate noncontributing building, NOT modeled.
FOOTPRINT FLAG (major): OSM polygon 57.6x77.0m merges historic courthouse
+ detention addition + sheriff's office into one diagonal blob. Model
roots historic T on the 27.9m NW facade edge, stem inward (SE), detention
as simplified low blocks SW/S; far SW lobe and east sheriff lobe of the
polygon are not fully modeled. Heights: parapet 11.0, central bay 12.6
by photo proportion; Overture area-default 6.5m rejected (3 stories).
Local: u NE along facade, v SE inward. Origin facade centre.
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
 {'gersId':'027eb113-bf9b-4461-871d-c8b9026bde46','version':1,
  'outline':[[-112.3263189,48.632491],[-112.3263967,48.6325345],[-112.3266407,48.6323413],[-112.3265066,48.6322624],[-112.3266434,48.6321481],[-112.3267266,48.6321481],[-112.3267239,48.6319965],[-112.3268044,48.6320382],[-112.3269063,48.6319656],[-112.326689,48.631838],[-112.3265603,48.6319124],[-112.3265952,48.6319302],[-112.3263967,48.6319273],[-112.3263967,48.6319656],[-112.3262761,48.6320542],[-112.326343,48.6320861],[-112.3263779,48.6321605],[-112.3264262,48.6321853],[-112.3263135,48.6322527],[-112.3263725,48.6322819],[-112.3263135,48.6323165],[-112.3262466,48.6322775],[-112.3261232,48.6323786],[-112.3261903,48.632414],[-112.3261633,48.6324379],[-112.3262921,48.6325088],[-112.3263189,48.632491]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "13000446", "027eb113-bf9b-4461-871d-c8b9026bde46"
EU = (0.643, 0.766); EV = (0.766, -0.643); ORIGIN = (-1.75, 28.9)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
PARAPET, CENTRAL = 11.0, 12.6
FLOORS = [(1.25, 2.55), (4.55, 7.05), (7.95, 10.35)]  # basement,2nd,3rd

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def seg(a, bb, inside):
        B.c = tuple(T(*inside)); return T(*a), T(*bb)
    def wall(a, bb, h, inside, mat="wall", h0=0.0, off=0.0):
        s = seg(a, bb, inside); B.wall(s[0], s[1], h, mat, h0, off)
    def rect(a, bb, t, w, h0, h1, inside, mat="accent", trim=True, mull=1):
        s = seg(a, bb, inside); B.rect(s[0], s[1], t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def boxuv(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def block(u0, u1, v0, v1, h, roof_h=None):
        ins = ((u0+u1)/2, (v0+v1)/2)
        wall((u0, v0), (u1, v0), h, ins); wall((u1, v1), (u0, v1), h, ins)
        wall((u0, v1), (u0, v0), h, ins); wall((u1, v0), (u1, v1), h, ins)
        # concrete watertable + parapet cap band
        for a, bb in [((u0, v0), (u1, v0)), ((u1, v1), (u0, v1)),
                      ((u0, v1), (u0, v0)), ((u1, v0), (u1, v1))]:
            s = seg(a, bb, ins); B.strip(s[0], s[1], 0, 0.85, "trim", 0.06)
            s = seg(a, bb, ins); B.strip(s[0], s[1], h-0.42, h, "trim", 0.08)
        rh = roof_h if roof_h is not None else h-0.22
        g.quad("roof", P(T(u0, v0), rh), P(T(u1, v0), rh), P(T(u1, v1), rh),
               P(T(u0, v1), rh), u=6, v=4, normal=[0, 1, 0])
        return ins
    def channel(a, bb, t, inside, w=2.3, floors=FLOORS, paired=True, top=PARAPET):
        # fluted terra cotta recess strip + windows per floor
        rect(a, bb, t, w, 0.85, top-0.4, inside, mat="trim", trim=False, mull=0)
        for (h0, h1) in floors:
            rect(a, bb, t, w-0.55 if paired else 0.85, h0, h1, inside, mull=1 if paired else 0)
    # ---- massing: north bar, central bay, stem, detention ----
    block(-14, 14, 0, 12, PARAPET)
    block(-6.1, 6.1, -0.55, 12, 11.65)          # stepped flanks
    block(-4.3, 4.3, -1.25, 12, CENTRAL)        # central entry bay
    block(-7, 7, 12, 28, PARAPET)               # T stem / south wing
    block(-7, 7, 12, 20.5, 12.3)                # courtroom half-story
    # detention addition, simplified low tan-brick masses (2009)
    block(-32, -13.5, 11, 29, 4.4)
    block(-20, 8, 28, 37.5, 4.7)
    block(7, 11.5, 15, 27, 4.2)
    block(-13.5, -7, 12, 26, 4.2)               # west ell fill
    # ---- north facade ----
    nf = ((-14, 0), (14, 0)); ins = (0, 6)
    for u in (-11.2, -7.6, 7.6, 11.2):
        channel(nf[0], nf[1], (u+14)/28, ins)
    for u in (-13.2, -9.4, 9.4, 13.2):         # wide pilasters
        rect(nf[0], nf[1], (u+14)/28, 1.25, 0.85, PARAPET-0.4, ins, mat="wall", trim=False, mull=0)
    # narrow fluted recesses in stepped flanks
    for u in (-5.15, 5.15):
        ff = ((-6.1, -0.55), (6.1, -0.55))
        channel(ff[0], ff[1], (u+6.1)/12.2, ins, w=1.15, floors=FLOORS[1:], paired=False, top=11.65)
    # central bay: terra cotta surround, doors, mezzanine, panel, eagle, 1938
    cf = ((-4.3, -1.25), (4.3, -1.25))
    rect(cf[0], cf[1], 0.5, 5.5, 2.05, 9.75, ins, mat="trim", trim=False, mull=0)
    s = seg(cf[0], cf[1], ins)
    B.door(s[0], s[1], 0.5, w=2.3, h0=2.15, h1=5.05, double=True, transom=False)
    rect(cf[0], cf[1], 0.5, 3.6, 6.35, 9.35, ins, mull=2)          # mezzanine leaded
    rect(cf[0], cf[1], 0.5, 4.6, 5.25, 6.05, ins, mat="wall", trim=False, mull=0)  # inscription panel
    for i in range(6):  # stars row (small trim blocks on panel)
        rect(cf[0], cf[1], 0.32+i*0.072, 0.16, 5.78, 5.94, ins, mat="accent", trim=False, mull=0)
    # eagle relief: stylized outstretched wings polygon in trim
    B.c = tuple(T(*ins))
    B.poly(s[0], s[1], 0.5, 4.4,
           [(-.5, 10.55), (-.22, 10.15), (-.07, 10.35), (0, 10.95), (.07, 10.35),
            (.22, 10.15), (.5, 10.55), (.30, 9.95), (0, 10.05), (-.30, 9.95)], "trim", 0.10)
    for i in range(4):  # 1938 numerals as cast blocks
        rect(cf[0], cf[1], 0.425+i*0.05, 0.30, 11.35, 11.85, ins, mat="accent", trim=False, mull=0)
    for u in (-3.35, 3.35):  # iron light fixtures
        boxuv(u, -1.55, 0.42, 0.42, 4.35, 4.95, "accent")
    B.c = tuple(T(*ins)); B.steps(s[0], s[1], 0.5, w=4.6, top=2.1, n=6)
    # ---- east / west elevations (mirror) ----
    for side in (-1, 1):
        u = 14*side
        sf = ((u, 0), (u, 12)); sins = (0, 6)
        # entry-bay side recess (on central bay side face)
        bf = ((4.3*side, -1.25), (4.3*side, 6))
        channel(bf[0], bf[1], 0.28, ins, w=1.15, paired=False, top=CENTRAL)
        for v, paired in ((3.2, False), (6.2, True), (9.4, False)):
            channel(sf[0], sf[1], v/12, sins, w=2.6 if not paired else 2.3, paired=True)
        # stem side: courtroom tall windows + transoms, southern channel
        tf = ((7*side, 12), (7*side, 28)); tins = (0, 20)
        for v in (15.2, 18.6):
            rect(tf[0], tf[1], (v-12)/16, 2.0, 4.55, 7.05, tins, mull=1)
            rect(tf[0], tf[1], (v-12)/16, 2.0, 7.95, 10.1, tins, mull=1)
            rect(tf[0], tf[1], (v-12)/16, 2.0, 10.25, 11.75, tins, mull=0)  # large transom
        channel(tf[0], tf[1], (25.5-12)/16, tins, w=1.4, floors=[FLOORS[2]], paired=False)
        rect(tf[0], tf[1], (25.5-12)/16, 1.1, 4.55, 7.05, tins, mat="wall", trim=False, mull=0)
    # south rear of stem: two paired recesses above detention
    rf = ((7, 28), (-7, 28))
    for u in (-3.6, 3.6):
        channel(rf[0], rf[1], (7-u)/14, (0, 20), floors=FLOORS[1:])
    # detention openings: horizontal windows + overhead doors
    df = ((-32, 11), (-13.5, 11))
    for t in (0.2, 0.45, 0.7):
        rect(df[0], df[1], t, 2.2, 1.7, 3.1, (-22, 20), mull=1)
    rect(df[0], df[1], 0.9, 3.2, 0.15, 3.3, (-22, 20), mull=2)
    sf2 = ((-20, 37.5), (8, 37.5))
    for t in (0.18, 0.42, 0.66):
        rect(sf2[0], sf2[1], t, 2.4, 1.8, 3.2, (-6, 32), mull=1)
    rect(sf2[0], sf2[1], 0.88, 3.4, 0.15, 3.4, (-6, 32), mull=2)
    ef = ((11.5, 15), (11.5, 27))
    for t in (0.3, 0.65):
        rect(ef[0], ef[1], t, 1.8, 1.7, 3.0, (9, 21), mull=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Glacier County Courthouse", GERS, B,
      [0.78, 0.70, 0.55, 1], [0.35, 0.34, 0.32, 1], [0.25, 0.16, 0.14, 1],
      PARAPET, CENTRAL,
      "Manual bespoke from S7 + Text-PDF photos pp.40-48 viewed (Photos PDF placeholder). PWA Modern tan brick T-plan, "
      "central entry bay half-story higher, terra cotta surround/inscription panel/eagle relief/1938 blocks, fluted terra cotta "
      "window channels with paired windows, pilasters, courtroom stem, simplified 2009 detention low masses SW/S. Parapet 11.0 "
      "central 12.6 by photo proportion (Overture 6.5 rejected). Footprint merges courthouse+detention+sheriff (57.6x77m); "
      "historic T rooted on NW facade edge, sheriff lobe not modeled, mismatch flagged. No generator, no photo textures.",
      texture="brick")
