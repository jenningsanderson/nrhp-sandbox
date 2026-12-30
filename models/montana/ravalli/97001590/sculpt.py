#!/usr/bin/env python3
"""MANUAL bespoke: Summers-Quast Farmstead house (97001590), Corvallis, 1904.
Read S7 + Photos pp.1,3,5,7 (house; pp.9-17 outbuildings NOT in footprint, omitted).
Evidence: 2.5-storey Colonial Revival, symmetrical, centred entrance, three-ranked
west facade, rectangular mass, hipped roof, double cornice under short eaves;
full-length front porch wraps north+south sides ~3/4, hipped porch roof, round
columns, square-baluster balustrade+frieze, lattice skirting, centred gabled
pediment over entrance steps; entrance transom+sidelights, wood door upper glazing,
recessed between flanking 1-storey octagonal bays w/ cottage windows + leaded
transoms; triplet sash above entrance; four gabled dormers, pedimented gable ends
fishscale shingles, two casements each; single/paired 1-over-1 double-hung, wide
surrounds lug sills; narrow clapboard, cornerboards, watertable over parged stone
foundation; north picture window replacement, south door to porch; 1952 Florida
Room rear (east) NE offset, 1 storey + 2nd-floor deck, large multi-pane windows,
gable-hood door + concrete stoop, clapboard railing to deck.
Photos p.1 west front, p.3/p.5 side porches, p.7 east Florida Room.
Footprint 17.6x15.0m includes wrap porch + Florida Room; main/porch/addition split
by hand inside polygon (flagged). Heights: Overture ML 5.51m is not an eave for a
2.5-storey house (manifest conflict) - eave 6.55 / ridge 9.15 by photo proportion
(2 full storeys + dormer storey), flagged override. x=east,y=north.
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
 {'gersId':'a5df60b6-cd41-4dc2-a5f1-5046ba03adce','version':2,
  'outline':[[-114.1130145,46.3276182],[-114.1132366,46.3276241],[-114.1132439,46.3274933],[-114.1130791,46.3274889],[-114.1130778,46.3275128],[-114.1130205,46.3275113],[-114.1130145,46.3276182]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "97001590", "a5df60b6-cd41-4dc2-a5f1-5046ba03adce"
EAVE, TOTAL = 6.55, 9.15
# main block, porch outer, florida room
MX0, MX1, MY0, MY1 = -5.6, 4.3, -5.2, 5.2
PX0, PY0, PY1 = -8.35, -7.45, 7.1      # porch west/north/south outer edges
FX1, FY0, FY1 = 9.0, -5.1, 6.55        # Florida room east block

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    main_faces = {"west": ([MX0, MY0], [MX0, MY1]), "south": ([MX0, MY0], [MX1, MY0]),
                  "east": ([MX1, MY1], [MX1, MY0]), "north": ([MX1, MY1], [MX0, MY1])}
    for a, bb in main_faces.values():
        B.wall(a, bb, 0.65, "trim", 0, 0.05)            # parged stone foundation
        B.wall(a, bb, EAVE, "wall", 0.65, 0)            # narrow clapboard (white)
        B.strip(a, bb, 0.62, 0.85, "trim", 0.09)        # watertable
        B.strip(a, bb, EAVE - 0.42, EAVE - 0.2, "trim", 0.12)   # double cornice
        B.strip(a, bb, EAVE - 0.2, EAVE, "trim", 0.2)
    for cx, cy in [(MX0, MY0), (MX0, MY1), (MX1, MY0), (MX1, MY1)]:  # cornerboards
        B.box("trim", cx - .11, cx + .11, cy - .11, cy + .11, 0.65, EAVE - 0.42)
    B.hip(MX0, MX1, MY0, MY1, EAVE, TOTAL, inset=4.4, mat="roof", over=0.38)
    # --- four gabled dormers, fishscale pediments, paired casements
    def dormer_west(yc):
        B.box("wall", MX0 - 0.75, MX0 + 1.3, yc - 1.05, yc + 1.05, 6.25, 7.95)
        B.gable(MX0 - 0.95, MX0 + 1.45, yc - 1.05, yc + 1.05, 7.95, 8.85,
                axis="x", mat="roof", over=0.15, gable_mat="trim")
        f = ([MX0 - 0.75, yc - 1.05], [MX0 - 0.75, yc + 1.05])
        for t in (0.33, 0.67):
            B.rect(f[0], f[1], t, 0.62, 6.8, 7.75, mullions=0)
        B.disc(f[0], f[1], 0.5, 0.34, 8.3, mat="trim", ring=False)  # pediment ornament
    def dormer_side(xc, yface, sign):
        y0, y1 = (yface - 0.75, yface + 1.3) if sign < 0 else (yface - 1.3, yface + 0.75)
        B.box("wall", xc - 1.05, xc + 1.05, y0, y1, 6.25, 7.68)
        B.gable(xc - 1.05, xc + 1.05, y0, y1, 7.68, 8.48, axis="y",
                mat="roof", over=0.15, gable_mat="trim")
        f = ([xc - 1.05, yface + sign * 0.75], [xc + 1.05, yface + sign * 0.75])
        if sign > 0: f = (f[1], f[0])
        for t in (0.33, 0.67):
            B.rect(f[0], f[1], t, 0.62, 6.62, 7.48, mullions=0)
    dormer_west(-2.7); dormer_west(2.7)          # two front dormers (p.1)
    dormer_side(0.5, MY1, +1)                   # north dormer (p.3/p.5)
    dormer_side(0.5, MY0, -1)                   # south dormer (text: four total)
    # --- west facade: triplet above entrance, paired outer upper, octagonal bays
    w = main_faces["west"]
    def tw(y): return (y - MY0) / (MY1 - MY0)
    B.rect(w[0], w[1], tw(0), 1.75, 4.3, 5.88, mullions=2)        # triplet sash
    for y in (-3.6, 3.6):
        B.rect(w[0], w[1], tw(y), 1.4, 4.3, 5.88, mullions=1)    # paired 1-over-1
    # octagonal 1-storey bays flanking entrance (chamfered boxes west of facade)
    for yc in (-3.6, 3.6):
        B.box("wall", MX0 - 0.85, MX0 + 0.1, yc - 1.25, yc + 1.25, 0.65, 3.35)
        for sgn in (-1, 1):  # chamfer faces
            a = [MX0 - 0.85, yc + sgn * 0.75]; bb = [MX0 - 0.25, yc + sgn * 1.25]
            B.wall(a, bb, 3.35, "wall", 0.65, 0)
            B.rect(a, bb, 0.5, 0.62, 1.25, 2.85, mullions=0)
        bf = ([MX0 - 0.85, yc - 0.75], [MX0 - 0.85, yc + 0.75])
        B.rect(bf[0], bf[1], 0.5, 1.25, 1.2, 2.9, mullions=1)      # cottage window
        B.rect(bf[0], bf[1], 0.5, 1.25, 2.55, 2.9, mat="trim", trim=False, mullions=2)  # leaded transom
    # entrance: door + sidelights + transom, recessed centre
    B.door(w[0], w[1], tw(0), w=1.15, h0=0.75, h1=2.9, transom=True)
    for y in (-1.05, 1.05):
        B.rect(w[0], w[1], tw(y), 0.5, 0.85, 2.9, mullions=0)     # sidelights
    # --- wrap porch: west full + north/south 3/4, hipped roof, round columns
    # deck + lattice skirting
    B.box("trim", PX0, MX0 + 0.1, PY0, PY1, 0, 0.62)
    B.box("trim", MX0, 2.6, MY1, PY1, 0, 0.62)       # north porch deck
    B.box("trim", MX0, 2.6, PY0, MY0, 0, 0.62)       # south porch deck
    for a, bb in [([PX0, PY0], [PX0, PY1]), ([PX0, PY1], [2.6, PY1]), ([2.6, PY0], [PX0, PY0])]:
        B.strip(a, bb, 0.08, 0.55, "wall", 0.03)   # lattice skirt (dark recess)
    # hipped porch roofs (west strip + side strips, overlapping hips read as wrap)
    B.hip(PX0, MX0 + 0.35, PY0, PY1, 3.55, 3.98, inset=1.35, mat="roof", over=0.28)
    B.hip(MX0 - 0.2, 2.6, MY1 - 0.35, PY1, 3.55, 3.95, inset=1.1, mat="roof", over=0.28)
    B.hip(MX0 - 0.2, 2.6, PY0, MY0 + 0.35, 3.55, 3.95, inset=1.1, mat="roof", over=0.28)
    # centred gabled pediment over entrance, front of porch roof
    B.gable(PX0 - 0.35, PX0 + 1.7, -1.55, 1.55, 3.62, 4.32, axis="x",
            mat="roof", over=0.14, gable_mat="trim")
    # round columns + frieze + balustrade
    col_pts = [(PX0 + 0.22, y) for y in (-6.9, -4.6, -2.3, -1.15, 1.15, 2.3, 4.6, 6.55)]
    col_pts += [(x, PY1 - 0.22) for x in (-5.6, -3.2, -0.8, 1.6, 2.45)]
    col_pts += [(x, PY0 + 0.22) for x in (-5.6, -3.2, -0.8, 1.6, 2.45)]
    for x, y in col_pts:
        B.column(x, y, 0.62, 3.55, r=0.09, mat="trim")
    def rail(a, bb):
        B.strip(a, bb, 3.28, 3.52, "trim", 0.02)     # frieze band
        B.strip(a, bb, 1.42, 1.56, "trim", 0.02)     # handrail
        L = math.hypot(bb[0]-a[0], bb[1]-a[1]); n = max(2, int(L / 0.34))
        for i in range(n):
            t = (i + .5) / n
            # leave entrance gap on west rail centre
            if abs(a[0] - PX0) < 0.01 and abs(bb[0] - PX0) < 0.01 and abs((a[1] + (bb[1]-a[1])*t)) < 1.05:
                continue
            B.rect(a, bb, t, 0.07, 0.68, 1.42, mat="trim", trim=False, mullions=0)
    rail([PX0 + 0.1, PY0 + 0.1], [PX0 + 0.1, PY1 - 0.1])
    rail([PX0 + 0.1, PY1 - 0.1], [2.55, PY1 - 0.1])
    rail([2.55, PY0 + 0.1], [PX0 + 0.1, PY0 + 0.1])
    wf = ([PX0, PY0], [PX0, PY1])
    B.steps(wf[0], wf[1], 0.5, w=2.0, top=0.62, n=4)  # entrance steps west
    # --- north / south facades
    n, s = main_faces["north"], main_faces["south"]
    def tx(x): return (MX1 - x) / (MX1 - MX0)   # north face runs east->west
    def txs(x): return (x - MX0) / (MX1 - MX0)
    for x in (-3.8, -0.6, 2.6):
        B.rect(n[0], n[1], tx(x), 1.35, 4.15, 5.95, mullions=1)
        B.rect(s[0], s[1], txs(x), 1.35, 4.15, 5.95, mullions=1)
    B.rect(n[0], n[1], tx(2.9), 2.3, 1.25, 2.95, mullions=2)   # north picture window
    B.rect(n[0], n[1], tx(-3.4), 1.5, 1.25, 2.95, mullions=1)
    B.door(s[0], s[1], txs(-0.8), w=1.05, h0=0.62, h1=2.85, transom=False)  # south door to porch
    B.rect(s[0], s[1], txs(2.6), 1.5, 1.25, 2.95, mullions=1)
    B.rect(s[0], s[1], txs(-3.8), 1.5, 1.25, 2.95, mullions=1)
    # porch-end stairs north/south (text)
    B.steps([2.6, PY1], [MX0, PY1], 0.06, w=1.4, top=0.62, n=3)
    B.steps([MX0, PY0], [2.6, PY0], 0.94, w=1.4, top=0.62, n=3)
    # --- Florida Room (1952), east NE offset, 1 storey + deck
    B.box("wall", MX1 - 0.1, FX1, FY0, FY1, 0.5, 3.35)
    B.box("trim", MX1 - 0.1, FX1, FY0, FY1, 0, 0.5)             # concrete foundation
    B.box("roof", MX1 - 0.25, FX1 + 0.15, FY0 - 0.15, FY1 + 0.15, 3.35, 3.62)  # deck slab
    # clapboard deck railing (solid parapet, text)
    for a, bb in [([FX1, FY0], [FX1, FY1]), ([FX1, FY1], [MX1, FY1]), ([MX1, FY0], [FX1, FY0])]:
        B.wall(a, bb, 4.45, "wall", 3.62, -0.06)
        B.strip(a, bb, 4.38, 4.52, "trim", -0.02)
    ef = ([FX1, FY0], [FX1, FY1])
    for t in (0.16, 0.38, 0.60):                                # large multi-pane windows east
        B.rect(ef[0], ef[1], t, 1.85, 1.05, 2.95, mullions=2)
    B.door(ef[0], ef[1], 0.82, w=1.05, h0=0.55, h1=2.75, transom=False)
    B.gable(FX1 - 0.1, FX1 + 0.95, 3.55, 5.35, 2.95, 3.55, axis="x",
            mat="roof", over=0.12, gable_mat="trim")            # projecting gable hood (p.7)
    B.steps(ef[0], ef[1], 0.82, w=1.7, top=0.55, n=3)           # concrete stoop
    nf2 = ([FX1, FY1], [MX1, FY1])
    for t in (0.3, 0.65):
        B.rect(nf2[0], nf2[1], t, 1.7, 1.05, 2.95, mullions=2)
    sf2 = ([MX1, FY0], [FX1, FY0])
    for t in (0.35, 0.7):
        B.rect(sf2[0], sf2[1], t, 1.7, 1.05, 2.95, mullions=2)
    # east main-facade windows above Florida deck
    e = main_faces["east"]
    for t in (0.25, 0.55, 0.85):
        B.rect(e[0], e[1], t, 1.3, 4.6, 6.0, mullions=1)
    # chimneys (p.5/p.7 small stacks on ridge)
    B.chimney(0.8, 0.6, 7.6, 9.75, w=0.62, mat="wall")
    B.chimney(-2.6, -1.2, 7.6, 9.6, w=0.55, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Summers-Quast Farmstead", GERS, B,
        [0.92, 0.90, 0.85, 1], [0.38, 0.36, 0.34, 1], [0.16, 0.20, 0.24, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed (outbuildings pp.9-17 not in "
        "footprint, omitted). White narrow clapboard 2.5-storey Colonial Revival, hipped "
        "roof, four fishscale-pediment dormers, wrap porch w/ round columns, balustrade, "
        "lattice skirt, entrance pediment, octagonal bays, triplet sash; 1952 Florida "
        "Room east w/ deck parapet. Height override flagged: Overture ML 5.51m cannot be "
        "eave of 2.5 storeys; eave 6.55/ridge 9.15m by photo proportion. Footprint split "
        "main/porch/Florida inferred inside polygon. No generator, no photo textures.",
        texture="clapboard")
