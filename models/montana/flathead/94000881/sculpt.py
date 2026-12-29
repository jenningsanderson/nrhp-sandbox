#!/usr/bin/env python3
"""MANUAL bespoke model: Equity Supply Company Elevator and Creamery
(94000881), Kalispell -- FOOTPRINT MISMATCH FLAGGED, read gaps.
Built by hand from nomination Section 7 + continuation + Photos PDF
pp.1-29 odd (viewed; captions even pp.), NOT the generic generator.
Text: complex of two warehouses, two metal-sheathed cribbed-wood grain
elevators topped by triangular cupolas (58 ft originally, two sections
extended to 70 ft = 21.3 m by 1927), chutes to railroad spur, modern
grain tanks (non-contributing), creamery, shop; 6 contributing
buildings. Elevator flanked by 1-story warehouses parallel to tracks;
east warehouse metal-clad, random-rubble basement faced concrete, one
loading bay east; creamery NE corner, 2-story concrete+wood 60x80 ft,
flat roofline changed to shallow arched roof after 1956 fire, almost
completely surrounded by 1- and 2-story concrete additions, east side
shiplap w/ T-111 curved upper section, office 16x24 ft w/ four windows;
NW warehouse 1941 corrugated metal, large west bay opening.
Photos: p.1 creamery shallow-arched block, arched end w/ EQUITY'S sign
+ pair upper windows, long side w/ loading-dock canopy, doors, small
windows, flat 2-story addition beyond, elevators/tanks behind; p.3
addition + silo/elevator + warehouse; p.7/p.29 metal gabled warehouse
along tracks, loading door in gable end, elevator headhouses behind;
p.11/p.17 creamery additions; p.19 feed-center warehouse; p.23/p.25/
p.27 elevator headhouses, chutes, tanks.
FOOTPRINT: single OSM polygon 23.3x~10.5 m rotated ENE (provisional/
low) -- one block of a 6-building complex, cannot contain elevators+
warehouses+creamery. Sculpted as the creamery block it most plausibly
roots (length 23.3 m ~ creamery 80 ft; arched roof signature p.1) with
east flat-roof addition + north concrete addition strip inside the
footprint jog. Elevators/cupolas/chutes/warehouses/tanks are NOT
invented onto this footprint. Local u=ENE (bearing 75), v=NNW.
Heights: eave 4.4 / arch top 7.6 / addition 5.8, photo proportions;
ML 5.75 lies between eave and arch top.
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

REF, GERS = "94000881", "1b8a7223-b491-44f9-94e0-13a28656dbe1"
EAVE, RIDGE, TOTAL = 4.4, 7.6, 8.0  # arch 7.6 + roof vents
NOTE = ("Manual model from nomination Section 7 + photos; FOOTPRINT "
        "MISMATCH: single provisional 23.3x10.5m polygon is one block of "
        "a 6-building complex, sculpted as creamery arched-roof block "
        "(eave 4.4m/arch 7.6m, ML 5.75 between) + east/north additions "
        "inside footprint. Grain elevators (70ft, triangular cupolas, "
        "chutes), warehouses and tanks not in footprint, not modeled.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": list(range(1, 31)),
 "photoPagesZoomed": [1, 7],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "dominant feature ... is the group of metal-sheathed grain elevators topped by triangular cupolas",
  "property consists of two warehouses, two grain elevators, modern grain tanks, a creamery, and a shop",
  "elevator is of cribbed construction",
  "When built, the high point of the elevator was 58', but by 1927 two sections had been extended to 70' high",
  "Chutes extend from the elevators to the train tracks",
  "grain elevator is flanked by one-story warehouses on either side, parallel to the railroad tracks",
  "creamery is located in the northeast corner of the block",
  "flat roofline of the creamery was changed to a shallow arched roof",
  "building is almost completely surrounded by one- and two-story concrete additions",
  "east side of the original building has shiplap siding, with T-111 in the curved upper section",
  "warehouse in the northwest corner ... has been sheathed in corrugated metal since it was constructed",
  "foundation: STONE; CONCRETE roof: METAL; ASPHALT walls: METAL; CONCRETE; WOOD: Weatherboard"],
 "gaps": [
  "FOOTPRINT MISMATCH (major): provisional/low single polygon cannot represent the 6 contributing buildings; elevators with triangular cupolas (21.3m), loading chutes, both warehouses, shop and modern tanks are outside this footprint and deliberately not fabricated onto it. Coordinator: needs multi-footprint treatment or re-match before this reads as the complex.",
  "Block identity as creamery is inferred (length vs 60x80ft text, arched roof p.1); width 10.5m vs text 60ft/18.3m does not match, additions may account for difference. If footprint is actually a warehouse, roof form is wrong -- flagged.",
  "Sign shown as blank panel (no lettering geometry, no photo texture); exact paint color unknown from B/W photos, light painted metal/concrete per tone.",
  "North addition strip follows footprint jog; its fenestration inferred from p.11/p.17 additions."]}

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

def arch_profile(v0, v1, eave, top, n=9):
    """(v,h) points across shallow barrel arch."""
    vc, half = (v0 + v1) / 2, (v1 - v0) / 2
    return [(vc + half * math.cos(math.pi * i / n),
             eave + (top - eave) * math.sin(math.pi * i / n) ** 0.85)
            for i in range(n + 1)]  # v1 -> v0

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # creamery main block u-11.25..7, v-5.5..4.05; walls to eave
    vol(B, -11.25, 7, -5.5, 4.05, 0, EAVE)
    vol(B, -11.35, 7.1, -5.6, 4.15, 0, 0.7, "roof", top=False)  # concrete base
    # shallow barrel-arched roof (segmented), axis along u
    prof = arch_profile(-5.75, 4.3, EAVE, RIDGE)
    for (va, ha), (vb, hb) in zip(prof, prof[1:]):
        B.g.quad("roof", P(T(-11.45, va), ha), P(T(7.15, va), ha),
                 P(T(7.15, vb), hb), P(T(-11.45, vb), hb), u=5, v=1)
    # arched end walls (west sign end + east end against addition)
    for uu in (-11.25, 7):
        prof_e = arch_profile(-5.5, 4.05, EAVE, RIDGE - 0.05)
        cen = T(uu, -0.72)
        for (va, ha), (vb, hb) in zip(prof_e, prof_e[1:]):
            B.g.triangle("wall", P(cen, EAVE), P(T(uu, va), ha), P(T(uu, vb), hb))
    # east flat-roof 2-story concrete addition (p.1 right / p.3)
    vol(B, 7, 12.1, -5.5, 4.05, 0, 5.8)
    vol(B, 6.9, 12.2, -5.65, 4.2, 5.8, 6.05, "roof")  # parapet cap
    # north 1-story concrete addition strip in footprint jog
    vol(B, -11.25, 5.25, 4.05, 6.0, 0, 4.15)
    vol(B, -11.35, 5.35, 3.95, 6.1, 4.15, 4.35, "roof")
    # roof vents (p.1 small stacks on arch)
    for u in (-6, 0, 4.5):
        p = T(u, -0.7)
        B.g.cylinder("accent", [p[0], RIDGE - 0.25, -p[1]], 0.16, 0.65, segments=8)

    # ---- west arched sign end (photo p.1): sign panel, pair windows, door
    seg = face(-11.25, 4.05, -11.25, -5.5, (0, 0))
    a, b, ref = seg
    B.rect(a, b, 0.34, 3.6, 4.85, 5.95, "trim", 0.06, ref)   # sign panel, no letters
    B.rect(a, b, 0.34, 3.6, 4.85, 5.08, "accent", 0.08, ref)
    for t in (0.62, 0.72):
        B.window(a, b, t, 0.8, 4.9, 5.9, "accent", trim=True, ref=ref)
    B.door(a, b, 0.30, w=1.1, h0=0.15, h1=2.5, mat="accent", ref=ref)
    B.window(a, b, 0.68, 1.0, 1.4, 2.7, "accent", trim=True, mullions=1, ref=ref)
    # ---- south long side: dock canopy, doors, small windows (p.1)
    seg = face(-11.25, -5.5, 7, -5.5, (0, 0))
    a, b, ref = seg
    for t in (0.14, 0.30, 0.86):
        B.window(a, b, t, 0.85, 2.1, 3.3, "accent", trim=True, ref=ref)
    B.door(a, b, 0.68, w=1.15, h0=0.55, h1=2.75, mat="accent", ref=ref)
    # loading dock + canopy at centre-south
    vol(B, -2.6, 0.6, -6.7, -5.5, 0, 0.85, "roof")
    B.g.quad("roof", P(T(-2.85, -5.35), 3.35), P(T(0.85, -5.35), 3.35),
             P(T(0.85, -6.95), 3.0), P(T(-2.85, -6.95), 3.0), u=2, v=1)
    for u in (-2.55, 0.55):
        vol(B, u - 0.09, u + 0.09, -6.85, -6.67, 0.85, 3.0, "accent", top=False)
    B.door(a, b, 0.455, w=1.9, h0=0.85, h1=3.0, mat="accent", ref=ref)
    # shiplap/T-111 band lines on south wall
    for h in (1.6, 3.1):
        B.strip(a, b, h, h + 0.09, "trim", 0.04, ref)
    # ---- east addition fenestration: band windows upper, doors lower
    seg = face(7, -5.5, 12.1, -5.5, (0, 0))
    a, b, ref = seg
    for t in (0.22, 0.5, 0.78):
        B.window(a, b, t, 1.15, 3.9, 5.1, "accent", trim=True, mullions=1, ref=ref)
        B.window(a, b, t, 0.9, 1.5, 2.8, "accent", trim=True, ref=ref)
    seg = face(12.1, -5.5, 12.1, 4.05, (0, 0))  # east loading bay
    a, b, ref = seg
    B.door(a, b, 0.42, w=2.6, h0=0.4, h1=3.4, mat="accent", ref=ref)
    B.window(a, b, 0.42, 1.2, 4.1, 5.2, "accent", trim=True, mullions=1, ref=ref)
    B.window(a, b, 0.8, 0.85, 1.6, 2.8, "accent", trim=True, ref=ref)
    vol(B, 12.1, 13.0, -2.6, 0.4, 0, 0.4, "roof")  # east dock slab
    # ---- north side: addition windows/doors, main wall above
    seg = face(5.25, 6.0, -11.25, 6.0, (0, 0))
    a, b, ref = seg
    for t in (0.14, 0.34, 0.62, 0.84):
        B.window(a, b, t, 0.95, 1.7, 3.0, "accent", trim=True, mullions=1, ref=ref)
    B.door(a, b, 0.48, w=1.1, h0=0.15, h1=2.6, mat="accent", ref=ref)
    seg = face(12.1, 4.05, 7, 4.05, (0, 0))
    a, b, ref = seg
    for t in (0.3, 0.7):
        B.window(a, b, t, 1.0, 3.9, 5.1, "accent", trim=True, ref=ref)
    return B

def main():
    result = write_model(REF, "Equity Supply Company Elevator and Creamery", GERS, build(),
                         [0.79, 0.77, 0.71, 1], [0.62, 0.62, 0.60, 1],
                         [0.18, 0.20, 0.22, 1], EAVE, TOTAL, NOTE, texture="metal")
    out = {"ref": REF, "name": "Equity Supply Company Elevator and Creamery",
           "manual": True, "method": "manual-bespoke",
           "script": f"models/montana/flathead/94000881/sculpt.py",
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
               "captionPagesViewed": list(range(2, 31, 2)),
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
               "scriptPath": f"models/montana/flathead/94000881/sculpt.py",
               "reviewRenderPaths": REVIEW["renders"],
               "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "noPhotoTextures": True, "noGenericGenerator": True,
               "fetchNote": "Cache-first; no NPS fetch in this batch (text + photos already cached).",
               "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
