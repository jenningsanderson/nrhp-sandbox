#!/usr/bin/env python3
"""MANUAL bespoke model: State Bank of Townsend (91001941), 400 Broadway.
Hand-built from nomination Section 7 + Photos PDF (14 pp. viewed: NW
temple-front detail, NW+SW elevations, SW+SE elevations, streetscape,
rear/addition view, interior). NOT the generic generator. OSM footprint
ff9bb03c roots it: rotated ~10.2x20.0 m rectangle, long axis NW-SE;
NW short edge = temple front, SW long edge = Broadway/Cedar side,
NE long edge = 1978-addition side, SE short edge = rear.

Evidence: two-story brick Neo-Classical Revival temple front, entrance
enframed by monumental Ionic columns, pilasters and pediment of buff
sandstone on polished Helena granite base; NW+SW facades tan-brown brick
and sandstone, SE+NE common red brick, running bond; oriented northwest
toward Broadway (photo captions: temple front is NW elevation; text
'main entrance on the northeast elevation' contradicts captions/photos
and is flagged). 75 ft frontage / 134 ft average depth / 3,200 sq ft
include the 1978 single-story addition + autobank; footprint covers
only the historic block (~33x66 ft), addition excluded and not modeled.
Flat tar-and-gravel roof; pediment coping/architrave/cornice extend as
continuous belt coursing around NW+SW; sandstone temple front set between
brick piers at NE/NW corners repeating along SW, raised every sixth
course; tall SW windows between piers, triplets central + singles ends,
side entrance at southwestern corner with raised brick panel above;
foyer 22 ft high; SE rear windows 1st+2nd story, brick sills, segmental
arches, 1st infilled 1978; NE wall red brick above addition, single
chimney near centerpoint. Photos: 2 free-standing columns, recessed
glazed centre, stepped pediment with eagle, 4 tall dark SW window
panels between piers, granite base, flat parapet.
Heights: no Overture height (placeholder 5.0 m rejected vs 22-ft foyer);
parapet 7.6 m, pediment apex 8.9 m inferred (labeled).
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

REF, GERS = "91001941", "ff9bb03c-edef-4dd8-a837-1af622948ef4"
EAVE, TOTAL = 7.6, 8.9
NOTE = ("Manual model from nomination Section 7 + Photos PDF (NW temple "
        "front/SW/SE views); OSM footprint 10.2x20.0m rotated NW-SE roots "
        "historic block only (1978 addition excluded, not modeled; text "
        "75ft frontage/134ft depth include addition), placeholder 5.0m "
        "height rejected vs 22ft foyer, parapet 7.6m/pediment 8.9m "
        "inferred. Text 'NE main entrance' contradicts photo captions "
        "(NW temple front) - modeled per photos, flagged.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": list(range(1, 15)),
 "photoPagesZoomed": [3, 5, 7, 13],
 "renders": ["public/data/nrhp-enrich/manual-review/91001941-render1.png",
             "public/data/nrhp-enrich/manual-review/91001941-render2.png",
             "public/data/nrhp-enrich/manual-review/91001941-render2-sw.png"],
 "evidenceQuotes": [
  "two-story brick bank building",
  "temple front format, dominated by an imposing entrance enframed by columns, pilasters and a pediment of buff colored sandstone on a base of polished Helena granite",
  "The northwest and southwest facades are finished with tanbrown brick and sandstone; the southeast and northeast facades are finished with common red brick",
  "75 feet of frontage on the busy street corner of Broadway and Cedar Streets",
  "The average depth of the building from Broadway Street is 134 feet",
  "The roof is flat, constructed of wooden rafters and sheathing covered by tar and gravel",
  "The temple front is executed in sandstone and composed of monumental Ionic columns and pilasters",
  "These support a full entablature, capped by a slightly gabled, stepped pediment",
  "The pediment coping, the architrave and the cornice on the temple front extend to form a continuous belt coursing around the northwest and southwest elevations",
  "The sandstone temple front is set between brick piers, which form the northeast and northwest corners, and repeat along the southwest facade",
  "Along the southwest facade, tall window openings are placed between the piers",
  "A side entrance is located at the southwestern corner. Above this first floor doorway, a raised brick panel infilled with brick header courses echoes the rhythms of the fenestration",
  "grouped in triplets on the central windows, and single units on the ends",
  "The southeast facade (rear) includes window openings on the first and second stories, having brick sills and segmental brick arches",
  "On the northeast elevation, the attached, historic building was removed in 1978, and replaced with a single-story addition",
  "A single chimney is attached to this wall near the centerpoint",
  "the main entry foyer rises to a height of 22 feet"],
 "gaps": [
  "MISMATCH FLAGGED: text says 'main entrance is located on the northeast elevation' but photo captions + images put the temple front/entrance on the NW elevation and the building 'oriented northwest toward Broadway'. Modeled per photos/captions.",
  "Footprint is only the historic ~10.2x20.0m block; 1978 single-story addition/autobank (NE+NW frontage) is outside the footprint and not modeled. Text 75ft frontage/134ft depth/3,200sqft include addition - do not read footprint as whole complex.",
  "NRHP point is 1,099m from footprint in match data (exact address 6.5m, name similarity 1.00): join rests on address+name, NRHP locator point appears erroneous - flagged for coordinator.",
  "Single wall material in glTF: tan-brown brick used throughout; red-brick NE/SE distinction recorded here, not color-split. NE lower wall (behind addition) modeled plain with upper windows inferred; chimney from text/photo.",
  "No Overture height; parapet 7.6m/pediment 8.9m inferred from 22ft foyer + photo proportions. Eagle/sign lettering not modeled (no photo textures)."]}

# footprint corners (plan m): A SE-rear/S, B E, C NW-front/N, D W
A, B_, C, D = [-0.3, -11.2], [8.9, -6.9], [0.3, 11.2], [-8.9, 6.9]
NW, SW, SE, NE = (C, D), (D, A), (A, B_), (B_, C)

def lerp(a, b, t): return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # --- massing: walls on footprint edges, flat roof, parapet cap
    for a, b in [NW, SW, SE, NE]:
        B.wall(a, b, EAVE, "wall")
        B.strip(a, b, EAVE - .28, EAVE, "trim", 0.12)      # cornice/belt
        B.strip(a, b, 0, 0.85, "trim", 0.10)               # granite base
    # flat roof slab (fan over rectangle, slightly below parapet)
    cen = [0, 0]
    for a, b in [NW, SW, SE, NE]:
        B.g.triangle("roof", P(cen, EAVE - .12), P(a, EAVE - .12), P(b, EAVE - .12),
                     normal=[0, 1, 0])

    def pier(a, b, t, h1=EAVE - .28):
        B.poly(a, b, t, 0.95, [(-.5, 0.85), (.5, 0.85), (.5, h1), (-.5, h1)],
               "wall", 0.16)
        for h in (2.2, 3.9, 5.6):  # raised rustication bands
            B.poly(a, b, t, 1.0, [(-.5, h), (.5, h), (.5, h + .16), (-.5, h + .16)],
                   "trim", 0.18)

    # --- NW temple front: piers, pilasters, columns, entablature, pediment
    a, b = NW
    pier(a, b, 0.045); pier(a, b, 0.955)
    # recessed glazed centre panel
    B.poly(a, b, 0.5, 4.6, [(-.5, 0.85), (.5, 0.85), (.5, 6.85), (-.5, 6.85)],
           "accent", 0.06)
    for t in (0.20, 0.80):  # sandstone pilasters
        B.poly(a, b, t, 0.75, [(-.5, 0.85), (.5, 0.85), (.5, 6.9), (-.5, 6.9)],
               "trim", 0.14)
        B.poly(a, b, t, 0.95, [(-.5, 6.45), (.5, 6.45), (.5, 6.9), (-.5, 6.9)],
               "trim", 0.17)
    n, _L = B.outward(a, b)
    for t in (0.345, 0.655):  # monumental free-standing Ionic columns
        p = lerp(a, b, t)
        B.column(p[0] + n[0] * 0.62, p[1] + n[1] * 0.62, 0.85, 6.9, r=0.34)
    # entrance door + broken-scroll pediment hint + steps
    B.door(a, b, 0.5, w=1.5, h0=0.85, h1=3.35, double=True, transom=True)
    B.poly(a, b, 0.5, 2.3, [(-.5, 3.95), (.5, 3.95), (.5, 4.3), (-.5, 4.3)],
           "trim", 0.12)
    B.steps(a, b, 0.5, w=2.6, top=0.85, n=4)
    # entablature band + stepped pediment (custom prism on face)
    B.poly(a, b, 0.5, 8.6, [(-.5, 6.9), (.5, 6.9), (.5, 7.62), (-.5, 7.62)],
           "trim", 0.20)
    for wdt, h0, h1 in [(7.6, 7.62, 7.82), (5.6, 7.82, 8.02), (3.4, 8.02, 8.22)]:
        B.poly(a, b, 0.5, wdt, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)],
               "trim", 0.16)
    p0, p1, pm = lerp(a, b, 0.14), lerp(a, b, 0.86), lerp(a, b, 0.5)
    B.g.triangle("trim", P([p0[0] + n[0] * .16, p0[1] + n[1] * .16], 7.62),
                 P([p1[0] + n[0] * .16, p1[1] + n[1] * .16], 7.62),
                 P([pm[0] + n[0] * .16, pm[1] + n[1] * .16], TOTAL))
    B.disc(a, b, 0.5, 0.45, 8.05, "accent", off=0.20, seg=12)  # eagle medallion

    # --- SW facade: piers + 4 tall windows (photo) + side door at S end
    a, b = SW
    for t in (0.04, 0.27, 0.50, 0.73, 0.96):
        pier(a, b, t)
    for t in (0.155, 0.385, 0.615, 0.845):
        B.rect(a, b, t, 1.65, 1.55, 6.35, "accent", mullions=2)
        B.poly(a, b, t, 1.65, [(-.5, 4.55), (.5, 4.55), (.5, 4.72), (-.5, 4.72)],
               "trim", 0.095)
    # side entrance near southwestern (A) corner, panel above: shift last bay
    B.door(a, b, 0.93, w=1.05, h0=0.85, h1=3.0, transom=False)
    B.poly(a, b, 0.93, 1.0, [(-.5, 3.6), (.5, 3.6), (.5, 5.6), (-.5, 5.6)],
           "trim", 0.07)
    B.poly(a, b, 0.93, 0.84, [(-.5, 3.75), (.5, 3.75), (.5, 5.45), (-.5, 5.45)],
           "wall", 0.09)

    # --- NE facade (addition side): upper windows + chimney; lower plain
    a, b = NE
    for t in (0.18, 0.38, 0.62, 0.82):
        B.rect(a, b, t, 1.25, 3.9, 6.3, "accent", mullions=1)
    n, _L = B.outward(a, b)
    p = lerp(a, b, 0.5)
    B.g.box("wall", [p[0] + n[0] * .35, 5.6, -(p[1] + n[1] * .35)],
            [0.85, 5.2, 0.85], yaw=math.atan2(-(b[1] - a[1]), b[0] - a[0]))

    # --- SE rear: segmental-arch windows, 1st infilled (brick panel)
    a, b = SE
    for t in (0.28, 0.5, 0.72):
        B.arch(a, b, t, 1.05, 4.15, 6.45)
        B.poly(a, b, t, 1.15, [(-.5, 1.35), (.5, 1.35), (.5, 3.35), (-.5, 3.35)],
               "trim", 0.06)
        B.poly(a, b, t, 0.95, [(-.5, 1.5), (.5, 1.5), (.5, 3.2), (-.5, 3.2)],
               "wall", 0.085)
    return B

def main():
    result = write_model(REF, "State Bank of Townsend", GERS, build(),
                         [0.62, 0.47, 0.34, 1], [0.32, 0.30, 0.28, 1],
                         [0.13, 0.16, 0.19, 1], EAVE, TOTAL, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "State Bank of Townsend", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/broadwater/91001941/sculpt.py",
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
               "script": f"models/montana/broadwater/91001941/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
