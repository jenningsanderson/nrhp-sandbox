#!/usr/bin/env python3
"""MANUAL bespoke: Newman House (87001835), 216 N. Church, Bozeman, 1890-91.
Read inventory/nomination physical description + Photos PDF p.1 viewed
(caption p.2: looking E, April 1987), cache-first, no NPS fetch.
Evidence: detached two-story Queen Anne, L-shaped plan, hipped-roof open
porch in interior of ell with spindle railing, fretwork, turned wooden
posts; two entrances on front (west) facade, paneled doors with single
lights; 1-over-1 double-hung sash with 2-over-2 storm windows; frame
clapboard; gable roof with shed roof to rear, wood shingles; corner
boards with decorative capitals at eave line; gable ends decorative
shinglework and scroll/spindle vergeboard. Photo p.1: tall front-gable
section at left (north) with small attic window, tall upper window,
door+window below; recessed porch at right (south) under hipped roof
with spindle rail; main side-gable roof behind porch section; cars
obscure base; detached garage at right rear is separate, NOT modeled.
Footprint (13.3 x 9.9 m): north main bar x[-6.3,7] y[-1.2,4.4] plus
south wing x[-4.9,2.8] y[-5.5,-1.2]; west recess x[-6.3,-4.9] south of
main bar is the ell interior where the porch sits. Model follows that
massing; porch fills the recess and projects 0.2 m west of footprint.
Heights: Overture 7.0 m taken as front-gable eave zone, total 8.87 m as
gable peak (manifest total); south wing eave lower per photo.
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
No generic generator, no photo textures.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'b3cbe4eb-610c-4f9a-8b28-cef2e44305ba','version':1,
  'outline':[[-111.0299186,45.682175],[-111.0300893,45.6821763],[-111.0300901,45.6821264],[-111.0300717,45.6821263],[-111.0300723,45.6820878],[-111.0299736,45.6820871],[-111.0299731,45.6821222],[-111.0299194,45.6821218],[-111.0299186,45.682175]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture, P
from manual_common import Builder, footprint

ROOT = _REPO
REF, GERS = "87001835", "b3cbe4eb-610c-4f9a-8b28-cef2e44305ba"
EAVE, PEAK = 6.3, 8.87

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def box_walls(x0, x1, y0, y1, h0, h1, mat="wall"):
        ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref

    def gable_roof(x0, x1, y0, y1, eave, top, axis, over=0.38):
        # axis 'x': ridge E-W, gable ends W/E; axis 'y': ridge N-S, ends S/N
        if axis == "x":
            ry = (y0 + y1) / 2
            g.quad("roof", P([x0 - over, y0 - over], eave), P([x1 + over, y0 - over], eave),
                   P([x1 + over, ry], top), P([x0 - over, ry], top), u=5, v=2)
            g.quad("roof", P([x1 + over, y1 + over], eave), P([x0 - over, y1 + over], eave),
                   P([x0 - over, ry], top), P([x1 + over, ry], top), u=5, v=2)
            for x in (x0, x1):
                g.triangle("wall", P([x, y0], eave), P([x, y1], eave), P([x, ry], top))
        else:
            rx = (x0 + x1) / 2
            g.quad("roof", P([x1 + over, y0 - over], eave), P([x1 + over, y1 + over], eave),
                   P([rx, y1 + over], top), P([rx, y0 - over], top), u=5, v=2)
            g.quad("roof", P([x0 - over, y1 + over], eave), P([x0 - over, y0 - over], eave),
                   P([rx, y0 - over], top), P([rx, y1 + over], top), u=5, v=2)
            for y in (y0, y1):
                g.triangle("wall", P([x0, y], eave), P([x1, y], eave), P([rx, y], top))

    def sash(a, b, t, ref, w=0.95, h0=1.15, h1=2.85):
        B.window(a, b, t, w, h0, h1, ref=ref)
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035,
               "trim", 0.09, ref)

    # --- north main bar (front-gable west end) + lower rear east portion
    box_walls(-6.3, 2.8, -1.2, 4.4, 0, 0.45, "roof")
    refN = box_walls(-6.3, 2.8, -1.2, 4.4, 0.45, EAVE)
    gable_roof(-6.3, 2.8, -1.2, 4.4, EAVE, PEAK, "x")
    box_walls(2.8, 7.0, -1.7, 4.4, 0, 0.45, "roof")
    refR = box_walls(2.8, 7.0, -1.7, 4.4, 0.45, 5.5)
    # shed roof to rear: single slope down to east
    g.quad("roof", P([2.6, -2.0], 6.15), P([7.35, -2.0], 5.5),
           P([7.35, 4.7], 5.5), P([2.6, 4.7], 6.15), u=4, v=3)
    g.triangle("wall", P([2.8, 4.4], 5.5), P([7.0, 4.4], 5.5), P([2.8, 4.4], 6.15))
    g.triangle("wall", P([7.0, -1.7], 5.5), P([2.8, -1.7], 5.5), P([2.8, -1.7], 6.15))

    # --- south wing (side-gable mass behind porch)
    box_walls(-4.9, 2.8, -5.5, -1.2, 0, 0.45, "roof")
    refS = box_walls(-4.9, 2.8, -5.5, -1.2, 0.45, 5.7)
    gable_roof(-4.9, 2.8, -5.5, -1.2, 5.7, 7.85, "y")

    # corner boards with decorative capitals at eave line
    for a, b, ref, h in [([-6.3, 4.4], [-6.3, -1.2], refN, EAVE),
                         ([-4.9, -1.2], [-4.9, -5.5], refS, 5.7),
                         ([-4.9, -5.5], [2.8, -5.5], refS, 5.7),
                         ([7.0, 4.4], [-6.3, 4.4], refN, EAVE)]:
        for t in (0.012, 0.988):
            B.pilaster(a, b, t, 0.22, 0.45, h - 0.05, mat="trim", off=0.07, ref=ref)

    # decorative shinglework gable panels (trim-tone inset triangles) + vergeboard
    def shingle_gable_west(x, y0, y1, eave, top):
        ry = (y0 + y1) / 2
        g.triangle("roof", P([x - 0.06, y0 + 0.55], eave + 0.15),
                   P([x - 0.06, y1 - 0.55], eave + 0.15), P([x - 0.06, ry], top - 0.35))
    def shingle_gable_south(y, x0, x1, eave, top):
        rx = (x0 + x1) / 2
        g.triangle("roof", P([x0 + 0.55, y - 0.06], eave + 0.15),
                   P([x1 - 0.55, y - 0.06], eave + 0.15), P([rx, y - 0.06], top - 0.35))
    shingle_gable_west(-6.3, -1.2, 4.4, EAVE, PEAK)
    shingle_gable_south(-5.5, -4.9, 2.8, 5.7, 7.85)

    # west front-gable facade: attic window, tall upper, door + window below
    wf = ([-6.3, 4.4], [-6.3, -1.2])
    B.window(wf[0], wf[1], 0.5, 0.55, 7.35, 8.05, ref=refN)     # attic light
    sash(wf[0], wf[1], 0.5, refN, w=1.0, h0=3.85, h1=5.75)     # tall upper sash
    B.door(wf[0], wf[1], 0.68, w=1.0, h0=0.5, h1=2.65, ref=refN)  # entrance 1
    sash(wf[0], wf[1], 0.3, refN)
    B.steps(wf[0], wf[1], 0.68, w=1.4, top=0.5, nsteps=3, ref=refN)
    # north elevation windows (inferred regular, unseen in photo)
    nf = ([7.0, 4.4], [-6.3, 4.4])
    for t in (0.18, 0.38, 0.58, 0.8):
        sash(nf[0], nf[1], t, refN, h0=3.8, h1=5.55)
        sash(nf[0], nf[1], t, refN)
    # south wing: south gable windows, east windows
    sf = ([-4.9, -5.5], [2.8, -5.5])
    B.window(sf[0], sf[1], 0.5, 0.55, 6.35, 7.0, ref=refS)
    sash(sf[0], sf[1], 0.32, refS, h0=3.55, h1=5.2)
    sash(sf[0], sf[1], 0.68, refS, h0=3.55, h1=5.2)
    sash(sf[0], sf[1], 0.5, refS)
    ef = ([2.8, -5.5], [2.8, 4.4])
    for t in (0.15, 0.38, 0.68, 0.88):
        sash(ef[0], ef[1], t, refS, h0=3.6, h1=5.25)
        sash(ef[0], ef[1], t, refS)
    # south wing west wall behind porch: entrance 2 + window, upper windows
    sw = ([-4.9, -1.2], [-4.9, -5.5])
    B.door(sw[0], sw[1], 0.62, w=1.0, h0=0.5, h1=2.65, ref=refS)
    sash(sw[0], sw[1], 0.28, refS)
    sash(sw[0], sw[1], 0.3, refS, h0=3.6, h1=5.3)
    sash(sw[0], sw[1], 0.7, refS, h0=3.6, h1=5.3)

    # --- hipped-roof open porch in ell recess: turned posts, spindle rail, fretwork
    box_walls(-6.5, -4.9, -5.3, -1.4, 0, 0.45, "roof")          # porch floor
    # hipped porch roof
    x0, x1, y0, y1, eave, top = -6.85, -4.7, -5.65, -1.05, 3.35, 4.2
    ry0, ry1 = y0 + 0.85, y1 - 0.85; rx = (x0 + x1) / 2
    g.quad("roof", P([x0, y0], eave), P([x0, y1], eave), P([rx, ry1], top), P([rx, ry0], top), u=3, v=1)
    g.quad("roof", P([x1, y1], eave), P([x1, y0], eave), P([rx, ry0], top), P([rx, ry1], top), u=3, v=1)
    g.triangle("roof", P([x0, y1], eave), P([x1, y1], eave), P([rx, ry1], top))
    g.triangle("roof", P([x1, y0], eave), P([x0, y0], eave), P([rx, ry0], top))
    # fretwork band under porch eave (front + south return)
    B.strip([-6.55, -1.35], [-6.55, -5.35], 3.0, 3.32, "trim", 0.05, [-5.7, -3.35])
    B.strip([-6.55, -5.35], [-4.9, -5.35], 3.0, 3.32, "trim", 0.05, [-5.7, -3.35])
    for i in range(13):                                        # fretwork spindles
        y = -1.6 - i * 0.29
        g.box("trim", [-6.58, 3.16, -y], [0.05, 0.32, 0.05])
    # turned posts (column + capital/base blocks)
    for y in (-5.2, -3.35, -1.5):
        B.column([-6.42, y], 0.09, 0.45, 3.05, mat="trim", seg=10)
        g.box("trim", [-6.42, 2.98, -y], [0.26, 0.16, 0.26])
        g.box("trim", [-6.42, 0.55, -y], [0.24, 0.2, 0.24])
    B.column([-5.0, -5.2], 0.09, 0.45, 3.05, mat="trim", seg=10)
    # spindle railing: rails + balusters, front (gap at steps) and south return
    def rail(a, b, ref):
        B.strip(a, b, 1.22, 1.32, "trim", 0.03, ref)
        B.strip(a, b, 0.52, 0.6, "trim", 0.03, ref)
        import math
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L / 0.16)
        for i in range(n + 1):
            x = a[0] + (b[0] - a[0]) * i / max(n, 1)
            y = a[1] + (b[1] - a[1]) * i / max(n, 1)
            g.box("trim", [x, 0.91, -y], [0.045, 0.62, 0.045])
    rail([-6.42, -1.5], [-6.42, -2.55], [-5.7, -3.35])
    rail([-6.42, -4.15], [-6.42, -5.2], [-5.7, -3.35])
    rail([-6.42, -5.2], [-5.0, -5.2], [-5.7, -3.35])
    B.steps([-6.5, -1.4], [-6.5, -5.3], 0.5, w=1.5, top=0.45, nsteps=3, ref=[-5.7, -3.35])
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Newman House",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.88, 0.85, 0.78, 1],
             "roofColor": [0.34, 0.32, 0.30, 1],
             "accentColor": [0.17, 0.20, 0.23, 1],
             "eaveHeightM": EAVE, "totalHeightM": PEAK,
             "heightNote": "Manual bespoke from description+Photos p.1 (looking E). L-plan massing follows footprint north bar + south wing, porch in west ell recess (projects 0.2m west of footprint, flagged); front gable peak 8.87m = Overture/manifest total, eave 6.3m; shed roof to rear east. No generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
