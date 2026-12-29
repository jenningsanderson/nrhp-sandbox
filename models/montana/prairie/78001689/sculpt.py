#!/usr/bin/env python3
"""MANUAL bespoke model: Grandey Elementary School (78001689), Terry.
Built by hand from nomination Section 7 + Photos PDF p.1 (front/north,
viewed; p.2 caption), NOT the generic generator. OSM footprint
872030d9 roots it: main block ~24.8x24.3 m (text 75'6" N/S x 77'6" E/W
sides) plus an undocumented low south projection in the footprint.

Evidence: 1908, three floors counting a first level ~4 ft below grade,
light buff brick with dark reddish brick bands/window caps/keystones,
symmetrical, main entrance north (Park St), secondary entrances east
and west, concrete foundation above grade to just above first-level
windows, first-level 1/1 windows ~4 ft square, upper 1/1 windows
~3'6"x7'6" with dark caps + pronounced keystone, vertical dark bands
framing panels between 2nd/3rd floor windows, above east entrance two
windows under a semicircular 6-light transom, two small square windows
beneath eave + dormer with two small windows over E/W entrances (photo
also shows a central north dormer), hip roof, wood shingles, eave
projects ~30 in, metal tube fire-escape chute on south side, ceilings
~12 ft. Photo p.1: 4+4 tall windows per upper floor flanking a
recessed centre bay with arched stair window, gabled entry vestibule
with 2-light transom, basement windows + door at east end, chimney.
Heights: ML/Overture 5.77 m rejected (below two 12-ft-ceiling floors
over raised basement); eave 8.7 m, hip ridge 11.3 m, chimney 12.6 m
inferred from text + photo proportions (labeled).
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

REF, GERS = "78001689", "872030d9-6951-41f6-a6fa-9f3ac54239d2"
EAVE, RIDGE, TOTAL = 8.7, 11.3, 12.6
NOTE = ("Manual model from nomination Section 7 + photo p.1 (front/north); "
        "OSM footprint roots it (main ~24.8x24.3m vs text 23.0x23.6m, plus "
        "undocumented low south projection), ML height 5.77m rejected, "
        "eave 8.7m/hip ridge 11.3m/chimney 12.6m inferred from 12ft "
        "ceilings + photo proportions.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2],
 "photoPagesZoomed": [1],
 "renders": ["public/data/nrhp-enrich/manual-review/78001689-render1.png",
             "public/data/nrhp-enrich/manual-review/78001689-render2.png",
             "public/data/nrhp-enrich/manual-review/78001689-render2-east.png"],
 "evidenceQuotes": [
  "three-story brick structure built of light buff colored brick",
  "accented with dark reddish brick bands and window caps",
  "main entrance in the symmetrical structure is located on the north (Park Street) with secondary entrances facing east and west",
  "measuring 77' 6\" on the east and west sides and 75'6\" on the north and south",
  "first level is approximately four feet below grade. A concrete foundation extends above grade to a height slightly above the first level windows",
  "windows of the first level are wood double-hung units, 1/1 lights, approximately four feet square",
  "second and third floor windows are wood double-hung units, 1/1 lights, having squared heads and decorated by dark reddish brick caps with a pronounced keystone",
  "Vertical bands of the dark reddish bricks frame rectangular decorative elements between the second and third floor windows",
  "Above the east entrance there is a grouping of two wood double-hung windows, 1/1 lights, having above a semi-circular transom light divided vertically into six lights",
  "Beneath the eave line there are two small square windows",
  "dormer having two small double-hung windows. The roof is basically a hip roof",
  "dormer window units appear on both the east and west above the secondary entrances",
  "roof is of wood construction and covered by wood shingles. The eave projects approximately thirty inches",
  "metal tube-like chute serves as a fire escape from the third floor. The tube is located on the south side",
  "ceilings are plastered and are approximately twelve feet in height"],
 "gaps": [
  "Single front (north) photo; east/west/south fenestration from text (entrances, transom grouping, dormers, small square eave windows, fire chute) with classroom window counts inferred symmetrically.",
  "Footprint main block ~24.8x24.3 m exceeds text 23.0x23.6 m (eaves/tracing); model kept within footprint. Low south projection in footprint is not described in the nomination text or visible in the front photo: modeled low with inferred windows, flagged as undocumented/likely later addition.",
  "Text counts three stories including the below-grade first level; photo shows two full floors over a raised basement. Modeled as photographed.",
  "ML height 5.77 m rejected; eave 8.7 m / ridge 11.3 m / chimney 12.6 m inferred. Buff/dark-red colors from text; roof shingle color from B/W photo."]}

# main block within footprint; north = +y
X0, X1, Y0, Y1 = -12.2, 12.0, -11.4, 12.0     # Y1 = recessed centre face
YW = 12.75                                    # proud north wings face
CX = (X0 + X1) / 2

def panel(B, a, b, t, w=1.7, h0=5.02, h1=5.52):
    """Dark-brick framed decorative panel between floors (photo)."""
    B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.06)
    B.poly(a, b, t, w - 0.22, [(-.5, h0 + .11), (.5, h0 + .11),
                               (.5, h1 - .11), (-.5, h1 - .11)], "wall", 0.075)

def tall_win(B, a, b, t, h0, h1, keystone=False):
    B.rect(a, b, t, 1.07, h0, h1, "accent", mullions=0)
    if keystone:  # dark reddish cap + pronounced keystone (text/photo)
        B.poly(a, b, t, 1.35, [(-.5, h1 + .02), (.5, h1 + .02),
                               (.5, h1 + .30), (-.5, h1 + .30)], "accent", 0.09)
        B.poly(a, b, t, 0.24, [(-.5, h1 + .02), (.5, h1 + .02),
                               (.5, h1 + .46), (-.5, h1 + .46)], "accent", 0.11)

def dormer(B, cx, cy, facing):
    """Small hipped dormer, two small windows (text E/W; photo north)."""
    if facing == "N":
        B.box("trim", cx - 1.9, cx + 1.9, cy - 1.7, cy, EAVE - 0.15, EAVE + 1.35)
        B.hip(cx - 2.1, cx + 2.1, cy - 1.9, cy + 0.25, EAVE + 1.35, EAVE + 2.25,
              inset=1.5, over=0.0)
        a, b = [cx - 1.9, cy], [cx + 1.9, cy]
        for t in (0.32, 0.68):
            B.rect(a, b, t, 0.75, EAVE + 0.15, EAVE + 1.12, "accent", mullions=0)
    elif facing in ("E", "W"):
        s = 1 if facing == "E" else -1
        xa, xb = sorted([cx, cx - s * 1.7])
        B.box("trim", xa, xb, cy - 1.9, cy + 1.9, EAVE - 0.15, EAVE + 1.15)
        B.hip(xa - 0.25, xb + 0.25, cy - 2.1, cy + 2.1, EAVE + 1.15, EAVE + 1.95,
              inset=1.5, over=0.0)
        a, b = [cx, cy - 1.9], [cx, cy + 1.9]
        for t in (0.32, 0.68):
            B.rect(a, b, t, 0.75, EAVE + 0.12, EAVE + 0.92, "accent", mullions=0)

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # main mass: recessed-centre north via proud wings
    B.box("wall", X0, X1, Y0, Y1, 0, EAVE)
    B.box("wall", X0, CX - 3.3, Y1, YW, 0, EAVE)
    B.box("wall", CX + 3.3, X1, Y1, YW, 0, EAVE)
    # concrete foundation / raised basement, slightly proud (roof mat = grey)
    B.box("roof", X0 - 0.12, X1 + 0.12, Y0 - 0.12, YW + 0.12, 0, 1.55)
    # dark brick band at basement top + eave cornice, all facades
    for a, b in [([X0, YW], [X1, YW]), ([X1, Y0], [X0, Y0]),
                 ([X1, YW], [X1, Y0]), ([X0, Y0], [X0, YW])]:
        B.strip(a, b, 1.55, 1.78, "accent", 0.10)
        B.strip(a, b, EAVE - 0.28, EAVE, "trim", 0.16)
    # hip roof, ~30in eave projection; chimney (photo, left of dormer)
    B.hip(X0, X1, Y0, YW, EAVE, RIDGE, inset=7.4, over=0.76)
    B.chimney(CX + 3.6, 2.0, 9.8, TOTAL, w=1.1, mat="wall")  # east of dormer (photo left)
    dormer(B, CX, 12.45, "N")
    dormer(B, X1 - 0.1, 0.3, "E")
    dormer(B, X0 + 0.1, 0.3, "W")

    # --- north front (photo p.1): 4+4 tall windows, panels, dark strips
    north = ([X0, YW], [X1, YW])
    xs = [CX + d for d in (-10.2, -8.4, -5.8, -4.0, 4.0, 5.8, 8.4, 10.2)]
    for x in xs:
        t = (x - X0) / (X1 - X0)
        tall_win(B, north[0], north[1], t, 2.15, 4.45, keystone=True)
        tall_win(B, north[0], north[1], t, 5.65, 7.95)
        panel(B, north[0], north[1], t)
    for x in [CX + d for d in (-11.3, -7.1, -2.9, 2.9, 7.1, 11.3)]:
        t = (x - X0) / (X1 - X0)   # vertical dark-brick strips
        B.poly(north[0], north[1], t, 0.34, [(-.5, 1.8), (.5, 1.8),
                                             (.5, 8.35), (-.5, 8.35)], "accent", 0.05)
    # recessed centre: arched stair window over entry vestibule
    centre = ([CX - 3.3, Y1], [CX + 3.3, Y1])
    B.arch(centre[0], centre[1], 0.5, 1.55, 4.55, 7.15)
    B.box("wall", CX - 1.65, CX + 1.65, Y1, YW + 0.85, 0, 3.25)   # vestibule
    B.gable(CX - 1.85, CX + 1.85, Y1 - 0.2, YW + 1.05, 3.25, 4.75, axis="y", over=0.0)
    vest = ([CX - 1.65, YW + 0.85], [CX + 1.65, YW + 0.85])
    B.rect(vest[0], vest[1], 0.5, 1.7, 2.55, 3.15, "accent", mullions=1)  # transom
    B.poly(vest[0], vest[1], 0.5, 1.55, [(-.5,0.25),(.5,0.25),(.5,2.45),(-.5,2.45)], "accent", 0.08)
    B.poly(vest[0], vest[1], 0.5, 0.08, [(-.5,0.25),(.5,0.25),(.5,2.45),(-.5,2.45)], "trim", 0.10)
    B.steps(vest[0], vest[1], 0.5, w=2.2, top=0.25, n=2)
    # basement windows + east-end door (photo)
    base_n = ([X0 - 0.12, YW + 0.12], [X1 + 0.12, YW + 0.12])
    for x in [CX + d for d in (-8.4, -5.8, 5.8, 8.4, 10.2)]:  # west end is door (photo)
        t = (x - X0 + 0.12) / (X1 - X0 + 0.24)
        B.rect(base_n[0], base_n[1], t, 1.05, 0.35, 1.35, "accent", mullions=0)
    B.door(base_n[0], base_n[1], (CX - 11.15 - X0 + 0.12) / (X1 - X0 + 0.24),
           w=0.95, h0=0.05, h1=1.95, transom=False)

    # --- east/west: secondary entrances, transom grouping, dormer above,
    #     two small square windows beneath eave, classroom windows inferred
    for side, x in (("E", X1), ("W", X0)):
        a, b = [x, YW], [x, Y0]
        L = YW - Y0
        def T(y): return (YW - y) / L
        for y in (-9.2, -7.4, -4.9, -3.1, 3.7, 5.5, 8.0, 9.8):
            tall_win(B, a, b, T(y), 2.15, 4.45, keystone=True)
            tall_win(B, a, b, T(y), 5.65, 7.95)
            panel(B, a, b, T(y))
            B.rect([x + (0.14 if side == "E" else -0.14), YW], [x + (0.14 if side == "E" else -0.14), Y0], T(y), 1.0, 0.35, 1.35, "accent", mullions=0)
        # entrance centre + paired windows with semicircular transom above
        B.door([x + (0.14 if side == "E" else -0.14), YW], [x + (0.14 if side == "E" else -0.14), Y0], T(0.3), w=1.6, h0=0.55, h1=2.75, double=True, transom=False)
        B.steps(a, b, T(0.3), w=2.1, top=0.55, n=3)
        for y in (-0.45, 1.05):
            tall_win(B, a, b, T(y), 3.6, 5.9)
        B.disc(a, b, T(0.3), 1.9, 6.35, "accent", off=0.08, ring=True, seg=18)
        for y in (-0.55, 1.15):   # two small square windows beneath eave
            B.rect(a, b, T(y), 0.72, 7.55, 8.27, "accent", mullions=0)

    # --- south: classroom windows inferred; tube fire chute (text)
    south = ([X1, Y0], [X0, Y0])
    for x in [CX + d for d in (-10.2, -8.4, -5.8, 8.4, 10.2)]:
        t = (X1 - x) / (X1 - X0)
        tall_win(B, south[0], south[1], t, 2.15, 4.45, keystone=True)
        tall_win(B, south[0], south[1], t, 5.65, 7.95)
        panel(B, south[0], south[1], t)
    # undocumented low south projection from footprint (flagged)
    B.box("wall", -4.55, 6.85, -14.1, Y0, 0, 3.3)
    B.box("roof", -4.75, 7.05, -14.3, Y0 + 0.1, 3.3, 3.55)
    proj = ([6.85, -14.1], [-4.55, -14.1])
    for t in (0.18, 0.42, 0.66, 0.88):
        B.rect(proj[0], proj[1], t, 1.15, 1.15, 2.65, "accent", mullions=0)
    # metal tube fire-escape chute, south side east of projection
    B.g.cylinder("accent", [8.6, 0.0, -(Y0 - 0.85)], 0.46, 7.9, segments=14)
    B.box("accent", 8.05, 9.15, Y0 - 0.85, Y0 + 0.1, 7.35, 7.9)
    return B

def main():
    result = write_model(REF, "Grandey Elementary School", GERS, build(),
                         [0.78, 0.66, 0.47, 1], [0.36, 0.33, 0.30, 1],
                         [0.27, 0.19, 0.16, 1], EAVE, TOTAL, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "Grandey Elementary School", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/prairie/78001689/sculpt.py",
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
               "script": f"models/montana/prairie/78001689/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
