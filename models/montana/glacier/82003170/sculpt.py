#!/usr/bin/env python3
"""MANUAL bespoke model: Holy Family Mission (82003170), E. of Browning.
Built by hand from nomination Section 7 + Photos PDF all 28 pp.
viewed (church pp.1,3,5 zoomed; dormitories pp.7,9,11,13,15;
addition/bakery pp.17,19; barns pp.21,23,25; overview p.27; captions
even pp.), NOT the generic generator.

COMPLEX / FOOTPRINT FLAG: listing is a 44-acre mission complex with
8 contributing buildings (1937 blonde-brick church #1, girls'
dormitory #2 60x40 ft, bakery #3, boys' dormitory #4 46x28 ft,
barns #5a/#5b, outbuildings #6, cemetery). Matched footprint
acf5f14f (Microsoft ML, provisional/low confidence, NRHP point
289 m away, polygon-overlap match) is a rotated ~18.2x10.7 m,
187 m2 outline with ML height 4.17 m -- consistent in plan/height
with the 1-story church (6-bay nave), not the 2.5-story stone
dormitories. This model therefore sculpts the Mission Church only,
sized/rotated to that footprint; dormitories, bakery, barns and
outbuildings are NOT modeled and footprint identity remains
provisional for coordinator review.

Church evidence: 1937, one story, blonde brick on concrete
foundation, wood-shingled (steep gable) roof, exterior buttressing
(piers with sloped caps between 6 arched side windows, photos
pp.1/3), pyramidal-roofed belfry above central (east) entrance,
arched windows fixed single-pane textured glass with wooden
pull-outs at bottom, rosette window above altar (west gable, p.5),
paired arched tower windows, open arched belfry lights, cross.
Eave 4.6 m (ML 4.17 m approx.), ridge 7.9 m, belfry cap 11.6 m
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
from manual_lib import Builder, footprint, write_model, ROOT

REF, GERS = "82003170", "acf5f14f-9a5f-4acc-a681-1e28b963874b"
EAVE, RIDGE, BELFRY = 4.6, 7.9, 11.6
NOTE = ("Manual model of Mission Church only from nomination Section 7 + "
        "photos; complex has 8 contributing buildings, dormitories/barns "
        "not modeled; provisional ML footprint 18.2x10.7m/187m2 rotated "
        "12deg is consistent with 1-story church (ML height 4.17m), eave "
        "4.6m/ridge 7.9m/belfry 11.6m inferred, footprint identity "
        "provisional.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": list(range(1, 29)),
 "photoPagesZoomed": [1, 3, 5, 13],
 "renders": ["public/data/nrhp-enrich/manual-review/82003170-render1.png",
             "public/data/nrhp-enrich/manual-review/82003170-render2.png",
             "public/data/nrhp-enrich/manual-review/82003170-render2-west.png"],
 "evidenceQuotes": [
  "Mission grounds cover an area of approximately 44 acres",
  "On the grounds are two stone dormitories, one brick church, several outbuildings and corrals and a cemetery",
  "Mission Church: Built in 1937 with funds from the Marquette League specifically earmarked for chapel construction",
  "One story, blonde brick building on concrete foundation with wood-shingled roof. Exterior butressing",
  "Pyramidal roofed belfry above central entrance",
  "Arched windows with fixed, single pane, textured glass and wooden pull-outs at bottom for ventilation",
  "Rossette window above alter",
  "Girl's Dormitory: Original section built in 1898, 2 1/2 stories, cut sandstone construction",
  "Measures 60 x 40' with small projection on south side",
  "Boys' Dormitory: Constructed in 1895 of native cut sandstone. 2 1/2 stories on raised sandstone foundation. Wood shingled, mansard roof. Measures 46' x 28'"],
 "gaps": [
  "COMPLEX: 8 contributing buildings; this glTF is the 1937 Mission Church only. Girls'/boys' dormitories, bakery, barns, outbuildings and cemetery are not modeled -- coordinator should not present this as the whole Holy Family Mission complex.",
  "FOOTPRINT PROVISIONAL: matched Microsoft ML footprint (low confidence, close runner-up, NRHP point 289 m away) is an 18.2x10.7 m rotated outline, ML height 4.17 m; identity as the church is inferred from plan/height consistency with the 1-story 6-bay church vs 2.5-story dormitories, not confirmed. Model rotated 12 degrees to footprint long axis.",
  "No church dimensions in text; nave 15.6x9.2 m + tower, eave 4.6 m / ridge 7.9 m / belfry 11.6 m inferred from footprint + photo proportions.",
  "Textured glass flat accent; wooden window pull-outs, bell, and interior altar not modeled; blonde brick color from text (B/W photos)."]}

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # local church coords: nave x -9.1..6.5, tower x 6.5..9.3 (east)
    B.box("wall", -9.1, 6.5, -4.6, 4.6, 0, EAVE)             # nave
    B.box("wall", 6.5, 9.3, -1.75, 1.75, 0, 9.7)             # belfry tower
    B.box("trim", -9.18, 6.58, -4.68, 4.68, 0, 0.55)         # concrete found.
    B.box("trim", 6.42, 9.38, -1.83, 1.83, 0, 0.55)
    B.box("trim", -9.18, 6.58, -4.68, 4.68, 0.55, 0.72)      # watertable
    # steep gable roof, ridge E-W; west/east gable walls
    B.gable(-9.35, 6.75, -4.9, 4.9, EAVE, RIDGE, axis="x", over=0.0)
    # tower cornice + pyramidal belfry roof + cross
    B.box("trim", 6.32, 9.48, -1.93, 1.93, 9.45, 9.72)
    B.hip(6.3, 9.5, -1.95, 1.95, 9.72, BELFRY, inset=1.55, over=0.0)
    B.box("accent", 7.83, 7.97, -0.07, 0.07, BELFRY - .1, BELFRY + .75)
    B.box("accent", 7.83, 7.97, -0.38, 0.38, BELFRY + .32, BELFRY + .46)
    # side buttress piers with sloped caps + 6 arched windows/side
    for side in (-1, 1):
        y = side * 4.6
        a, b = ([-9.1, y], [6.5, y]) if side < 0 else ([6.5, y], [-9.1, y])
        for cx in (-7.6, -5.0, -2.4, 0.2, 2.8, 5.2):
            t = (cx + 9.1) / 15.6 if side < 0 else (6.5 - cx) / 15.6
            B.arch(a, b, t, 0.85, 1.55, 3.75)
        for cx in (-8.9, -6.3, -3.7, -1.1, 1.5, 4.0, 6.3):
            B.box("wall", cx - .34, cx + .34,
                  min(y, y + side * .48), max(y, y + side * .48), 0, 4.15)
            B.roof_quad("wall",
                        ([cx - .42, y + side * .55], 4.15),
                        ([cx + .42, y + side * .55], 4.15),
                        ([cx + .42, y], 4.62), ([cx - .42, y], 4.62))
    # east front: arched double door in tower, flanking small arches,
    # paired tower windows, open belfry arches on 3 faces
    front = ([9.3, -1.75], [9.3, 1.75])
    B.arch(front[0], front[1], 0.5, 1.55, 0.45, 3.15, mat="accent")
    B.poly(front[0], front[1], 0.5, 0.09,
           [(-.5, 0.45), (.5, 0.45), (.5, 2.9), (-.5, 2.9)], "trim", 0.1)
    for cy in (-3.2, 3.2):
        a, b = [6.76, cy - 1.4], [6.76, cy + 1.4]
        B.arch(a, b, 0.5, 0.75, 1.5, 3.1)
    for t in (0.34, 0.66):  # paired tower windows, front (photo p.1)
        B.arch(front[0], front[1], t, 0.58, 4.7, 6.55)
    for a, b in [front, ([6.5, 1.75], [9.3, 1.75]), ([9.3, -1.75], [6.5, -1.75])]:
        if a is not front[0]:
            B.arch(a, b, 0.5, 0.95, 4.7, 6.55)               # tower side window
        B.arch(a, b, 0.5, 1.25, 7.55, 9.35)                  # belfry opening
    B.steps(front[0], front[1], 0.5, w=2.3, top=0.45, n=3)
    # west altar gable: rosette + small arched window
    west = ([-9.36, 4.6], [-9.36, -4.6])
    B.disc(west[0], west[1], 0.5, 1.35, 5.9, "accent", ring=True)
    B.arch(west[0], west[1], 0.5, 0.8, 1.6, 3.4)
    # rotate geometry 12 deg CCW in plan to footprint long axis
    th = math.radians(12.0); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, z = v[i], v[i + 2]      # glTF z = -north
                y = -z
                v[i] = x * c - y * s
                v[i + 2] = -(x * s + y * c)
    return B

def main():
    result = write_model(REF, "Holy Family Mission", GERS, build(),
                         [0.81, 0.71, 0.55, 1], [0.31, 0.28, 0.25, 1],
                         [0.20, 0.23, 0.28, 1], EAVE, BELFRY + 0.75, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "Holy Family Mission", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/glacier/82003170/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": BELFRY + 0.75,
           "heightNote": NOTE,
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
               "footprintMismatch": "provisional-complex-single-building",
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/glacier/82003170/sculpt.py"},
           "provenanceNote": "Manual bespoke model (Mission Church only) from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; provisional footprint flagged. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
