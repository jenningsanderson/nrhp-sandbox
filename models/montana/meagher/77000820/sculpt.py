#!/usr/bin/env python3
"""MANUAL bespoke model: Byron R. Sherman House / The Castle (77000820),
White Sulphur Springs. Hand-built from nomination Section 7 + Photos PDF
p.1 (NW corner looking SSE) and p.3 (south facade looking north), viewed;
pp.2/4 captions. NOT the generic generator. Microsoft ML footprint
80e75ffd roots it: plain ~13.9x15.4 m rectangle (text: square plan about
40 ft/side plus two full-height south towers; footprint does not resolve
tower/porch projections, so towers are sculpted within its extents).

Evidence: 1890-92, two stories on elevated basement, heavily rusticated
granite (east/back field stone), Romanesque. Main entrance west; stone
stoop to porch inset in NW corner, 1 semicircular arch north + 3 west on
short square columns, entered beneath southernmost west arch; 2 arched
basement windows west + 1 square north below porch; 2 arched windows
centered above porch west with small circular window in gable between/
above. Rectangular SW-corner tower at 45 degrees: basement triple window
(center wider, stone mullions), 1st-floor pair with leaded stained-glass
panels, 2nd single semicircular arch, checkerboard recessed stone below.
Circular tower toward east end of south facade, 3 single openings at each
of 3 levels, steep conical roof. Elsewhere basement/1st square-headed
1/1 double-hung with granite lintels, 2nd semicircular arched with
voussoirs (east 2nd square-headed). Hip roof main mass; gables over porch
and SW tower with corner turrets, stepped granite under coping, stone
finials; small dormer between towers (south) and on north, small gables
north+east; single chimney behind south dormer.
Heights: Overture/ML 6.56 m is below basement+2 stories to eave, rejected
as eave; eave 8.2 m, hip top 11.0, SW gable 11.5, conical apex 13.0
inferred from photo proportions (labeled).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, ROOT, P

REF, GERS = "77000820", "80e75ffd-27cb-4636-8678-c7ef012051fc"
EAVE, TOTAL = 8.2, 13.0
NOTE = ("Manual model from nomination Section 7 + photos p.1 NW/p.3 south; "
        "ML footprint 13.9x15.4m roots it (towers/porch sculpted within "
        "extents, footprint does not resolve them), ML height 6.56m "
        "rejected, eave 8.2m/conical apex 13.0m inferred from elevated "
        "basement + 2 stories + photo proportions.")
REVIEW = {
 "iterations": 3,
 "photoPagesViewed": [1, 2, 3, 4],
 "photoPagesZoomed": [1, 3],
 "renders": ["public/data/nrhp-enrich/manual-review/77000820-render1.png",
             "public/data/nrhp-enrich/manual-review/77000820-render2.png",
             "public/data/nrhp-enrich/manual-review/77000820-render2-south.png"],
 "evidenceQuotes": [
  "two story structure rests on an elevated basement",
  "heavily rusticated stone (the back, or east facade is layed up in field stone)",
  "With the exception of two full height towers along the south facade, the plan of the mansion is square, about 40 feet to the side",
  "porch inset into the northwest corner of the building, enclosed by one semi-circular arched opening on the north side and three identical openings along the west",
  "Below the porch are two semi-circular headed basement windows on the west side and one square-headed basement window on the north",
  "Centered above the porch on the west are two semi-circular headed windows, and between and above these, in the gable, is a small circular window",
  "rectangular tower set off from the rest of the building at a 45 degree angle",
  "basement opening has three windows (center one wider) separated by stone mullions, the first floor has two wide windows separated by a stone mullion and featuring a leaded stained glass panel in the top of each, and the second floor has a single semi-circular arched window",
  "Below this second floor window is a checker board pattern of recessed stone",
  "circular tower with three single window openings at each of the three levels",
  "basement and first floor windows are double-hung, one-over-one, square-headed",
  "second floor windows are double-hung one-over-one, semi-circular arched",
  "hip roof which covers the main mass. Gables extend above the roofline to cover the main entrance porch and the southwest tower featuring small projecting turrets at the corners",
  "curious stone finials atop the turrets and the peaks",
  "A small dormer covers a second story window between the towers and on the north facade, and small gables sit on the north and east facades",
  "A steep conical roof tops the circular tower, and a single chimney rises behind the south dormer"],
 "gaps": [
  "ML footprint is a plain 13.9x15.4m rectangle: it does not resolve the SW 45-degree tower, circular south tower or inset NW porch. Towers/porch sculpted within footprint extents from text+photos; exact projection depths inferred, flagged.",
  "Photo-synthesis note claiming no conical/circular tower visible was from p.1 only; p.3 south view clearly shows both towers and conical roof - modeled as photographed on p.3.",
  "East (field-stone) facade not photographed; fenestration inferred from text rule (square-headed 2nd floor east). North/east small gables + north dormer from text, sized by photo proportion.",
  "ML height 6.56m rejected; eave 8.2m, hip 11.0m, SW gable 11.5m, conical apex 13.0m inferred. Granite grey-brown + dark shingle roof from B/W photos/text."]}

# plan: x east, y north. Main square within footprint; west x=-6.2, east 6.4,
# north y=7.2, south y=-6.4 (towers occupy south corners/edge).
X0, X1, Y0, Y1 = -6.2, 6.4, -6.4, 7.2
BASE = 1.35          # elevated basement top / first floor sill zone
F1, F2 = (2.0, 4.15), (5.35, 7.55)   # 1st square, 2nd arched window bands

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # --- massing: main block with NW porch recessed at ground floor only
    B.box("wall", -2.7, X1, Y0, 3.3, 0, EAVE)               # south/main part
    B.box("wall", X0, -2.7, -3.1, 3.3, 0, EAVE)             # west strip (SW corner cut for 45-deg tower)
    B.box("wall", -2.7, X1, 3.3, Y1, 0, EAVE)               # north-east part
    B.box("wall", X0, -2.7, 3.3, Y1, 4.75, EAVE)            # upper over porch
    B.box("wall", X0, -2.7, 3.3, Y1, 0, BASE)               # porch basement
    # rusticated basement band, slightly proud (roof mat = darker stone)
    B.box("wall", X0 - .14, X1 + .14, Y0 - .14, Y1 + .14, 0, BASE)
    # string courses at basement top and eave
    for a, b in [([X0, Y1], [X1, Y1]), ([X1, Y0], [X0, Y0]),
                 ([X1, Y1], [X1, Y0]), ([X0, Y0], [X0, Y1])]:
        B.strip(a, b, BASE, BASE + .22, "trim", 0.17)
        B.strip(a, b, EAVE - .3, EAVE, "trim", 0.14)

    # --- NW inset porch: arched loggia west (3) + north (1), square columns
    west_porch = ([X0, 3.3], [X0, Y1])
    for t in (0.18, 0.5, 0.82):
        B.arch(west_porch[0], west_porch[1], t, 0.95, BASE + .15, 4.35)
    north_porch = ([X0, Y1], [-2.7, Y1])
    B.arch(north_porch[0], north_porch[1], 0.5, 0.95, BASE + .15, 4.35)
    for y in (3.55, 4.85, 6.15, 7.0):
        B.column(X0 + .05, y, BASE, 4.55, r=0.17, mat="trim", square=True)
    B.column(-2.95, Y1 - .05, BASE, 4.55, r=0.17, mat="trim", square=True)
    # entrance door inside porch (east wall, under southern arch) + stoop
    B.door([-2.7, 3.3], [-2.7, Y1], 0.22, w=1.15, h0=BASE, h1=BASE + 2.25,
           double=True)
    B.steps(west_porch[0], west_porch[1], 0.18, w=1.7, top=BASE, n=5)
    # basement windows below porch: 2 arched west, 1 square north
    for t in (0.35, 0.68):
        B.arch(west_porch[0], west_porch[1], t, 0.7, 0.35, 1.15)
    B.rect(north_porch[0], north_porch[1], 0.5, 0.7, 0.4, 1.1, "accent", mullions=0)
    # above porch west: 2 arched windows; circular window in gable (below)
    for t in (0.32, 0.68):
        B.arch(west_porch[0], west_porch[1], t, 0.95, F2[0], F2[1])

    # --- SW rectangular tower at 45 degrees (custom prism)
    cx, cy, s = -4.55, -4.85, 1.88
    u = (0.7071, 0.7071); v = (0.7071, -0.7071)
    corners = [[cx + s * (a * u[0] + b * v[0]), cy + s * (a * u[1] + b * v[1])]
               for a, b in [(1, 1), (1, -1), (-1, -1), (-1, 1)]]  # E,S,W,N pts
    # corners: 0=E,1=N,2=W,3=S points; SW face 3->2, SE face 0->3
    for i in range(4):
        B.wall(corners[i], corners[(i + 1) % 4], 8.55, "wall", 0, 0.02)
    sw = (corners[3], corners[2])
    # basement triple (center wider), 1st pair w/ stained-glass heads, 2nd arch
    for t, w in [(0.24, 0.55), (0.5, 0.8), (0.76, 0.55)]:
        B.rect(sw[0], sw[1], t, w, 0.35, 1.2, "accent", mullions=0)
    for t in (0.32, 0.68):
        B.rect(sw[0], sw[1], t, 0.95, F1[0], F1[1], "accent", mullions=0)
        B.poly(sw[0], sw[1], t, 0.95, [(-.5, F1[1] - .55), (.5, F1[1] - .55),
               (.5, F1[1]), (-.5, F1[1])], "trim", 0.095)  # stained-glass panel
    B.arch(sw[0], sw[1], 0.5, 1.25, F2[0], 7.85)
    # checkerboard recessed stone below 2nd window
    for i in range(6):
        for j in range(2):
            if (i + j) % 2 == 0:
                B.poly(sw[0], sw[1], 0.32 + i * 0.072, 0.3,
                       [(-.5, 4.55 + j * .34), (.5, 4.55 + j * .34),
                        (.5, 4.87 + j * .34), (-.5, 4.87 + j * .34)], "trim", 0.09)
    se = (corners[0], corners[3])
    B.rect(se[0], se[1], 0.5, 0.8, F1[0], F1[1], "accent", mullions=0)
    B.arch(se[0], se[1], 0.5, 0.8, F2[0], F2[1])
    # SW tower gable roof: ridge NE-SW, gable face SW, finials + turrets
    ridge_sw = [cx - 1.55, cy - 1.55]; ridge_ne = [cx + 1.7, cy + 1.7]
    B.roof_quad("roof", (corners[3], 8.55), (corners[0], 8.55),
                (ridge_ne, 11.5), (ridge_sw, 11.5))
    B.roof_quad("roof", (corners[1], 8.55), (corners[2], 8.55),
                (ridge_sw, 11.5), (ridge_ne, 11.5))
    B.g.triangle("wall", P(corners[3], 8.55), P(corners[2], 8.55), P(ridge_sw, 11.5))
    for p in (corners[3], corners[2]):
        B.g.cylinder("wall", [p[0], 8.3, -p[1]], 0.3, 1.1, segments=10)
        B.g.cone("roof", [p[0], 9.4, -p[1]], 0.38, 0.8, segments=10)
    B.g.cone("trim", [ridge_sw[0], 11.5, -ridge_sw[1]], 0.16, 0.75, segments=8)

    # --- circular tower, east end of south facade, conical roof
    tx, ty, tr = 4.55, -5.35, 2.15
    B.g.cylinder("wall", [tx, 0, -ty], tr, 8.75, segments=24)
    B.g.cylinder("roof", [tx, 0, -ty], tr + .12, BASE, segments=24)
    B.g.cone("roof", [tx, 8.75, -ty], tr + .38, TOTAL - 8.75, segments=24)
    B.g.cone("trim", [tx, TOTAL - .05, -ty], 0.13, 0.55, segments=8)
    # 3 single openings at each of 3 levels (S, SE, SW faces)
    for ang_deg in (-90, -38, -142):
        a = math.radians(ang_deg)
        px, py = tx + tr * math.cos(a), ty + tr * math.sin(a)
        # tangent segment through the opening point
        tg = (-math.sin(a), math.cos(a))
        seg = ([px - tg[0], py - tg[1]], [px + tg[0], py + tg[1]])
        B.rect(seg[0], seg[1], 0.5, 0.62, 0.4, 1.15, "accent", mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.72, F1[0], F1[1], "accent", mullions=0)
        B.arch(seg[0], seg[1], 0.5, 0.72, F2[0], F2[1])

    # --- hip roof main mass + west porch gable + dormers/gablets + chimney
    B.hip(X0, X1, Y0, Y1, EAVE, 11.35, inset=6.1, over=0.32)
    # west gable over porch (ridge E-W at porch center y=5.25)
    gy = 5.25
    B.roof_quad("roof", ([X0 - .3, 3.1], EAVE), ([-1.2, 3.1], EAVE),
                ([-1.2, gy], 10.55), ([X0 - .3, gy], 10.55))
    B.roof_quad("roof", ([-1.2, 7.4], EAVE), ([X0 - .3, 7.4], EAVE),
                ([X0 - .3, gy], 10.55), ([-1.2, gy], 10.55))
    B.g.triangle("wall", P([X0, 3.3], EAVE), P([X0, Y1], EAVE), P([X0, gy], 10.55))
    B.disc([X0, 3.3], [X0, Y1], 0.5, 0.72, 9.15, "accent", ring=True)
    for y in (3.45, 7.05):  # corner turrets + finials on west gable
        B.g.cylinder("wall", [X0, EAVE - .2, -y], 0.28, 1.15, segments=10)
        B.g.cone("roof", [X0, EAVE + .95, -y], 0.36, 0.75, segments=10)
    B.g.cone("trim", [X0, 10.55, -gy], 0.15, 0.7, segments=8)
    # south dormer between towers + chimney behind it
    B.box("wall", -0.7, 1.1, Y0, Y0 + 1.5, EAVE - .1, EAVE + 1.25)
    B.gable(-0.7, 1.1, Y0 - .15, Y0 + 1.5, EAVE + 1.25, EAVE + 2.15,
            axis="y", over=0.18)
    B.arch([-0.7, Y0], [1.1, Y0], 0.5, 0.8, EAVE + .05, EAVE + 1.15)
    B.chimney(0.2, -3.4, 9.6, 12.15, w=0.85)
    # north dormer + small north/east gables (text)
    B.box("wall", 1.2, 2.9, Y1 - 1.5, Y1, EAVE - .1, EAVE + 1.2)
    B.gable(1.2, 2.9, Y1 - 1.5, Y1 + .15, EAVE + 1.2, EAVE + 2.05,
            axis="y", over=0.18)
    B.rect([1.2, Y1], [2.9, Y1], 0.5, 0.8, EAVE + .05, EAVE + 1.05,
           "accent", mullions=0)
    B.g.triangle("wall", P([X1, -1.6], EAVE), P([X1, 1.6], EAVE), P([X1, 0], 9.9))
    B.roof_quad("roof", ([X1 + .25, -1.85], EAVE), ([3.6, -1.85], EAVE),
                ([3.6, 0], 9.9), ([X1 + .25, 0], 9.9))
    B.roof_quad("roof", ([3.6, 1.85], EAVE), ([X1 + .25, 1.85], EAVE),
                ([X1 + .25, 0], 9.9), ([3.6, 0], 9.9))

    # --- regular fenestration: 1st square, 2nd arched (east square)
    def facade(a, b, ts, second="arch", basement=True):
        for t in ts:
            if basement:
                B.rect(a, b, t, 0.68, 0.4, 1.12, "accent", mullions=0)
            B.rect(a, b, t, 0.92, F1[0], F1[1], "accent", mullions=1)
            if second == "arch":
                B.arch(a, b, t, 0.92, F2[0], F2[1])
            else:
                B.rect(a, b, t, 0.92, F2[0], F2[1] - .35, "accent", mullions=1)
    facade([X0, Y0], [X0, 3.3], [0.30, 0.62])                    # west, S of porch
    facade([X1, Y0], [X0, Y0], [0.38, 0.55])                     # south between towers
    facade([-2.7, Y1], [X1, Y1], [0.22, 0.52, 0.82])             # north
    facade([X1, Y1], [X1, Y0], [0.25, 0.55, 0.85], second="square")  # east
    return B

def main():
    result = write_model(REF, "Sherman, Byron R., House", GERS, build(),
                         [0.58, 0.52, 0.45, 1], [0.30, 0.29, 0.28, 1],
                         [0.14, 0.17, 0.20, 1], EAVE, TOTAL, NOTE,
                         texture="stone")
    out = {"ref": REF, "name": "Sherman, Byron R., House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/meagher/77000820/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": TOTAL, "heightNote": NOTE,
           "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "photosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch this session)",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "photoPagesZoomed": REVIEW["photoPagesZoomed"],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/meagher/77000820/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/80e75ffd-27cb-4636-8678-c7ef012051fc/model.gltf",
        _here.parent / "models-by-gers/80e75ffd-27cb-4636-8678-c7ef012051fc.gltf",
        _repo / "public/models/montana/77000820.gltf",
        _here / "model.gltf",
        _here / "77000820.gltf",
        _here / "80e75ffd-27cb-4636-8678-c7ef012051fc.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 77000820 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 77000820 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
