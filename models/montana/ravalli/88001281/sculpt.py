#!/usr/bin/env python3
"""MANUAL bespoke model: E. G. Ellis House (88001281), Hamilton.
Built by hand from nomination text (Physical Description; this MRA form
has no numbered Section 7) + Photos PDF p.1 east elevation (viewed,
caption p.2), NOT the generic generator. Text: tall vertical 2-story
wood-frame, rubble-stone foundation w/ concrete plaster coat, full
wrap-around front porch w/ turned columns, scroll brackets, fancy cut
spindle railing, vertical-slat skirting, two porch entrances, small
gable over Adirondac front steps, narrow beveled siding, vertical
corner trim, wood water table, belly band at 2nd-floor line, frieze
board, 12/12 gable roof w/ eave returns, flat soffit, moulded fascia,
asphalt shingles, vertical 1/1 double-hungs single+paired, rectilinear
plan, cross-axis roof, bay projecting toward N. 3rd St w/ full eave
return, stucco+brick exterior chimney center/slightly off-center of
north bay, 1-story gable+shed south addition w/ horizontal sliders on
concrete foundation (infilled former open porch), low basement entry.
Photo p.1 (NE view): north bay gable + exterior chimney w/ flared base
flanked by paired windows both floors, main cross-gable block right,
wrap porch w/ turned columns + spindle railing along east face,
recessed corner steps, light siding, dark shingles. Contributing
2-bay garage to rear is a separate building, not in this footprint.
Footprint (OSM) in local frame: main u-3.8..4.2/v-6.8..4.1, north bay
u-3.8..2.2/v4.1..7.5, NE notch = porch excluded from footprint.
Local: u=ENE (bearing 84), v=NNW; glTF via manual_common P().
Heights: eave 5.9 (ML 5.70 close), main ridge 9.3 / bay ridge 9.0 from
stated 12/12 pitch over spans, chimney 9.6 (photo). ML total rejected.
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

REF, GERS = "88001281", "37826a25-6ca8-45c8-92e7-1a06820ba26f"
EAVE, RIDGE, TOTAL = 5.9, 9.3, 9.6
NOTE = ("Manual model from nomination Physical Description + Photos p.1; "
        "eave 5.9m (Overture ML 5.70), ridges 9.3/9.0m from stated 12/12 "
        "pitch, chimney 9.6m photo ratio. Wrap porch projects E/NE beyond "
        "footprint notch as photographed; rear garage not modeled.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2], "photoPagesZoomed": [1],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "tall, vertical proportion, two-story, wood frame resience on a rubble stone foundation with a concrete plaster coat over the stone",
  "a full wrap around porch to the front, addressing Adirondac, with two wooden riser front steps",
  "front porch is supported by turned solid wood columns with small scroll brackets and a fancy cut spindle railing",
  "A vertical slat board skirting is below the front porch",
  "The one addressing Adirondac has a small gable over the front steps",
  "Siding is narrow beveled siding with vertical corner trim",
  "moderate wood water table seen at the first floor and a belly band at the second floor line. There is a frieze board",
  "roof is 12/12 pitch gable with eave returns and a horizontal flat soffit with moulded fascia board. Roof has asphalt shingles",
  "Windows are vertical proportion single and pairs of 1/1 double hungs",
  "Basic plan is rectilinear with a cross axis roof and bay projecting toward North 3rd Street. Bay toward North 3rd Street has full eave return",
  "stucco and brick chimney on the outside in the center or slightly off center of the north bay",
  "one story gable and shed addition to the south which has narrow horizontal proportion slider windows. It rests on a concrete foundation",
  "transitional Queen Anne/Colonial Revival house"],
 "gaps": [
  "FOOTPRINT FLAG: wrap porch projects east/north-east beyond the OSM footprint (its NE notch is the porch zone) as photographed p.1; contributing rear garage is a separate building and is not modeled.",
  "South 1-story addition split (v<-3.2) inferred: footprint has no break; slider windows from text, unseen in photo.",
  "West/south fenestration inferred from text window type; only east/north elevations photographed. Siding color light gray-white from B/W photo tone, exact color unknown.",
  "Turned columns/scroll brackets/spindle railing simplified to posts+rails+balusters.",
  "ORIENTATION FLAG: photo p.1 caption 'East elevation' composition (chimney bay left, porch right) does not reconcile with footprint+text cardinals (bay north, porch east) from a NE camera; modeled per footprint+text, exact photo viewpoint not reproduced."]}

U, V = (0.995, 0.105), (-0.105, 0.995)
def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]

def vol(B, u0, u1, v0, v1, h0, h1, mat="wall", top=True):
    c = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
    ref = T((u0 + u1) / 2, (v0 + v1) / 2)
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def face(u0, v0, u1, v1, ref_uv=(0, 0)):
    return T(u0, v0), T(u1, v1), T(*ref_uv)

def gable_roof(B, u0, u1, v0, v1, eave, ridge, axis="u", over=0.42):
    if axis == "u":  # ridge along u, gables at u ends
        vc = (v0 + v1) / 2
        for vv in (v1 + over, v0 - over):
            B.g.quad("roof", P(T(u0 - over, vv), eave), P(T(u1 + over, vv), eave),
                     P(T(u1 + over, vc), ridge), P(T(u0 - over, vc), ridge), u=4, v=2)
        for uu in (u0, u1):
            B.g.triangle("wall", P(T(uu, v0), eave), P(T(uu, v1), eave), P(T(uu, vc), ridge))
    else:  # ridge along v, gables at v ends
        uc = (u0 + u1) / 2
        for uu in (u0 - over, u1 + over):
            B.g.quad("roof", P(T(uu, v0 - over), eave), P(T(uu, v1 + over), eave),
                     P(T(uc, v1 + over), ridge), P(T(uc, v0 - over), ridge), u=4, v=2)
        for vv in (v0, v1):
            B.g.triangle("wall", P(T(u0, vv), eave), P(T(u1, vv), eave), P(T(uc, vv), ridge))

def win(B, seg, t, w=0.85, h0=1.35, h1=3.0):
    a, b, ref = seg
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=0, ref=ref)
    B.rect(a, b, t, w, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim", 0.09, ref)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # massing: 2-story main + north bay; 1-story south addition
    vol(B, -3.8, 4.2, -3.2, 4.1, 0, EAVE)
    vol(B, -3.8, 2.2, 4.1, 7.5, 0, EAVE)
    vol(B, -3.8, 4.2, -6.8, -3.2, 0, 3.05)
    # plastered rubble foundation + water table / belly band / frieze
    for (u0, u1, v0, v1) in [(-3.8, 4.2, -6.8, 4.1), (-3.8, 2.2, 4.1, 7.5)]:
        vol(B, u0 - 0.09, u1 + 0.09, v0 - 0.09, v1 + 0.09, 0, 0.82, "trim", top=False)
    for h in (0.82, 3.32, 5.52):
        for seg in [face(-3.8, 4.1, 4.2, 4.1), face(4.2, -3.2, 4.2, 4.1),
                    face(-3.8, -3.2, -3.8, 4.1), face(-3.8, 7.5, 2.2, 7.5),
                    face(2.2, 4.1, 2.2, 7.5), face(-3.8, 4.1, -3.8, 7.5)]:
            a, b, ref = seg
            B.strip(a, b, h, h + 0.17, "trim", 0.06, ref)
    # corner trim boards
    for (u, v) in [(-3.8, 7.5), (2.2, 7.5), (4.2, 4.1), (4.2, -3.2), (-3.8, -3.2)]:
        vol(B, u - 0.09, u + 0.09, v - 0.09, v + 0.09, 0.82, EAVE, "trim", top=False)
    # cross-axis 12/12 roofs + eave returns (trim strips at gable eaves)
    gable_roof(B, -3.8, 4.2, -3.2, 4.1, EAVE, RIDGE, axis="u")
    gable_roof(B, -3.8, 2.2, 4.1, 7.5, EAVE, 9.0, axis="v")
    for seg in [face(-3.8, 7.5, 2.2, 7.5), face(4.2, -3.2, 4.2, 4.1)]:
        a, b, ref = seg
        B.strip(a, b, EAVE - 0.22, EAVE, "trim", 0.30, ref)  # eave return/soffit
    # south addition gable+shed roof, asphalt
    gable_roof(B, -3.8, 4.2, -6.8, -3.2, 3.05, 4.75, axis="u", over=0.3)
    # exterior stucco/brick chimney, north bay, flared base (photo)
    vol(B, -1.65, -0.35, 7.45, 8.45, 0, 1.7, "trim")
    vol(B, -1.52, -0.48, 7.45, 8.28, 1.7, TOTAL, "wall", top=False)
    vol(B, -1.55, -0.45, 7.38, 8.3, TOTAL - 0.22, TOTAL, "trim")

    # ---- north bay face (v=7.5): paired 1/1 flanking chimney, both floors
    seg = face(-3.8, 7.5, 2.2, 7.5, (-0.8, 4))
    for t in (0.17, 0.83):
        win(B, seg, t, 0.9, 1.25, 2.95)
        win(B, seg, t, 0.9, 3.75, 5.35)
    win(B, seg, 0.5, 0.7, 6.7, 7.9)  # gable window (behind chimney top, photo)
    # bay east/west sides
    seg = face(2.2, 7.5, 2.2, 4.1, (-0.8, 4))
    win(B, seg, 0.5, 0.85, 3.75, 5.35); win(B, seg, 0.5, 0.85, 1.25, 2.95)
    seg = face(-3.8, 4.1, -3.8, 7.5, (-0.8, 4))
    win(B, seg, 0.5, 0.85, 3.75, 5.35); win(B, seg, 0.5, 0.85, 1.25, 2.95)

    # ---- wrap porch: east strip + north return in footprint notch
    vol(B, 4.2, 6.05, -1.6, 4.1, 0, 0.62, "trim")          # east deck
    vol(B, 2.2, 6.05, 4.1, 5.95, 0, 0.62, "trim")          # north return deck
    # vertical slat skirting below deck edges
    for seg in [face(6.05, -1.6, 6.05, 4.1, (0, 0)), face(2.2, 5.95, 6.05, 5.95, (0, 0))]:
        a, b, ref = seg
        B.strip(a, b, 0.04, 0.58, "accent", 0.03, ref)
    # porch shed roofs sloping out, fascia trim
    B.g.quad("roof", P(T(4.05, -1.85), 3.62), P(T(4.05, 4.35), 3.62),
             P(T(6.3, 4.35), 3.12), P(T(6.3, -1.85), 3.12), u=4, v=1)
    B.g.quad("roof", P(T(2.05, 3.95), 3.62), P(T(6.3, 3.95), 3.62),
             P(T(6.3, 6.2), 3.12), P(T(2.05, 6.2), 3.12), u=4, v=1)
    # turned columns (posts + cap/base) + spindle railing
    cols = [(5.85, v) for v in (-1.35, 0.55, 2.45, 4.0)] + \
           [(u, 5.75) for u in (2.5, 4.1, 5.85)]
    for (u, v) in cols:
        p = T(u, v)
        B.column(p, 0.09, 0.62, 3.12, "trim", seg=10)
        vol(B, u - 0.16, u + 0.16, v - 0.16, v + 0.16, 2.82, 3.12, "trim", top=False)
    for seg in [face(5.85, -1.35, 5.85, 4.0, (0, 0)), face(2.5, 5.75, 5.85, 5.75, (0, 0))]:
        a, b, ref = seg
        B.strip(a, b, 1.42, 1.54, "trim", 0.02, ref)
        B.strip(a, b, 0.68, 0.78, "trim", 0.02, ref)
        n = 26
        for i in range(n):
            B.rect(a, b, (i + 0.5) / n, 0.045, 0.78, 1.42, "trim", 0.02, ref)
    # corner steps (photo centre) + small gable over Adirondac steps
    seg = face(6.05, 4.1, 6.05, 5.95, (0, 0))
    a, b, ref = seg
    B.steps(a, b, 0.5, w=1.7, top=0.62, nsteps=3, ref=ref)
    gable_roof(B, 5.9, 7.5, 4.25, 5.8, 3.05, 3.85, axis="u", over=0.15)
    for (u, v) in [(7.25, 4.45), (7.25, 5.6)]:
        B.column(T(u, v), 0.08, 0.0, 3.05, "trim", seg=10)
    # east wall behind porch: door + windows; upper east windows
    seg = face(4.2, -3.2, 4.2, 4.1, (0, 0))
    a, b, ref = seg
    B.door(a, b, 0.78, w=1.0, h0=0.62, h1=2.85, mat="accent", ref=ref, transom_h=0.35)
    win(B, seg, 0.45, 0.95, 1.25, 2.95); win(B, seg, 0.15, 0.95, 1.25, 2.95)
    win(B, seg, 0.30, 0.9, 3.75, 5.35); win(B, seg, 0.72, 0.9, 3.75, 5.35)
    # north wall of main block (behind return porch): second entrance
    seg = face(2.2, 4.1, 4.2, 4.1, (0, 0))
    a, b, ref = seg
    B.door(a, b, 0.5, w=1.0, h0=0.62, h1=2.85, mat="accent", ref=ref)
    # west side inferred pairs; south addition horizontal sliders
    seg = face(-3.8, -3.2, -3.8, 4.1, (0, 0))
    for t in (0.28, 0.72):
        win(B, seg, t, 0.9, 1.25, 2.95); win(B, seg, t, 0.9, 3.75, 5.35)
    seg = face(-3.8, -6.8, 4.2, -6.8, (0, 0))
    for t in (0.22, 0.5, 0.78):
        a, b, ref = seg
        B.window(a, b, t, 1.5, 1.55, 2.35, "accent", trim=True, mullions=1, ref=ref)
    seg = face(4.2, -6.8, 4.2, -3.2, (0, 0))
    a, b, ref = seg
    B.window(a, b, 0.5, 1.4, 1.55, 2.35, "accent", trim=True, mullions=1, ref=ref)
    seg = face(-3.8, -6.8, -3.8, -3.2, (0, 0))
    a, b, ref = seg
    B.window(a, b, 0.5, 1.4, 1.55, 2.35, "accent", trim=True, mullions=1, ref=ref)
    # low basement entry, west
    seg = face(-3.8, -6.8, -3.8, -3.2, (0, 0))
    a, b, ref = seg
    B.door(a, b, 0.82, w=0.85, h0=0.05, h1=1.15, mat="accent", ref=ref)
    return B

def main():
    result = write_model(REF, "Ellis, E. G., House", GERS, build(),
                         [0.82, 0.80, 0.74, 1], [0.30, 0.29, 0.28, 1],
                         [0.16, 0.20, 0.24, 1], EAVE, TOTAL, NOTE, texture="clapboard")
    out = {"ref": REF, "name": "Ellis, E. G., House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/ravalli/88001281/sculpt.py",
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
               "captionPagesViewed": [2],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
               "scriptPath": f"models/montana/ravalli/88001281/sculpt.py",
               "reviewRenderPaths": REVIEW["renders"],
               "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "noPhotoTextures": True, "noGenericGenerator": True,
               "fetchNote": "Cache-first; no NPS fetch in this batch (text + photos already cached).",
               "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
