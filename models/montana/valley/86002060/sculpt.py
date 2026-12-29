#!/usr/bin/env python3
"""MANUAL bespoke model: Employee's Hotel and Garage / Fort Peck Hotel
(86002060), Fort Peck. Built by hand from nomination Description +
Photos PDF pp.1,3,5,7 (viewed; captions even pp.), NOT the generic
generator. Text: basically rectangular 2-story Swiss Chalet hotel facing
grass mall, hip roof with dormers, gable entry on center with exposed
timber construction extending over a circular drive-through, wood
framing, horizontal siding, exposed timbers, composite roofing, painted
finish, screened-in porch across the front facing the mall; buildings
stained brown or gray with darker trim (significance). Garage behind/
east on Osage Ave: utilitarian rectangular, flat roof, 17 bays each
side (34 total), wood frame, horizontal siding, wood garage doors --
a separate building, NOT in this single footprint (photo p.7).
Photos: p.1 looking NE, short end w/ broad hip roof, exterior stair to
2nd-floor balcony/deck, long side regular shuttered windows both
floors, cross-gable/dormer behind; p.3 looking NE along front, full
screened porch under shed roof w/ slat skirt, upper shuttered windows,
shed dormer, drive-through gable at entry, chimneys; p.5 looking SE,
exposed-timber truss entry gable over drive, screened porch right,
main gable/hip behind w/ shuttered windows. Footprint (Microsoft ML
only, provisional/low) is a rotated rectangle 45.8x12.0 m, long axis
bearing 75 (ENE-WSW); front modeled on SSE long side, entry near centre
(u=-4) per text 'on center' + photos (junction of front block/wing).
ML height 3.40 m rejected (2 stories + hip). Eave 6.3 / ridge 9.1 /
chimney 9.6 inferred from photo proportions. Local u=ENE, v=NNW.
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

REF, GERS = "86002060", "4aa6289f-1448-4772-918c-23bc7c769203"
EAVE, RIDGE, TOTAL = 6.3, 9.1, 9.6
NOTE = ("Manual model from nomination Description + photos pp.1,3,5; ML "
        "footprint 45.8x12.0m rotated ENE (provisional/low), ML height "
        "3.40m rejected for 2-story Swiss Chalet hip roof, eave 6.3m/"
        "ridge 9.1m/chimney 9.6m inferred from photo proportions. "
        "Screened porch + drive-through entry project SSE beyond "
        "footprint; separate 34-bay garage not modeled.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2, 3, 4, 5, 6, 7, 8],
 "photoPagesZoomed": [1, 3, 5],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-rear.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "The hotel is basically rectangular in shape",
  "The hotel is a two-story structure, built in the Swiss Chalet style",
  "The building has a hip roof with dormers and a gable entry on center with exposed timber construction",
  "construction materials included wood framing, horizontal siding, and exposed timbers. The roofing is composite",
  "A screened-in porch is located across the front of the hotel, facing the grass mall",
  "The gable entry extends over a circular drive-through, so that guests are protected from the weather",
  "The garage is located behind and to the east of the hotel",
  "It has 17 bays on either side of the structure, totalling 34",
  "buildings ... were stained brown or gray with darker trim"],
 "gaps": [
  "FOOTPRINT FLAG: provisional/low match, Microsoft ML only; single 45.8x12.0m rectangle modeled as the hotel. The 34-bay flat-roof garage (separate, behind/east, photo p.7) is not in this footprint and is not modeled -- coordinator to confirm footprint is hotel not garage.",
  "Screened porch and drive-through entry gable project SSE beyond footprint as photographed; front-side assignment (SSE long side) inferred from mall/drive photos, cardinal orientation of mall not in text.",
  "ML height 3.40m rejected; heights/dormer count inferred from photos. Dark brown siding from text stain + B/W tone; shutters light per photos.",
  "Exterior stair/balcony (p.1, WSW end) simplified; screen mesh shown as dark panels with rails."]}

U, V = (0.966, 0.259), (-0.259, 0.966)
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

def hip_roof(B, u0, u1, v0, v1, eave, top, inset_u=7.0, over=0.55):
    vc = (v0 + v1) / 2
    for vv in (v1 + over, v0 - over):
        B.g.quad("roof", P(T(u0 - over, vv), eave), P(T(u1 + over, vv), eave),
                 P(T(u1 - inset_u, vc), top), P(T(u0 + inset_u, vc), top), u=6, v=2)
    B.g.triangle("roof", P(T(u1 + over, v0 - over), eave), P(T(u1 + over, v1 + over), eave),
                 P(T(u1 - inset_u, vc), top))
    B.g.triangle("roof", P(T(u0 - over, v1 + over), eave), P(T(u0 - over, v0 - over), eave),
                 P(T(u0 + inset_u, vc), top))
    vol(B, u0 + inset_u, u1 - inset_u, vc - 0.25, vc + 0.25, top - 0.12, top, "roof")

def gable_roof(B, u0, u1, v0, v1, eave, ridge, axis="v", over=0.4, gable_mat="wall"):
    if axis == "v":  # ridge along v, gable faces at v ends
        uc = (u0 + u1) / 2
        for uu in (u0 - over, u1 + over):
            B.g.quad("roof", P(T(uu, v0 - over), eave), P(T(uu, v1 + over), eave),
                     P(T(uc, v1 + over), ridge), P(T(uc, v0 - over), ridge), u=3, v=2)
        for vv in (v0, v1):
            B.g.triangle(gable_mat, P(T(u0, vv), eave), P(T(u1, vv), eave), P(T(uc, vv), ridge))
    else:
        vc = (v0 + v1) / 2
        for vv in (v1 + over, v0 - over):
            B.g.quad("roof", P(T(u0 - over, vv), eave), P(T(u1 + over, vv), eave),
                     P(T(u1 + over, vc), ridge), P(T(u0 - over, vc), ridge), u=3, v=2)
        for uu in (u0, u1):
            B.g.triangle(gable_mat, P(T(uu, v0), eave), P(T(uu, v1), eave), P(T(uu, vc), ridge))

def shutter_win(B, seg, t, w=1.05, h0=1.3, h1=3.0, shutters=True):
    a, b, ref = seg
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=1, ref=ref)
    B.rect(a, b, t, w, (h0 + h1) / 2 - 0.04, (h0 + h1) / 2 + 0.04, "trim", 0.09, ref)
    if shutters:
        n, L = B.outward(a, b, ref)
        for s in (-1, 1):
            B.rect(a, b, t + s * (w / 2 + 0.28) / L, 0.5, h0, h1, "trim", 0.06, ref)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # main 2-story block filling ML rectangle
    vol(B, -22.9, 22.9, -6, 6, 0, EAVE)
    vol(B, -23.0, 23.0, -6.1, 6.1, 0, 0.55, "roof", top=False)  # foundation
    # exposed-timber corner posts + belt at floor line (Swiss Chalet)
    for (u, v) in [(-22.9, -6), (22.9, -6), (22.9, 6), (-22.9, 6)]:
        vol(B, u - 0.16, u + 0.16, v - 0.16, v + 0.16, 0, EAVE, "accent", top=False)
    for seg in [face(-22.9, -6, 22.9, -6), face(22.9, 6, -22.9, 6)]:
        a, b, ref = seg
        B.strip(a, b, 3.28, 3.46, "accent", 0.05, ref)
        B.strip(a, b, EAVE - 0.3, EAVE, "accent", 0.08, ref)  # eave beam
    hip_roof(B, -22.9, 22.9, -6, 6, EAVE, RIDGE)
    # dormers front (shed/gable, photos) + rear
    for (u, side) in [(-15, -1), (5, -1), (15, -1), (-10, 1), (9, 1)]:
        v0, v1 = (-5.6, -2.2) if side < 0 else (2.2, 5.6)
        vol(B, u - 1.5, u + 1.5, v0, v1, 6.0, 7.55, "wall", top=False)
        gable_roof(B, u - 1.5, u + 1.5, v0, v1, 7.55, 8.45, axis="v", over=0.28)
        seg = face(u - 1.5, v0 if side < 0 else v1, u + 1.5, v0 if side < 0 else v1, (u, 0))
        shutter_win(B, seg, 0.5, 0.95, 6.35, 7.45, shutters=False)
    # chimneys on ridge (photos p.3/p.5)
    for u in (-8, 10):
        vol(B, u - 0.45, u + 0.45, -0.45, 0.45, 8.4, TOTAL, "accent")
        vol(B, u - 0.58, u + 0.58, -0.58, 0.58, TOTAL - 0.2, TOTAL, "trim")

    # ---- screened porch across SSE front
    vol(B, -21.5, 21.5, -8.3, -6, 0, 0.5, "roof")  # porch base/skirt
    B.g.quad("roof", P(T(-21.9, -5.7), 3.75), P(T(21.9, -5.7), 3.75),
             P(T(21.9, -8.75), 3.05), P(T(-21.9, -8.75), 3.05), u=8, v=1)
    seg = face(-21.5, -8.3, 21.5, -8.3, (0, 0))
    a, b, ref = seg
    B.strip(a, b, 0.5, 2.95, "roof", 0.02, ref)       # screen mesh
    for h in (0.55, 1.55, 2.9):
        B.strip(a, b, h, h + 0.13, "trim", 0.06, ref)   # screen rails
    for i in range(18):
        B.rect(a, b, (i + 0.5) / 18, 0.14, 0.5, 3.05, "accent", 0.06, ref)
    for u in range(-21, 22, 6):  # porch posts
        vol(B, u - 0.13, u + 0.13, -8.45, -8.15, 0.5, 3.05, "accent", top=False)
    # porch end screens
    for u in (-21.5, 21.5):
        seg = face(u, -8.3, u, -6, (0, 0))
        a, b, ref = seg
        B.strip(a, b, 0.5, 2.95, "roof", 0.02, ref)

    # ---- drive-through gable entry, exposed timber (u=-4)
    gable_roof(B, -7.6, -0.4, -13.2, -5.6, 4.35, 6.55, axis="v", over=0.5, gable_mat="wall")
    # open truss at outer gable: tie beam, king post, diagonals (trim/accent)
    seg = face(-7.6, -13.2, -0.4, -13.2, (-4, 0))
    a, b, ref = seg
    B.strip(a, b, 4.28, 4.52, "accent", 0.10, ref)
    B.rect(a, b, 0.5, 0.22, 4.5, 6.35, "accent", 0.10, ref)
    for t in (0.22, 0.78):
        B.rect(a, b, t, 0.18, 4.5, 5.55, "accent", 0.10, ref)
    for (u, v) in [(-7.3, -12.9), (-0.7, -12.9), (-7.3, -9.5), (-0.7, -9.5)]:
        vol(B, u - 0.2, u + 0.2, v - 0.2, v + 0.2, 0, 4.35, "accent", top=False)
    # entry steps/door behind drive-through, in screened porch line
    seg = face(-22.9, -6, 22.9, -6, (0, 0))
    a, b, ref = seg
    B.door(a, b, 0.413, w=1.7, h0=0.5, h1=2.95, mat="accent", ref=ref, transom_h=0.4)

    # ---- fenestration: front upper shuttered (11 bays), lower behind porch
    seg = face(-22.9, -6, 22.9, -6, (0, 0))
    for i in range(11):
        t = 0.06 + i * 0.088
        shutter_win(B, seg, t, 1.05, 4.05, 5.85)
        if abs(t - 0.413) > 0.05:
            shutter_win(B, seg, t, 1.05, 1.25, 2.95, shutters=False)
    # rear NNW: regular windows both floors (p.1 long side)
    seg = face(22.9, 6, -22.9, 6, (0, 0))
    for i in range(12):
        t = 0.05 + i * 0.082
        shutter_win(B, seg, t, 0.95, 4.05, 5.85)
        shutter_win(B, seg, t, 0.95, 1.25, 2.95, shutters=False)
    # ENE end
    seg = face(22.9, -6, 22.9, 6, (0, 0))
    for t in (0.28, 0.72):
        shutter_win(B, seg, t, 1.0, 4.05, 5.85)
        shutter_win(B, seg, t, 1.0, 1.25, 2.95, shutters=False)
    # WSW end + exterior stair to 2nd-floor balcony (photo p.1)
    seg = face(-22.9, 6, -22.9, -6, (0, 0))
    shutter_win(B, seg, 0.25, 1.0, 4.05, 5.85)
    shutter_win(B, seg, 0.78, 1.0, 1.25, 2.95, shutters=False)
    a, b, ref = seg
    B.door(a, b, 0.52, w=0.95, h0=3.35, h1=5.6, mat="accent", ref=ref)
    vol(B, -24.6, -22.9, -1.2, 2.6, 3.18, 3.38, "roof")  # balcony deck
    seg2 = face(-24.6, 2.6, -24.6, -1.2, (0, 0))
    aa, bb, rr = seg2
    B.strip(aa, bb, 4.25, 4.38, "accent", 0.03, rr)
    for i in range(8):
        B.rect(aa, bb, (i + 0.5) / 8, 0.07, 3.38, 4.25, "accent", 0.03, rr)
    for i in range(11):  # stair descending toward SSE along end face
        v = -1.2 - i * 0.42
        vol(B, -24.5, -23.1, v - 0.42, v, 0, 3.18 * (11 - i) / 11, "roof")
    return B

def main():
    result = write_model(REF, "Employee's Hotel and Garage", GERS, build(),
                         [0.43, 0.33, 0.24, 1], [0.38, 0.35, 0.32, 1],
                         [0.13, 0.14, 0.15, 1], EAVE, TOTAL, NOTE, texture="clapboard")
    out = {"ref": REF, "name": "Employee's Hotel and Garage", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/valley/86002060/sculpt.py",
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
               "captionPagesViewed": [2, 4, 6, 8],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
               "scriptPath": f"models/montana/valley/86002060/sculpt.py",
               "reviewRenderPaths": REVIEW["renders"],
               "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "noPhotoTextures": True, "noGenericGenerator": True,
               "fetchNote": "Cache-first; no NPS fetch in this batch (text + photos already cached).",
               "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
