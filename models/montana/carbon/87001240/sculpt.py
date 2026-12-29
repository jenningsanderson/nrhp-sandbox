#!/usr/bin/env python3
"""MANUAL bespoke model: Heatherington Boarding House (87001240), Bridger.
Built by hand from nomination physical description (Section 7 inventory
form) + Photos PDF p.1 viewed (p.2 caption: NW view, Feb 1987), NOT
the generic generator. Microsoft ML footprint 4f7f798f roots it:
8.8 x 9.45 m rectangle (text 816 sq ft first floor, 624 second,
32 sq ft enclosed porch).

Evidence: c.1899, two-story gable-roofed rectangular frame structure,
novelty (single) siding, pier-and-post foundation, central interior
corbelled brick chimney, small shed-roofed rear addition (may be
original), asphalt shingles (wood shingle originally), gable end
faces Broadway (south), two doors in south facade (southeast corner
and centre), centre door flanked by two double-hung 3-over-1 windows
(originally 4-over-4), other sash partly changed 4/4 to 1/1, all
openings original except tripart four-light sliding sash on west
facade, possible transom over centre door removed. Small gable-roofed
novelty-sided garage to rear (north) is a separate building, not in
footprint, not modeled. Photo p.1: light/white siding, dark shingle
roof, south gable with two upper windows and door/window below, east
side with upper windows + small square window, lower window, shed
lean-to at rear (north) end, garage beyond.
Heights: ML/Overture 2.55 m rejected (one story); eave 5.7 m,
ridge 8.3 m, chimney 8.8 m inferred from two stories + photo.
Chimney not visible in photo p.1 (behind ridge / removed?) - modeled
per text, flagged.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, ROOT

REF, GERS = "87001240", "4f7f798f-3d95-4f05-b572-ba4e5ac9559c"
EAVE, RIDGE, TOTAL = 5.7, 8.3, 8.8
NOTE = ("Manual model from nomination physical description + photo p.1; ML "
        "footprint roots it (8.8x9.45m vs 816sqft first floor), ML height "
        "2.55m rejected, eave 5.7m/ridge 8.3m/chimney 8.8m inferred. Rear "
        "garage separate, not modeled.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2],
 "photoPagesZoomed": [1],
 "renders": ["public/data/nrhp-enrich/manual-review/87001240-render1.png",
             "public/data/nrhp-enrich/manual-review/87001240-render2.png",
             "public/data/nrhp-enrich/manual-review/87001240-render2-west.png"],
 "evidenceQuotes": [
  "816 sq. ft. - 624 second story - 32 sq. ft. enclosed porch",
  "Pier & posts foundation, frame wall construction, single siding exterior. Gable roof, wood shingle roofing",
  "two story, gable roofed, rectangular structure with a central, interior, corbelled brick chimney",
  "small, shed roofed addition is appended to the rear of the structure and may have been original to the building",
  "boarding house is sheathed with novelty siding. The roof is covered with asphalt shingles",
  "gable end of the boarding house faces Broadway (south)",
  "Two doors are cut into this facade, one at the southeast corner and the other at the center",
  "center door is flanked by two double-hung windows with three-over-one sash",
  "all of the window openings are original, with the exception of the tripart, four-light sliding sash on the west facade",
  "small, gable roofed, novelty-sided garage sits to the rear (north) of the boarding house"],
 "gaps": [
  "Single corner photo (caption NW; read as looking NW at south gable + east side, matching text doors/lean-to/garage positions): west tripart sash and north gable from text only, east/north opening counts from photo + inference.",
  "ML footprint 8.8x9.45 m (79.8 m2) vs 816 sq ft (75.8 m2) first floor; main block + rear lean-to kept within footprint, second-floor 624 sq ft difference not expressed externally.",
  "Central corbelled brick chimney modeled per text but not visible in photo p.1 (behind ridge or removed): flagged mismatch.",
  "ML height 2.55 m rejected; eave 5.7 m / ridge 8.3 m / chimney 8.8 m inferred. White siding/dark roof from B/W photo; enclosed porch (32 sq ft) not located in photo, possibly the rear lean-to."]}

X0, X1, Y0, Y1 = -4.3, 4.3, -4.65, 3.0    # main block; south gable Y0
LY1 = 4.65                                # rear lean-to north edge

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # pier-and-post foundation: low skirt + corner piers
    B.box("trim", X0 - 0.08, X1 + 0.08, Y0 - 0.08, Y1 + 0.08, 0, 0.38)
    for x in (X0 + 0.3, 0, X1 - 0.3):
        for y in (Y0 + 0.3, Y1 - 0.3):
            B.box("trim", x - 0.22, x + 0.22, y - 0.22, y + 0.22, 0, 0.5)
    # main frame block, novelty siding (clapboard texture), gable roof N-S
    B.box("wall", X0, X1, Y0, Y1, 0.3, EAVE)
    B.gable(X0, X1, Y0, Y1, EAVE, RIDGE, axis="y", over=0.38, gable_mat="wall")
    # eave fascia + corner boards (photo light trim)
    for a, b in [([X1, Y0], [X1, Y1]), ([X0, Y1], [X0, Y0])]:
        B.strip(a, b, EAVE - 0.22, EAVE, "trim", 0.10)
    # central corbelled brick chimney (accent = brick; not in photo)
    B.box("accent", -0.38, 0.38, -0.9, -0.15, 7.2, TOTAL)
    B.box("accent", -0.5, 0.5, -1.02, -0.03, TOTAL - 0.3, TOTAL - 0.12)
    # rear shed-roof lean-to, east portion (photo) / enclosed porch?
    B.box("wall", 0.7, X1, Y1, LY1, 0.3, 3.05)
    B.roof_quad("roof", ([0.55, Y1 - 0.15], 3.85), ([X1 + 0.3, Y1 - 0.15], 3.85),
                ([X1 + 0.3, LY1 + 0.3], 3.05), ([0.55, LY1 + 0.3], 3.05))
    B.box("wall", X0, 0.7, Y1, LY1 - 0.55, 0.3, 2.9)   # rear enclosed porch west part
    B.roof_quad("roof", ([X0 - 0.2, Y1 - 0.15], 3.6), ([0.85, Y1 - 0.15], 3.6),
                ([0.85, LY1 - 0.25], 2.9), ([X0 - 0.2, LY1 - 0.25], 2.9))

    # --- south gable facade (text + photo): centre door flanked by
    #     windows, SE corner door, two upper windows
    south = ([X0, Y0], [X1, Y0])
    def ST(x): return (x - X0) / (X1 - X0)
    for x in (-2.25, 2.25):
        B.rect(south[0], south[1], ST(x), 0.95, 4.05, 5.55, "accent", mullions=0)
    B.rect(south[0], south[1], ST(-2.35), 0.95, 1.25, 2.95, "accent", mullions=0)
    B.rect(south[0], south[1], ST(2.05), 0.85, 1.25, 2.95, "accent", mullions=0)
    B.door(south[0], south[1], ST(-0.1), w=1.0, h0=0.4, h1=2.75, transom=False)
    B.door(south[0], south[1], ST(3.45), w=0.95, h0=0.4, h1=2.75, transom=False)
    B.steps(south[0], south[1], ST(-0.1), w=1.5, top=0.4, n=2)
    B.steps(south[0], south[1], ST(3.45), w=1.4, top=0.4, n=2)
    # --- east side (photo): upper windows + small square, lower window
    east = ([X1, Y0], [X1, Y1])
    def ET(y): return (y - Y0) / (Y1 - Y0)
    B.rect(east[0], east[1], ET(-2.7), 0.95, 4.05, 5.55, "accent", mullions=0)
    B.rect(east[0], east[1], ET(-0.4), 0.55, 4.55, 5.15, "accent", mullions=0)
    B.rect(east[0], east[1], ET(1.7), 0.9, 4.05, 5.55, "accent", mullions=0)
    B.rect(east[0], east[1], ET(-2.7), 0.95, 1.25, 2.95, "accent", mullions=0)
    B.rect(east[0], east[1], ET(0.6), 0.9, 1.25, 2.95, "accent", mullions=0)
    lean_e = ([X1, Y1], [X1, LY1])
    B.rect(lean_e[0], lean_e[1], 0.5, 0.9, 1.2, 2.6, "accent", mullions=1)
    # --- west side: tripart sliding sash (text) + windows inferred
    west = ([X0, Y1], [X0, Y0])
    def WT(y): return (Y1 - y) / (Y1 - Y0)
    for y in (-2.6, 1.8):
        B.rect(west[0], west[1], WT(y), 0.95, 4.05, 5.55, "accent", mullions=0)
    B.rect(west[0], west[1], WT(-2.9), 0.95, 1.25, 2.95, "accent", mullions=0)
    for dy in (-0.95, 0, 0.95):   # tripart four-light sliding sash
        B.rect(west[0], west[1], WT(0.9 + dy), 0.82, 1.45, 2.75, "accent", mullions=1)
    # --- north gable + lean-to rear openings inferred
    north = ([X1, Y1], [X0, Y1])
    B.rect(north[0], north[1], 0.72, 0.9, 4.05, 5.55, "accent", mullions=0)
    lean_n = ([X1, LY1], [0.7, LY1])
    B.door(lean_n[0], lean_n[1], 0.45, w=0.95, h0=0.35, h1=2.55, transom=False)
    B.rect(lean_n[0], lean_n[1], 0.82, 0.85, 1.25, 2.55, "accent", mullions=0)
    return B

def main():
    result = write_model(REF, "Heatherington Boarding House", GERS, build(),
                         [0.86, 0.84, 0.80, 1], [0.32, 0.31, 0.30, 1],
                         [0.24, 0.19, 0.17, 1], EAVE, TOTAL, NOTE,
                         texture="clapboard")
    out = {"ref": REF, "name": "Heatherington Boarding House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/carbon/87001240/sculpt.py",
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
               "script": f"models/montana/carbon/87001240/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
