#!/usr/bin/env python3
"""MANUAL bespoke: Fire Hall (now City Hall), Joliet (86000884).
Physical description + Photos PDF p.1 viewed (caption p.2, looking north).
Evidence: 1910, moved late 1940s; rectangular wood frame, daylight
basement, poured concrete foundation, white shiplap 3 sides, corner
boards, vertical batten mid side walls, gable roof clipped west end for
bell tower, flared eaves beaded soffit, green asbestos shingles over wood,
wood shingles gable ends, square bell tower centered on clipped end, low
pyramidal hipped roof flared eaves, corner boards + vertical strips,
segmental-arch casements enclose 4 belfry sides, clock face at tower
base, front asymmetrical off-center door concrete stoop + 1/1 window,
south side door+stoop, east rear shed addition beveled shiplap.
Footprint OSM rectangle 17.0x9.2m rotated 28deg (long axis NE, tower at
SW/west end, photo south wall). Eave 4.6/ridge 7.1/tower 11.4 inferred
from photo (ML height 6.39, manifest total 11.42 tower-scale)."""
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
REF, GERS = "86000884", "fbcc165d-3bbc-4282-98fd-2e8cdffdaf75"
EAVE, TOTAL = 4.6, 11.4
NOTE = ("Manual model from nomination physical description + photo p.1; white "
        "shiplap fire hall, clipped west gable, square bell tower pyramidal "
        "roof, green shingles; eave 4.6m/ridge 7.1m/tower 11.4m inferred.")
REVIEW = {"iterations": 2, "photoPagesViewed": [1], "captionPagesViewed": [2],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "evidenceQuotes": [
  "rectangular wood frame structure has a daylight basement",
  "detached one story building, it is cladded with white shiplap siding on three sides",
  "Corner boards are present and a vertical wood batten divides the horizontal cladding in half on the side walls",
  "gable roof is clipped on the west end to accomodate the bell tower",
  "flared eaves enclosed with beaded soffit, green asbestos shingles over the original wood shingles",
  "bell tower is centered on the clipped gable end. It is has a square shape and a low pyramidal hipped roof with flared eaves",
  "Casement windows framed in a segmental arch enclose the four sides of the belfry",
  "clock face is positioned at the base of the tower",
  "front facade is asymmetrical with an off center door with concrete stoop and a 1/1 doublehung window",
  "rear or east gable end has a shed addition cladded with beveled shiplap siding"],
 "gaps": ["Heights inferred from photo proportions (door/tower scale); ML 6.39m treated as roof-zone height, manifest total 11.42m matches tower.",
  "East shed addition extends ~0.8m beyond OSM footprint east end; footprint otherwise followed (17.0x9.2m, rotated 28deg).",
  "North wall fenestration inferred (text: original double-hung frames retained north); photo shows south+west only.",
  "Clock face modelled on south tower shaft per photo dark panel; exact face detail not legible."]}

def rotate(B, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, y = v[i], -v[i+2]
                v[i] = x*c - y*s; v[i+2] = -(x*s + y*c)

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # main hall x-8.5..7.0, east shed addition, concrete foundation
    B.box("trim", -8.65, 7.15, -4.75, 4.75, 0, 0.75)
    B.box("wall", -8.5, 7.0, -4.6, 4.6, 0.6, EAVE)
    B.box("wall", 7.0, 9.3, -3.2, 3.2, 0.4, 3.3)
    B.roof_quad("roof", ([6.8,-3.55],3.85), ([6.8,3.55],3.85),
                ([9.6,3.55],3.15), ([9.6,-3.55],3.15))
    # gable roof clipped at west (tower) end, flared eave strips
    B.roof_quad("roof", ([-8.85,-4.95],EAVE), ([7.35,-4.95],EAVE),
                ([7.35,0],7.1), ([-6.4,0],7.1))
    B.roof_quad("roof", ([7.35,4.95],EAVE), ([-8.85,4.95],EAVE),
                ([-6.4,0],7.1), ([7.35,0],7.1))
    B.roof_quad("roof", ([-8.85,4.95],EAVE), ([-8.85,-4.95],EAVE),
                ([-6.4,0],7.1), ([-6.4,0],7.1))  # clipped west slope
    # east gable triangle (wood shingles) + west gable remnant behind tower
    from manual_lib import P
    B.g.triangle("wall", P([7.0,-4.6],EAVE), P([7.0,4.6],EAVE), P([7.0,0],7.1))
    B.g.triangle("wall", P([-8.5,4.6],EAVE), P([-8.5,-4.6],EAVE), P([-8.5,0],6.35))
    for a, b in [([-8.5,-4.6],[7.0,-4.6]), ([7.0,4.6],[-8.5,4.6])]:
        B.strip(a, b, EAVE-0.32, EAVE-0.05, "trim", 0.14)  # flared eave/soffit
        B.poly(a, b, 0.5, 0.22, [(-.5,0.75),(.5,0.75),(.5,EAVE),(-.5,EAVE)], "trim", 0.06)  # mid batten
    # corner boards
    for cx, cy in ((-8.5,-4.6),(-8.5,4.6),(7.0,-4.6),(7.0,4.6)):
        B.box("trim", cx-0.14, cx+0.14, cy-0.14, cy+0.14, 0.6, EAVE)
    # WEST front: off-center door + stoop, 1/1 window
    front = ([-8.5,4.6],[-8.5,-4.6])
    B.door(front[0], front[1], 0.68, w=1.05, h0=0.75, h1=3.05, transom=False)
    B.steps(front[0], front[1], 0.68, w=1.7, top=0.75, n=3)
    B.rect(front[0], front[1], 0.3, 0.95, 1.7, 3.5)
    B.rect(front[0], front[1], 0.88, 0.8, 0.25, 0.95)  # basement light
    # SOUTH wall (photo): tall, pair, small square, tall, east door+stoop
    south = ([-8.5,-4.6],[7.0,-4.6])
    def st(x): return (x+8.5)/15.5
    B.rect(south[0], south[1], st(-4.6), 0.9, 1.8, 3.7)
    B.rect(south[0], south[1], st(-0.7), 0.85, 2.0, 3.5)
    B.rect(south[0], south[1], st(0.35), 0.85, 2.0, 3.5)
    B.rect(south[0], south[1], st(2.9), 0.75, 2.5, 3.3)
    B.rect(south[0], south[1], st(5.1), 0.9, 1.8, 3.7)
    B.door(south[0], south[1], st(6.35), w=0.95, h0=0.75, h1=3.0, transom=False)
    B.steps(south[0], south[1], st(6.35), w=1.6, top=0.75, n=3)
    for x in (-2.5, 1.8, 4.2):
        B.rect(south[0], south[1], st(x), 0.8, 0.22, 0.8)
    # NORTH wall: original double-hung windows
    north = ([7.0,4.6],[-8.5,4.6])
    for x in (-5.5,-2.0,1.5,5.0):
        B.rect(north[0], north[1], (7.0-x)/15.5, 0.95, 1.8, 3.7)
    # EAST shed: door + window
    shed = ([9.3,-3.2],[9.3,3.2])
    B.door(shed[0], shed[1], 0.32, w=0.95, h0=0.4, h1=2.6, transom=False)
    B.rect(shed[0], shed[1], 0.72, 0.9, 1.5, 2.7)
    # BELL TOWER centered on clipped west end
    tx = -7.15
    B.box("wall", tx-1.35, tx+1.35, -1.35, 1.35, 3.4, 8.15)
    for cx, cy in ((tx-1.35,-1.35),(tx-1.35,1.35),(tx+1.35,-1.35),(tx+1.35,1.35)):
        B.box("trim", cx-0.13, cx+0.13, cy-0.13, cy+0.13, 3.4, 8.15)
    # vertical strips + clock on south shaft, strips west
    for face in [([tx-1.35,-1.35],[tx+1.35,-1.35]), ([tx-1.35,1.35],[tx-1.35,-1.35])]:
        for t in (0.28, 0.5, 0.72):
            B.poly(face[0], face[1], t, 0.14, [(-.5,4.0),(.5,4.0),(.5,8.0),(-.5,8.0)], "trim", 0.05)
    B.disc([tx-1.35,-1.35],[tx+1.35,-1.35], 0.5, 1.05, 5.3, "accent", 0.12, ring=True)
    B.disc([tx-1.35,1.35],[tx-1.35,-1.35], 0.5, 1.05, 5.3, "accent", 0.12, ring=True)
    # belfry: segmental-arch casements 4 sides, trim band below/above
    B.box("trim", tx-1.5, tx+1.5, -1.5, 1.5, 8.15, 8.38)
    B.box("wall", tx-1.3, tx+1.3, -1.3, 1.3, 8.38, 9.55)
    bfaces = [([tx-1.3,-1.3],[tx+1.3,-1.3]), ([tx+1.3,1.3],[tx-1.3,1.3]),
              ([tx-1.3,1.3],[tx-1.3,-1.3]), ([tx+1.3,-1.3],[tx+1.3,1.3])]
    for a, b in bfaces:
        for t in (0.27, 0.5, 0.73):
            B.arch(a, b, t, 0.62, 8.5, 9.45)
    B.box("trim", tx-1.55, tx+1.55, -1.55, 1.55, 9.55, 9.78)  # flared eave
    B.hip(tx-1.45, tx+1.45, -1.45, 1.45, 9.72, 11.05, 1.42, over=0.18)
    B.g.sphere("accent", [tx, 11.18, 0], 0.17, segments=10, rings=6)
    B.box("accent", tx-0.035, tx+0.035, -0.035, 0.035, 11.05, TOTAL)
    rotate(B, 28)
    return B

def main():
    result = write_model(REF, "Fire Hall", GERS, build(),
        [0.93,0.91,0.85,1], [0.24,0.37,0.29,1], [0.16,0.20,0.24,1],
        EAVE, TOTAL, NOTE, texture="clapboard")
    out = {"ref": REF, "name": "Fire Hall", "manual": True,
     "method": "manual-bespoke", "script": f"models/montana/carbon/86000884/sculpt.py",
     "model": f"public/models/montana/{REF}.gltf", "bytes": result["bytes"],
     "triangles": result["triangles"], "eaveHeightM": EAVE, "totalHeightM": TOTAL,
     "iterations": REVIEW["iterations"],
     "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "gaps": REVIEW["gaps"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt",
       "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"],
       "captionPagesViewed": REVIEW["captionPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0",
       "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"models/montana/carbon/86000884/sculpt.py",
       "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."},
     "footprintMismatch": "Minor: OSM rectangle followed; east shed addition extends ~0.8m past footprint; heights inferred from photo vs ML 6.39m."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
