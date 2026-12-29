#!/usr/bin/env python3
"""MANUAL bespoke: Deer Lodge American Women's League Chapter House
(82003177). Section 7 + Photos PDF pp.1,3,5 viewed (north, south,
north; captions pp.2,4,6). Evidence: 1910 Class III, cruciform plan
52x52 ft, intersecting gable roofs, Prairie bungalow, gray stucco on
concrete footing, mock half-timbering on gable ends, paired brackets,
vergeboards with spherical pendant at apex, heavy piers supporting
porch roof, wide central chimney slightly above roof, low planters at
east/west wing ends, emphasized watertable, gently pitched overhanging
roof; paired 8-light casements flank entrance, additional pairs east/
west of porch on north and either side of kitchen rear, bands of four
8-light casements at east/west wing ends, two 6/6 south (kitchen/bath),
rear kitchen entrance. Photo: north porch gable with WOMAN'S CLUB
panel, battered piers, steps center.
FOOTPRINT FLAG: matched OSM outline is 19.2x23.4m L-shape (262m2),
not 15.85m cruciform; model follows text/photo 52ft cross centered
near footprint centroid, inside its bbox -- mismatch flagged.
Eave 3.4/ridge 5.7 from photo + ML 3.98 (mean-like)."""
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
REF, GERS = "82003177", "753b003c-270a-4346-ba19-e27700b25d42"
EAVE, RIDGE, CX, CY = 3.4, 5.7, 1.0, -0.8
NOTE = ("Manual model from nomination Section 7 + photos; 52x52ft "
        "cruciform Prairie bungalow, gray stucco, intersecting gables; "
        "matched footprint is larger L-shape, flagged; eave 3.4m/"
        "ridge 5.7m inferred from photo proportions.")
REVIEW = {"iterations": 2, "photoPagesViewed": [1,2,3,4,5,6],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-south.png"],
 "evidenceQuotes": [
  "building is laid out in a basic cruciform plan with the gable roofs intersecting at the center",
  "overall measurements of the building are 52'x52'",
  "walls are finished in gray stucco; set on a concrete footing",
  "applied mock-half timbering on the gable ends, paired wooden support brackets for the gable overhangs, and decorative vergeboards with a spherical pendants placed at the apex",
  "heavy piers to support the porch roof, a wide chimney rising slightly above the roof at the center",
  "low planters set at the ends of the east and west wings, an emphasized water table which encircles the building",
  "Paired casement windows, each with 8 lights, flank the entrance doorway",
  "Additional pairs are placed to the east and west of the porch on the north side and on either side of the kitchen on the rear",
  "Bands of four 8-light casement windows are placed at the ends of the east and west wings",
  "Two 6/6 double hung windows light the kitchen and the bathroom on the south side; a rear entrance is provided from the kitchen"],
 "gaps": ["FOOTPRINT MISMATCH: matched OSM footprint 19.2x23.4m L-shape/262m2 vs text 52x52ft (15.85m) cruciform; model follows text+photos, centered in footprint bbox. Coordinator verify join/extent.",
  "Arm widths (7.2m), eave/ridge, porch depth inferred from photos; no dimensions beyond 52ft square in text.",
  "WOMAN'S CLUB lettering, 8-light muntin grids, brackets/pendants simplified; stucco gray from text (B/W photos)."]}

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    h = 7.925; a = 3.6  # half overall, half arm width
    # cruciform arms: E-W arm + N-S arm (boxes overlap at center)
    B.box("wall", CX-h, CX+h, CY-a, CY+a, 0.35, EAVE)
    B.box("wall", CX-a, CX+a, CY-h, CY+5.9, 0.35, EAVE)  # porch recessed
    B.box("wall", CX-a, CX+a, CY+5.72, CY+5.92, 0.35, EAVE)  # entry wall
    B.box("trim", CX-h-0.08, CX+h+0.08, CY-a-0.08, CY+a+0.08, 0, 0.5)
    B.box("trim", CX-a-0.08, CX+a+0.08, CY-h-0.08, CY+h+0.08, 0, 0.5)
    # watertable strips on arm faces
    faces = [([CX-h,CY+a],[CX-a,CY+a]),([CX+a,CY+a],[CX+h,CY+a]),
             ([CX+h,CY-a],[CX+a,CY-a]),([CX-a,CY-a],[CX-h,CY-a]),
             ([CX-a,CY+h],[CX+a,CY+h]),([CX+a,CY-h],[CX-a,CY-h]),
             ([CX-h,CY+a],[CX-h,CY-a]),([CX+h,CY-a],[CX+h,CY+a])]
    for f in faces: B.strip(f[0], f[1], 0.5, 0.68, "trim", 0.09)
    # intersecting gables: E-W ridge + N-S ridge
    B.gable(CX-h, CX+h, CY-a, CY+a, EAVE, RIDGE, axis="x", over=0.55)
    B.gable(CX-a, CX+a, CY-h, CY+h, EAVE, RIDGE, axis="y", over=0.55)
    # half-timbering on 4 gable ends + pendants
    gables = [([CX-a,CY+h+0.01],[CX+a,CY+h+0.01]),([CX+a,CY-h-0.01],[CX-a,CY-h-0.01]),
              ([CX-h-0.01,CY+a],[CX-h-0.01,CY-a]),([CX+h+0.01,CY-a],[CX+h+0.01,CY+a])]
    for f in gables:
        for t in (0.22, 0.5, 0.78):
            B.poly(f[0], f[1], t, 0.11, [(-.5,EAVE+0.05),(.5,EAVE+0.05),(.5,RIDGE-0.55),(-.5,RIDGE-0.55)], "accent", 0.05)
        B.poly(f[0], f[1], 0.5, 5.6, [(-.5,EAVE+0.75),(.5,EAVE+0.75),(.5,EAVE+0.9),(-.5,EAVE+0.9)], "accent", 0.05)
        B.disc(f[0], f[1], 0.5, 0.34, RIDGE-0.28, "accent", 0.07, seg=10)
    # north porch: recessed entry under N gable, heavy battered piers
    B.box("wall", CX-2.9, CX-2.15, CY+5.9, CY+h, 0.35, 2.9)   # pier W
    B.box("wall", CX+2.15, CX+2.9, CY+5.9, CY+h, 0.35, 2.9)   # pier E
    B.box("trim", CX-3.0, CX-2.05, CY+5.82, CY+h+0.08, 2.9, 3.12)
    B.box("trim", CX+2.05, CX+3.0, CY+5.82, CY+h+0.08, 2.9, 3.12)
    B.box("trim", CX-3.0, CX-2.05, CY+5.82, CY+h+0.08, 0.35, 0.75)
    B.box("trim", CX+2.05, CX+3.0, CY+5.82, CY+h+0.08, 0.35, 0.75)
    entry = ([CX-a, CY+5.9], [CX+a, CY+5.9])
    B.door(entry[0], entry[1], 0.5, w=1.25, h0=0.55, h1=2.65, double=True, transom=False)
    for t in (0.2, 0.8):  # paired casements flank entrance
        B.rect(entry[0], entry[1], t, 1.15, 1.25, 2.6, mullions=2)
    steps_f = ([CX-1.1, CY+h], [CX+1.1, CY+h])
    B.steps(steps_f[0], steps_f[1], 0.5, w=2.2, top=0.55, n=4)
    # north pairs east/west of porch (on E-W arm north face)
    B.rect([CX-h,CY+a],[CX-a,CY+a], 0.5, 1.3, 1.25, 2.6, mullions=2)
    B.rect([CX+a,CY+a],[CX+h,CY+a], 0.5, 1.3, 1.25, 2.6, mullions=2)
    # bands of four at east/west wing ends + planters
    B.rect([CX-h,CY+a],[CX-h,CY-a], 0.5, 3.6, 1.3, 2.6, mullions=4)
    B.rect([CX+h,CY-a],[CX+h,CY+a], 0.5, 3.6, 1.3, 2.6, mullions=4)
    B.box("trim", CX-h-0.55, CX-h, CY-2.2, CY+2.2, 0, 0.75)
    B.box("trim", CX+h, CX+h+0.55, CY-2.2, CY+2.2, 0, 0.75)
    # rear (south): pairs either side kitchen, 6/6 windows, rear door
    B.rect([CX+h,CY-a],[CX+a,CY-a], 0.5, 1.3, 1.25, 2.6, mullions=2)
    B.rect([CX-a,CY-a],[CX-h,CY-a], 0.5, 1.3, 1.25, 2.6, mullions=2)
    south = ([CX+a, CY-h], [CX-a, CY-h])
    for t in (0.28, 0.72):
        B.rect(south[0], south[1], t, 0.95, 1.3, 2.65, mullions=1)
    B.door(south[0], south[1], 0.5, w=0.95, h0=0.5, h1=2.55, transom=False)
    B.steps(south[0], south[1], 0.5, w=1.5, top=0.5, n=3)
    # side faces of N/S arms: single casements
    for f in [([CX-a,CY+a],[CX-a,CY+h]),([CX+a,CY+h],[CX+a,CY+a]),
              ([CX-a,CY-h],[CX-a,CY-a]),([CX+a,CY-a],[CX+a,CY-h])]:
        B.rect(f[0], f[1], 0.45, 1.05, 1.3, 2.6, mullions=2)
    # wide central chimney slightly above roof
    B.chimney(CX, CY, RIDGE-1.2, RIDGE+0.55, w=1.15, mat="wall")
    return B

def main():
    result = write_model(REF, "Deer Lodge American Women's League Chapter House",
        GERS, build(), [0.58,0.57,0.54,1], [0.42,0.40,0.38,1],
        [0.24,0.20,0.16,1], EAVE, RIDGE+0.55, NOTE, texture="ashlar")
    out = {"ref": REF, "name": "Deer Lodge American Women's League Chapter House",
     "manual": True, "method": "manual-bespoke", "script": f"models/montana/powell/82003177/sculpt.py",
     "model": f"public/models/montana/{REF}.gltf", "bytes": result["bytes"],
     "triangles": result["triangles"], "eaveHeightM": EAVE, "totalHeightM": RIDGE+0.55,
     "heightNote": NOTE, "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read)",
       "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0",
       "gersId": GERS, "footprintMismatch": REVIEW["gaps"][0],
       "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "reviewRenders": REVIEW["renders"], "script": f"models/montana/powell/82003177/sculpt.py",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
