#!/usr/bin/env python3
"""MANUAL bespoke: Rialto Theater (98000124), Deer Lodge, 1921, Beaux-Arts.
Read nomination S7 + Photos PDF pp.1,3,5,7 (E elevation; marquee detail;
display-panel detail; rear W looking NE) of 30pp (rest interior).
Evidence: 2-story masonry, rectangular plan long axis E-W, flat main roof,
front (E) mansard red clay tile, glazed-brick facade Main St, rear/sides red
brick running bond; north third projecting entrance pavilion flanked pairs
fluted Corinthian columns, wide entablature + wrought-iron railing, terra-cotta
garland frieze, shaped parapet + terra-cotta shield; 2 pairs aluminium doors,
arched divided transom, marquee canopy on chains (+vertical blade sign photo);
3 six-over-six windows above marquee, globe lights; remaining 2/3 five bays
architrave panels, recessed display + cornice/light, oval stained-glass terra-
cotta frame above, garland panels, entablature dentil cornice/medallions,
parapet 5 panels globe lights, 6 terra-cotta urns vs red mansard; south 1-story
stair enclosure + balcony fire exit; west 1-story projection N 2/3, 3 hopper
windows, full-height vent stack, steel double door; fly loft rear (photo p.7
tall blank brick volume).
Footprint (OSM, named Rialto Cinema) x-19.6..18.6, y-14.3..11.3: facade E
24.5m, auditorium depth 38m, SE front block wider than south wall (lobby/
merged neighbour - modeled as facade block, flagged). Height: area-default
6.5m rejected; facade parapet 9.8, mansard top 11.4, fly loft 12.8 by photo
proportion vs 24.5m facade + door height (flagged).
Local: u=x east (facade u+), v=y north (entrance pavilion v+ third)."""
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
 {'gersId':'9bcf7af0-97d2-4ed4-8b2c-c232bfb545bc','version':1,
  'outline':[[-112.7354464,46.3981068],[-112.7354397,46.3983288],[-112.7359287,46.3983385],[-112.7359366,46.3981509],[-112.7355307,46.3981428],[-112.735532,46.3981098],[-112.7354464,46.3981068]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "98000124", "9bcf7af0-97d2-4ed4-8b2c-c232bfb545bc"
def T(u, v): return [u, v]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
FX = 18.4          # facade plane
PARAPET = 9.8

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main auditorium block x-16..18.4, y-10..10.8, parapet 9.8
    # (facade wall itself built in bays below; sides/rear here, red brick =
    #  accent material so glazed facade can be light wall colour)
    for seg, h, mat in [(S(18.4,10.8,-16,10.8),PARAPET,"roof"),
                        (S(-16,-10,18.4,-10),PARAPET,"roof"),
                        (S(-16,10.8,-16,-10),12.0,"roof")]:   # fly-loft rear wall taller
        B.wall(seg[0], seg[1], h, mat, 0, 0)
        B.strip(seg[0], seg[1], h-0.4, h, "trim", 0.12)
    # fly loft volume west x-16..-7 raised to 12.8, flat roof; main flat roof 9.4
    for seg in [S(-7,-10,-7,10.8)]:
        B.wall(seg[0], seg[1], 12.0, "roof", PARAPET, 0)
    B.box("roof", -16, -7, -10, 10.8, 11.75, 12.0)
    B.box("roof", -7, 16.6, -10, 10.8, 9.15, 9.4)
    # SE front block south wall (facade wider than auditorium)
    B.wall(*S(11.5,-14.1,18.4,-14.1), PARAPET, "roof", 0, 0)
    B.wall(*S(11.5,-10,11.5,-14.1), PARAPET, "roof", 0, 0)
    B.box("roof", 11.5, 16.6, -14.1, -10, 9.15, 9.4)
    # --- east facade (glazed light brick), y-14.1..10.8
    fac = S(FX, -14.1, FX, 10.8)
    B.wall(fac[0], fac[1], PARAPET, "wall", 0, 0)
    B.strip(fac[0], fac[1], 0, 0.55, "trim", 0.06)
    def at_v(v): return (v+14.1)/24.9
    # entablature across whole front: architrave, medallion frieze, dentil cornice
    B.strip(fac[0], fac[1], 7.55, 7.85, "trim", 0.16)
    B.strip(fac[0], fac[1], 7.85, 8.55, "wall", 0.20)
    B.strip(fac[0], fac[1], 8.55, 8.95, "trim", 0.34)
    for i in range(46):  # dentils
        B.rect(fac[0], fac[1], (i+0.5)/46, 0.22, 8.55, 8.85, mat="trim", trim=False, mullions=0)
    for i in range(9):   # frieze medallions
        B.disc(fac[0], fac[1], (i+0.5)/9, 0.55, 8.2, "trim", 0.24, seg=12)
    # parapet panels + globe lights (5 over display bays)
    bay_vs = [-11.6, -8.3, -5.0, -1.7, 1.6]
    for v in bay_vs:
        B.rect(fac[0], fac[1], at_v(v), 2.5, 9.05, 9.65, mat="wall", trim=True, mullions=0)
        B.disc(fac[0], fac[1], at_v(v), 0.42, 9.35, "trim", 0.16, seg=12)
    # five display bays: architrave panel, recessed display+light cornice, oval window, garland panel
    for v in bay_vs:
        B.rect(fac[0], fac[1], at_v(v), 2.55, 0.55, 6.9, mat="wall", trim=True, mullions=0)
        B.rect(fac[0], fac[1], at_v(v), 1.65, 0.85, 3.15, mat="accent", trim=True, mullions=0)  # poster display
        B.strip(S(FX, v-1.05, FX, v+1.05)[0], S(FX, v-1.05, FX, v+1.05)[1], 3.3, 3.62, "trim", 0.24)
        # oval stained-glass window, terra-cotta frame
        B.poly(fac[0], fac[1], at_v(v), 1.15,
               [(0.5*math.cos(2*math.pi*i/16), 5.35+0.78*math.sin(2*math.pi*i/16)) for i in range(16)], "trim", 0.10)
        B.poly(fac[0], fac[1], at_v(v), 0.92,
               [(0.5*math.cos(2*math.pi*i/16), 5.35+0.62*math.sin(2*math.pi*i/16)) for i in range(16)], "accent", 0.14)
        B.rect(fac[0], fac[1], at_v(v), 2.2, 6.95, 7.45, mat="trim", trim=False, mullions=2)  # garland panel
    # pilaster strips between bays
    for v in (-13.25, -9.95, -6.65, -3.35, -0.05, 3.25):
        B.rect(fac[0], fac[1], at_v(v), 0.5, 0.55, 7.55, mat="wall", trim=False, mullions=0)
    # --- entrance pavilion, north third y3.6..10.8, projecting 0.55
    pav = S(FX+0.55, 3.6, FX+0.55, 10.8)
    B.wall(pav[0], pav[1], 8.95, "wall", 0, 0)
    for seg in [S(FX,3.6,FX+0.55,3.6), S(FX+0.55,10.8,FX,10.8)]:
        B.wall(seg[0], seg[1], 8.95, "wall", 0, 0)
    def at_p(v): return (v-3.6)/7.2
    # paired fluted Corinthian columns flanking pavilion (2 pairs)
    for v in (4.15, 4.85, 9.55, 10.25):
        B.column(FX+0.95, v, 0.55, 7.55, r=0.26, mat="trim")
        B.box("trim", FX+0.62, FX+1.28, v-0.33, v+0.33, 7.15, 7.6)   # capital
        B.box("trim", FX+0.62, FX+1.28, v-0.33, v+0.33, 0.55, 1.05)  # base
    # pavilion entablature + garland frieze + iron railing + shaped parapet/shield
    B.strip(pav[0], pav[1], 7.55, 8.55, "wall", 0.30)
    for t in (0.2, 0.4, 0.6, 0.8):
        B.disc(pav[0], pav[1], t, 0.6, 8.05, "trim", 0.36, seg=12)
    B.strip(pav[0], pav[1], 8.55, 8.95, "trim", 0.42)
    for i in range(18):  # wrought-iron railing balusters
        B.rect(pav[0], pav[1], (i+0.5)/18, 0.07, 8.95, 9.75, mat="accent", trim=False, mullions=0)
    B.strip(pav[0], pav[1], 9.68, 9.82, "accent", 0.18)
    # shaped central parapet + shield
    B.box("wall", FX+0.1, FX+0.75, 5.9, 8.5, 8.95, 10.55)
    g.triangle("wall", P([FX+0.75,5.9],10.55), P([FX+0.75,8.5],10.55), P([FX+0.75,7.2],11.15))
    B.disc(pav[0], pav[1], at_p(7.2), 0.95, 9.85, "trim", 0.30, seg=14)  # shield
    # entrance: 2 pairs aluminium doors, arched divided transom, marquee
    for v in (6.15, 8.25):
        B.door(pav[0], pav[1], at_p(v), w=1.75, h0=0.15, h1=2.85, double=True, transom=True)
    B.arch(pav[0], pav[1], at_p(7.2), 4.3, 3.35, 4.65, mat="accent")
    # 3 six-over-six windows above marquee + globe lights
    for v in (5.5, 7.2, 8.9):
        B.rect(pav[0], pav[1], at_p(v), 1.05, 5.15, 7.15, mullions=1)
    for v in (4.35, 10.05):
        B.disc(pav[0], pav[1], at_p(v), 0.5, 6.15, "trim", 0.20, seg=12)
    # marquee canopy on chains + vertical blade sign (photo pp.1,3)
    B.box("accent", FX+0.55, FX+3.6, 4.7, 9.7, 3.55, 3.95)
    B.box("trim", FX+3.35, FX+3.65, 4.7, 9.7, 3.15, 3.95)          # marquee fascia
    for v in (4.95, 9.45):                                          # chains (diagonal approx)
        for i in range(5):
            B.box("accent", FX+1.1+i*0.55, FX+1.28+i*0.55, v-0.05, v+0.05, 4.0+i*0.42, 4.14+i*0.42)
    B.box("accent", FX+2.2, FX+3.9, 9.55, 9.85, 3.95, 7.6)         # blade sign
    B.box("trim", FX+2.35, FX+3.75, 9.82, 9.92, 4.3, 7.25)
    # --- front mansard, red tile (roof material), behind parapet + 6 urns
    B.roof_quad("roof", (T(FX-0.15,-14.0),PARAPET), (T(FX-0.15,10.7),PARAPET),
                (T(FX-2.3,10.7),11.15), (T(FX-2.3,-14.0),11.15))
    B.box("roof", FX-2.6, FX-2.05, -14.0, 10.7, 11.0, 11.2)
    for v in (-12.9, -9.9, -6.6, -3.3, 0.0, 3.0):                  # 6 terra-cotta urns
        g.cylinder("trim", [FX-0.15, PARAPET, -v], 0.20, 0.45, segments=10)
        g.cylinder("trim", [FX-0.15, PARAPET+0.42, -v], 0.29, 0.36, segments=10)
        g.cylinder("trim", [FX-0.15, PARAPET+0.75, -v], 0.14, 0.2, segments=10)
    # --- south side: stair enclosure + fire-escape exit (exposed west part)
    B.box("roof", -4.0, 1.5, -11.6, -10.0, 0, 3.1)
    sseg = S(1.5,-11.6,-4.0,-11.6)
    B.door(sseg[0], sseg[1], 0.3, w=1.05, h0=0.15, h1=2.45, transom=False)
    B.rect(sseg[0], sseg[1], 0.72, 0.85, 1.15, 2.45)
    south = S(-16,-10,18.4,-10)
    for t in (0.12, 0.30, 0.68, 0.86):
        B.rect(south[0], south[1], t, 1.0, 5.6, 7.5)
    B.door(south[0], south[1], 0.5, w=1.1, h0=4.6, h1=6.8, transom=False)  # balcony fire exit
    B.box("accent", -1.6, 0.6, -11.3, -10.0, 4.45, 4.62)           # fire-escape landing
    north = S(18.4,10.8,-16,10.8)
    for t in (0.18, 0.42, 0.72):
        B.rect(north[0], north[1], t, 1.0, 5.6, 7.5)
    # --- west rear: 1-story projection N 2/3, 3 hoppers, vent stack, steel doors
    B.box("roof", -19.5, -16.0, -2.5, 10.6, 0, 3.5)
    B.box("roof", -19.7, -15.9, -2.7, 10.8, 3.5, 3.72)
    wseg = S(-19.5,10.6,-19.5,-2.5)
    for t in (0.2, 0.5, 0.8):
        B.rect(wseg[0], wseg[1], t, 1.05, 1.55, 2.75, mullions=1)
    rear = S(-16,-10,-16,10.8)
    B.box("roof", -16.85, -16.0, -4.6, -3.7, 0, 12.55)           # vent stack past roof
    B.door(rear[0], rear[1], 0.16, w=1.8, h0=0.15, h1=2.7, double=True, transom=False)
    for t in (0.62, 0.82):
        B.rect(rear[0], rear[1], t, 1.0, 6.2, 8.0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rialto Theater", GERS, B,
      [0.87,0.83,0.74,1], [0.55,0.26,0.18,1], [0.16,0.20,0.24,1], PARAPET, 12.55,
      "Manual bespoke from nomination S7 + Photos pp.1,3,5,7 viewed. Glazed light-brick Beaux-Arts facade E: 5 display bays oval stained-glass, entablature/dentils/medallions, parapet globes, 6 urns, red-tile mansard; N entrance pavilion paired Corinthian columns, shaped parapet/shield, marquee+blade sign, 3 windows above; red-brick sides/rear, fly loft 12.0m, W 1-story projection+vent stack. Parapet 9.8/mansard 11.15/fly-loft 12.0 by photo proportion (area-default 6.5 rejected, flagged). No generator, no photo textures.",
      texture="brick")
