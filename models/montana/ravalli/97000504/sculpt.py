#!/usr/bin/env python3
"""MANUAL bespoke model: Etna School (97000504), Stevensville.
Built by hand from nomination Section 7 + continuation + Photos PDF
pp.1,3,5,7,9,11,13,15,17,19 (viewed; captions even pp.), NOT the
generic generator. Text: single-story two-room brick Prairie Style
schoolhouse, symmetrical rectangular, gently-pitched hip roof capped
by small square tower, two small brick chimneys above roof planes,
concrete foundation, brick walls, wood-shingle roof. East primary
facade: large projecting entry porch, single round-arch opening framed
by engaged pilasters supporting round brick arch, single wooden door
in recess, pedimented gable trimmed with scalloped wood shingles,
flanked by classroom walls with banded fenestration, east windows in
groups of three, double-hung multipane (1993 aluminum replicas).
West: 1920 central entry built out, entry hall + cloakroom each side,
pair of double wooden doors, single window in entry sides, classroom
walls banded in continuous grouping of four either side (N/S in text
wording; photos show banded groups on north p.5/p.11 and south p.3/
p.13). Rear residential conversion: sitting-room addition extending
roof, banded windows west+north; rear wooden deck, brick piers, wood
lattice + railing. Photos: p.7/p.9 east front (arch porch centre,
pediment w/ small vent, groups of three, wide eaves, cupola behind);
p.3 south / p.5 north banded four; p.1/p.15 west entry+deck, chimneys,
cupola; p.11 north + rear addition. Footprint (ML) main x-7.6..6.0 /
y-10..10 plus east porch projection x6..9.0/y-4.7..4.7 -- matches
text symmetry. Heights: eave 4.35 / hip ridge 6.6 / cupola 8.7 /
chimney 7.1 from photo proportions; ML 5.70 read as approx ridge,
generic total 11.38 rejected. Local x=east, y=north.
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
from manual_common import Builder, footprint, P
from manual_lib import write_model, ROOT

REF, GERS = "97000504", "083dddf4-14df-4406-ab59-80d4c134e1a2"
EAVE, RIDGE, TOTAL = 4.35, 6.6, 9.1  # cupola cap 8.7 + finial
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5,7,9,11,"
        "13,15; eave 4.35m/hip ridge 6.6m/cupola 8.7m/finial 9.1m from photo "
        "proportions (ML 5.70 approx ridge; generic 11.38 rejected). "
        "West deck + sitting-room addition project beyond ML footprint "
        "as photographed/text.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": list(range(1, 21)),
 "photoPagesZoomed": [1, 7],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "single-story, two-room brick schoolhouse constructed in Prairie Style",
  "symmetrical, rectangular design, with gently-pitched hip roof capped by a small square tower",
  "Two small brick chimneys project above the roof planes",
  "On the east, the primary facade is dominated by a large projecting entry porch featuring a single, round arch opening",
  "opening is framed by engaged pilasters which visually and structurally support the round brick arch",
  "A single wooden door is set in the recess",
  "porch is capped by a pedimented gable trimmed with scalloped wood shingles",
  "flanked by the walls of the schoolrooms and the banded fenestration",
  "On this east elevation, they are placed in groups of three",
  "Windows originally were double-hung, multipane units",
  "central entry was built out, with an entry hall and a cloakroom to each side, and second pair of double wooden doors added",
  "they are banded in a continuous grouping of four on either side",
  "rear addition was made by extending the roof to cover a sitting room with banded double hung windows on the west and north",
  "rear deck now skirts the rest of the back of the school. It is a wooden deck with brick piers, wooden lattice and a wooden railing",
  "foundation: concrete walls: brick roof: wood shingle"],
 "gaps": [
  "FOOTPRINT FLAG: west deck and NW sitting-room addition project west beyond the ML footprint (straight west edge) per text+photos pp.1,11,15; east porch projection is in footprint.",
  "ML height 5.70 treated as approx ridge; eave/cupola heights inferred from photo proportions, not surveyed.",
  "Brick color red-brown inferred (B/W photos; text brick only); scalloped shingle trim and multipane muntins simplified.",
  "Skylights/small attic gable window from text (interior conversion, 'not detectable from outside') omitted except porch pediment vent seen p.7."]}

def T(x, y): return [x, y]

def vol(B, x0, x1, y0, y1, h0, h1, mat="wall", top=True):
    c = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
    ref = [(x0 + x1) / 2, (y0 + y1) / 2]
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def face(x0, y0, x1, y1, ref=(0, 0)):
    return [x0, y0], [x1, y1], list(ref)

def band(B, seg, ts, w=1.05, h0=1.15, h1=3.35):
    a, b, ref = seg
    for t in ts:
        B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=1, ref=ref)
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.04, (h0 + h1) / 2 + 0.04, "trim", 0.09, ref)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # main brick block + east entry porch projection (in footprint)
    vol(B, -7.6, 6.0, -10, 10, 0, EAVE)
    vol(B, 6.0, 9.0, -4.7, 4.7, 0, 3.95)
    vol(B, -7.72, 6.12, -10.12, 10.12, 0, 0.62, "roof", top=False)  # concrete foundation
    vol(B, 5.9, 9.12, -4.82, 4.82, 0, 0.62, "roof", top=False)
    # brick belt course under eaves (Prairie banding, photos)
    for seg in [face(6.0, -10, 6.0, -4.7), face(6.0, 4.7, 6.0, 10),
                face(-7.6, 10, 6.0, 10), face(6.0, -10, -7.6, -10),
                face(-7.6, -10, -7.6, 10)]:
        a, b, ref = seg
        B.strip(a, b, 3.62, 3.82, "trim", 0.05, ref)
    # gently pitched hip roof, wide Prairie eaves, ridge N-S
    x0, x1, y0, y1, ov = -7.6, 6.0, -10, 10, 0.75
    xc = (x0 + x1) / 2
    for (xa, xb) in [(x1 + ov, x1 + ov), (x0 - ov, x0 - ov)]:
        pass
    B.g.quad("roof", P([x1 + ov, y0 - ov], EAVE), P([x1 + ov, y1 + ov], EAVE),
             P([xc, y1 - 4.2], RIDGE), P([xc, y0 + 4.2], RIDGE), u=5, v=2)
    B.g.quad("roof", P([x0 - ov, y1 + ov], EAVE), P([x0 - ov, y0 - ov], EAVE),
             P([xc, y0 + 4.2], RIDGE), P([xc, y1 - 4.2], RIDGE), u=5, v=2)
    B.g.triangle("roof", P([x0 - ov, y1 + ov], EAVE), P([x1 + ov, y1 + ov], EAVE),
                 P([xc, y1 - 4.2], RIDGE))
    B.g.triangle("roof", P([x1 + ov, y0 - ov], EAVE), P([x0 - ov, y0 - ov], EAVE),
                 P([xc, y0 + 4.2], RIDGE))
    vol(B, xc - 0.22, xc + 0.22, y0 + 4.2, y1 - 4.2, RIDGE - 0.1, RIDGE, "roof")
    # small square tower/cupola at centre, louvered, pyramidal cap
    vol(B, xc - 1.1, xc + 1.1, -1.1, 1.1, RIDGE - 0.55, 7.55, "wall", top=False)
    for seg in [face(xc - 1.25, -1.25, xc + 1.25, -1.25, (xc, 0)),
                face(xc + 1.25, 1.25, xc - 1.25, 1.25, (xc, 0)),
                face(xc + 1.25, -1.25, xc + 1.25, 1.25, (xc, 0)),
                face(xc - 1.25, 1.25, xc - 1.25, -1.25, (xc, 0))]:
        a, b, ref = seg
        B.strip(a, b, 6.55, 7.45, "accent", 0.05, ref)  # louver band
        for h in (6.8, 7.05, 7.3):
            B.strip(a, b, h, h + 0.07, "trim", 0.08, ref)
    vol(B, xc - 1.5, xc + 1.5, -1.5, 1.5, 7.55, 7.75, "trim")
    for i in range(4):
        c = [[xc - 1.45, -1.45], [xc + 1.45, -1.45], [xc + 1.45, 1.45], [xc - 1.45, 1.45]]
        B.g.triangle("roof", P(c[i], 7.75), P(c[(i + 1) % 4], 7.75), P([xc, 0], TOTAL))
    B.g.cylinder("accent", [xc, TOTAL - 0.05, 0], 0.07, 0.45, segments=8)
    # two brick chimneys on ridge N/S of cupola
    for y in (-4.6, 4.6):
        vol(B, xc - 0.45, xc + 0.45, y - 0.45, y + 0.45, 5.9, 7.35, "wall")
        vol(B, xc - 0.58, xc + 0.58, y - 0.58, y + 0.58, 7.15, 7.35, "trim")

    # ---- east porch: pedimented gable, scallop trim, round arch, pilasters
    # pediment gable roof over porch, ridge E-W
    B.g.quad("roof", P([5.7, -5.35], 4.15), P([9.55, -5.35], 4.15),
             P([9.55, 0], 6.05), P([5.7, 0], 6.05), u=3, v=2)
    B.g.quad("roof", P([9.55, 5.35], 4.15), P([5.7, 5.35], 4.15),
             P([5.7, 0], 6.05), P([9.55, 0], 6.05), u=3, v=2)
    B.g.triangle("trim", P([9.0, -4.7], 4.15), P([9.0, 4.7], 4.15), P([9.0, 0], 5.95))
    seg = face(9.0, -4.7, 9.0, 4.7, (0, 0))
    a, b, ref = seg
    B.strip(a, b, 3.95, 4.18, "accent", 0.28, ref)  # scalloped shingle band approx
    B.window(a, b, 0.5, 0.95, 4.85, 5.3, "accent", trim=True, mullions=2, ref=ref)
    # engaged pilasters flanking arch
    for y in (-2.05, 2.05):
        vol(B, 8.92, 9.42, y - 0.5, y + 0.5, 0.62, 3.95, "wall", top=False)
        vol(B, 8.9, 9.4, y - 0.55, y + 0.55, 3.62, 3.95, "trim", top=False)
        vol(B, 8.9, 9.4, y - 0.55, y + 0.55, 0.62, 0.95, "trim", top=False)
    # round-arch recess + single wooden door + steps
    B.arch(a, b, 0.5, 2.3, 0.62, 3.85, mat="accent", trim=True, ref=ref)
    B.door(a, b, 0.5, w=1.05, h0=0.62, h1=2.85, mat="trim", ref=ref, transom_h=0.35)
    B.steps(a, b, 0.5, w=2.3, top=0.62, nsteps=3, ref=ref)
    # porch side windows
    for seg in [face(6.0, -4.7, 9.0, -4.7, (0, 0)), face(9.0, 4.7, 6.0, 4.7, (0, 0))]:
        band(B, seg, [0.5], w=0.9, h0=1.3, h1=3.1)
    # east classroom groups of three either side of porch
    band(B, face(6.0, -10, 6.0, -4.7, (0, 0)), [0.24, 0.5, 0.76])
    band(B, face(6.0, 4.7, 6.0, 10, (0, 0)), [0.24, 0.5, 0.76])
    # north + south banded groups of four
    band(B, face(-7.6, 10, 6.0, 10, (0, 0)), [0.30, 0.45, 0.60, 0.75])
    band(B, face(6.0, -10, -7.6, -10, (0, 0)), [0.25, 0.40, 0.55, 0.70])

    # ---- west rear: built-out entry, double doors, deck, sitting room
    vol(B, -9.15, -7.6, -2.6, 2.6, 0, 3.7)  # 1920 entry/cloakroom build-out
    B.g.quad("roof", P([-9.45, -2.95], 3.7), P([-7.4, -2.95], 3.7),
             P([-7.4, 0], 4.55), P([-9.45, 0], 4.55), u=2, v=1)
    B.g.quad("roof", P([-7.4, 2.95], 3.7), P([-9.45, 2.95], 3.7),
             P([-9.45, 0], 4.55), P([-7.4, 0], 4.55), u=2, v=1)
    B.g.triangle("wall", P([-9.15, -2.6], 3.7), P([-9.15, 2.6], 3.7), P([-9.15, 0], 4.45))
    seg = face(-9.15, 2.6, -9.15, -2.6, (0, 0))
    a, b, ref = seg
    B.door(a, b, 0.5, w=1.8, h0=0.62, h1=2.85, mat="accent", ref=ref, transom_h=0.35)
    B.steps(a, b, 0.5, w=2.4, top=0.62, nsteps=3, ref=ref)
    for seg in [face(-9.15, -2.6, -7.6, -2.6, (0, 0)), face(-7.6, 2.6, -9.15, 2.6, (0, 0))]:
        band(B, seg, [0.5], w=0.85, h0=1.35, h1=3.0)
    # west classroom windows either side of entry build-out
    band(B, face(-7.6, -10, -7.6, -2.6, (0, 0)), [0.28, 0.52, 0.76])
    # NW sitting-room addition, banded west+north, roof extension
    vol(B, -9.3, -7.6, 2.6, 9.2, 0, 3.45)
    B.g.quad("roof", P([-9.6, 2.4], 3.45), P([-7.3, 2.4], 3.9),
             P([-7.3, 9.5], 3.9), P([-9.6, 9.5], 3.45), u=3, v=2)
    band(B, face(-9.3, 9.2, -9.3, 2.6, (0, 0)), [0.25, 0.5, 0.75], h0=1.2, h1=3.0)
    band(B, face(-9.3, 9.2, -7.6, 9.2, (0, 0)), [0.5], w=0.9, h0=1.2, h1=3.0)
    # rear wooden deck S/W of entry: slab, brick piers, lattice, railing
    vol(B, -9.3, -7.6, -9.6, -2.6, 0.42, 0.62, "roof")
    for y in (-9.2, -6.1, -3.0):
        vol(B, -9.45, -9.05, y - 0.22, y + 0.22, 0, 0.62, "wall")
    seg = face(-9.3, -2.6, -9.3, -9.6, (0, 0))
    a, b, ref = seg
    B.strip(a, b, 0.06, 0.42, "accent", 0.03, ref)  # lattice skirt
    B.strip(a, b, 1.52, 1.64, "trim", 0.03, ref)
    for i in range(16):
        B.rect(a, b, (i + 0.5) / 16, 0.06, 0.62, 1.52, "trim", 0.03, ref)
    seg = face(-9.3, -9.6, -7.6, -9.6, (0, 0))
    a, b, ref = seg
    B.strip(a, b, 1.52, 1.64, "trim", 0.03, ref)
    for i in range(5):
        B.rect(a, b, (i + 0.5) / 5, 0.06, 0.62, 1.52, "trim", 0.03, ref)
    return B

def main():
    result = write_model(REF, "Etna School", GERS, build(),
                         [0.56, 0.34, 0.26, 1], [0.34, 0.29, 0.25, 1],
                         [0.17, 0.21, 0.25, 1], EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "Etna School", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/ravalli/97000504/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "ridgeHeightM": RIDGE, "totalHeightM": TOTAL,
           "heightNote": NOTE, "iterations": REVIEW["iterations"],
           "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
           "renders": REVIEW["renders"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpRef": REF,
               "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textCache": f".cache-nrhp-text/{REF}.txt",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "captionPagesViewed": list(range(2, 21, 2)),
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
               "scriptPath": f"models/montana/ravalli/97000504/sculpt.py",
               "reviewRenderPaths": REVIEW["renders"],
               "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "noPhotoTextures": True, "noGenericGenerator": True,
               "fetchNote": "Cache-first; no NPS fetch in this batch (text + photos already cached).",
               "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
