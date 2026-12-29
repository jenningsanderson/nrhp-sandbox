#!/usr/bin/env python3
"""MANUAL bespoke: Davidson Building (83001059), Anaconda.
Section 7 + Photos PDF p.1 viewed (NW corner view; caption p.2).
Evidence: 1896, 2-story brick commercial, rectangular plan, corner
bartizan (granite+brick, bowl bottom, paired double-hung, granite
string course, corbelled paneling) at 2nd level NW, slender cast-iron
column + cut-out corner entry 1st; north facade cast-iron storefront
grid, recessed rail-and-stile doors, lavender glass-block band;
2nd north tripartite: central Serliano motif, terra-cotta plaque
'The Davidson 1896', truncated broken pediment, flanked by projecting
bay windows on brackets surmounted by blind arcades, string course,
corbelled blocking course, bollard granite pinnacles on half-round
engaged brick cylinders at ends; west facade brick pilaster bays,
small high segmental windows 1st, jack-arch double-hung 2nd, first
3 bays corbelled cornice, 4th truncated pediment, wider 2-section
storefront bay, final planar addition storefront + 4 double-hung 2nd.
Photo counts west upper: 3 narrow + blank pediment bay (tall chimney
behind) + 2 + 4. Footprint rotated rectangle 16.3 (N) x 42.3 (W) m,
north edge -14deg; model built local then rotated -14deg. Provisional
match (exact address, NRHP point 388m away) flagged. Parapet 8.7m
inferred photo (ML 5.4 mean-like), pinnacles 9.6, chimney 12."""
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
REF, GERS = "83001059", "a33e227c-b85f-4646-a10f-66f8b37fb603"
PARAPET, TOTAL = 8.7, 12.0
NOTE = ("Manual model from nomination Section 7 + photo p.1; 2-story "
        "brick, NW bartizan, tripartite north facade, pilaster west "
        "bays; parapet 8.7m/pinnacles 9.6m/chimney 12m inferred; "
        "provisional footprint flagged.")
REVIEW = {"iterations": 2, "photoPagesViewed": [1, 2],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "evidenceQuotes": [
  "two story structure on a regular rectangular plan",
  "bartizan of granite and brick at the second level and a slender cast iron column and corner cut out and building entry at the first level",
  "Slender cast iron members make an open grid for store front glazing with recessed rail and stile entry doors and a horizontal band of small obscure glass blocks of a lavendar hue",
  "second level of the north facade is tripartite in design with a centralized Serliano motif flanked by two projecting bay windows on brackets",
  "bay windows are surmounted by blind arcades, surmounted by a string course and topped with corbelled brick blocking course",
  "central bay has a terra-cotta plaque featuring the characters 'The Davidson' and '1896', surmounted by a truncated broken pediment",
  "bollard shaped granite pinnacles on half round engaged brick cylinders",
  "bartizan has a bowl shaped granite bottom, pairs of double hung windows surmounted by a granite string course and corbelled brick panneling",
  "west facade: brick pilasters divide into narrow vertical bays with small, high segmentally arched windows on the first floor and jack arched double hung windows on the second",
  "fourth bay has a truncated pediment; next bay wider, storefront glazing; final one bay addition of planar brick with storefront and four double hung windows on the second"],
 "gaps": ["PROVISIONAL MATCH: exact address in footprint but NRHP point 387.7m away, low confidence; footprint 16.3x42.3m rotated rectangle followed, coordinator verify.",
  "Heights inferred from photo proportions (ML height 5.4m); east/south elevations unseen -- plain brick, sparse windows labeled inference.",
  "Plaque lettering, lavender glass-block tint (accent band), cast-iron detail simplified; brick color inferred (B/W photo)."]}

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
    W, D = 8.15, 21.15  # local half width (N facade), half depth (W facade)
    B.box("wall", -W, W, -D, D, 0, PARAPET)
    B.box("roof", -W+0.35, W-0.35, -D+0.35, D-0.35, PARAPET-0.2, PARAPET+0.02)
    # corbelled cornice strips N + W, string courses
    north = ([-W, D], [W, D]); west = ([-W, D], [-W, -D])
    for f in (north, west):
        B.strip(f[0], f[1], PARAPET-0.85, PARAPET-0.55, "wall", 0.18)
        B.strip(f[0], f[1], PARAPET-0.3, PARAPET, "trim", 0.22)
        n = int((16.3 if f is north else 42.3)/0.55)
        for i in range(n):  # corbels
            B.poly(f[0], f[1], (i+0.5)/n, 0.2, [(-.5,PARAPET-0.85),(.5,PARAPET-0.85),(.5,PARAPET-0.5),(-.5,PARAPET-0.5)], "trim", 0.2)
        B.strip(f[0], f[1], 4.55, 4.8, "trim", 0.12)  # floor band
    # ---- north facade tripartite (x -8.15..8.15, bartizan at west end)
    # projecting bay windows flanking center, on brackets, blind arcades
    for cx in (-4.9, 4.9):
        B.box("wall", cx-1.7, cx+1.7, D, D+0.55, 4.85, 7.15)
        for dx in (-1.1, 0, 1.1):
            B.box("trim", cx+dx-0.16, cx+dx+0.16, D+0.05, D+0.5, 4.45, 4.85)
            f = ([cx-1.7, D+0.55], [cx+1.7, D+0.55])
            B.rect(f[0], f[1], 0.5+dx/3.4, 0.82, 5.15, 7.0)
        for i in range(4):  # blind arcade above bay
            B.arch(north[0], north[1], 0.5+(cx-1.2+i*0.8)/16.3, 0.55, 7.3, 8.05, mat="wall")
    # central Serliano: tall arched center + narrow sides, plaque, pediment
    B.arch(north[0], north[1], 0.5, 1.35, 5.0, 7.25)
    for dx in (-1.45, 1.45):
        B.rect(north[0], north[1], 0.5+dx/16.3, 0.65, 5.0, 6.9)
    B.poly(north[0], north[1], 0.5, 3.2, [(-.5,7.55),(.5,7.55),(.5,8.2),(-.5,8.2)], "trim", 0.1)
    B.box("wall", -1.9, -0.35, D, D+0.35, PARAPET, PARAPET+0.55)  # broken pediment
    B.box("wall", 0.35, 1.9, D, D+0.35, PARAPET, PARAPET+0.55)
    # pinnacles: engaged half-round cylinders + bollard caps, N ends
    for cx in (-W+0.25, W-0.25):
        B.g.cylinder("wall", [cx, 4.8, -(D+0.1)], 0.34, PARAPET-4.8, segments=10)
        B.g.cylinder("trim", [cx, PARAPET, -(D+0.1)], 0.3, 0.55, segments=10)
        B.g.sphere("trim", [cx, PARAPET+0.72, -(D+0.1)], 0.32, segments=10, rings=6)
    # north storefront: glazing grid, recessed doors, lavender band
    B.strip(north[0], north[1], 3.85, 4.5, "accent", 0.1)
    for cx in (-5.6, -1.9, 1.9, 5.6):
        B.rect(north[0], north[1], 0.5+cx/16.3, 2.7, 0.45, 3.75, mullions=3)
    for cx in (-3.75, 0, 3.75):
        B.door(north[0], north[1], 0.5+cx/16.3, w=1.15, h0=0.1, h1=3.1, transom=False)
    # ---- NW bartizan: round turret 2nd level, bowl bottom, cut-out below
    bx, by = -W+0.55, D-0.55
    B.g.cylinder("wall", [bx, 4.95, -by], 1.85, 3.35, segments=14)
    B.g.cylinder("trim", [bx, 4.55, -by], 0.7, 0.45, segments=14, radius_top=1.8)
    B.g.cylinder("wall", [bx, 8.3, -by], 1.92, 0.4, segments=14)
    B.g.cylinder("trim", [bx, 8.22, -by], 1.94, 0.1, segments=14)
    for angd in (35, 80, 125, 170):  # paired windows around corner
        th = math.radians(angd)
        cx, cy = bx+1.88*math.cos(th), by+1.88*math.sin(th)
        f = ([cx-0.45*math.sin(th), cy+0.45*math.cos(th)],
             [cx+0.45*math.sin(th), cy-0.45*math.cos(th)])
        B.rect(f[0], f[1], 0.5, 0.8, 5.35, 7.35)
    # corner cut-out entry: dark recess + slender iron column
    B.box("accent", -W-0.02, -W+2.6, D-2.6, D+0.02, 0.1, 3.8)
    B.column(-W+0.35, D-0.35, 0, 4.55, r=0.09, mat="accent")
    B.door(([ -W, D-2.6], [-W, D]), [ -W, D-2.6], 0.5, w=1.2, h0=0.1, h1=3.0, transom=False) if False else None
    # ---- west facade bays (y from north D southward)
    # pilasters
    bay_edges = [D-3.2, D-7.4, D-11.6, D-15.8, D-20.0, D-26.5, -D]
    for y in bay_edges[:-1]:
        B.box("wall", -W-0.22, -W, y-0.28, y+0.28, 0, PARAPET-0.4)
    # 3 narrow bays: segmental 1st + jack-arch 2nd
    for cy in (D-5.3, D-9.5, D-13.7):
        B.arch(west[0], west[1], (D-cy)/42.3, 0.95, 1.7, 3.15)
        B.rect(west[0], west[1], (D-cy)/42.3, 0.95, 5.15, 7.25)
    # 4th bay truncated pediment (blank, photo) + tall chimney behind
    B.box("wall", -W-0.3, -W, D-19.6, D-16.4, PARAPET, PARAPET+0.6)
    B.chimney(-W+2.2, D-18.0, PARAPET-1, TOTAL, w=1.05, mat="wall")
    # wider storefront bay: 2 upper + glazing + canopy
    for cy in (D-21.6, D-24.9):
        B.rect(west[0], west[1], (D-cy)/42.3, 0.95, 5.15, 7.25)
    B.rect(west[0], west[1], (D-(D-23.25))/42.3, 5.2, 0.45, 3.5, mullions=4)
    B.box("roof", -W-1.15, -W, D-26.3, D-20.2, 3.55, 3.72)
    # final addition: 4 upper + storefront + canopy, slightly lower parapet
    for i in range(4):
        cy = D-28.6-i*3.4
        B.rect(west[0], west[1], (D-cy)/42.3, 0.95, 5.0, 7.05)
    B.rect(west[0], west[1], (D-(D-33.7))/42.3, 11.5, 0.45, 3.4, mullions=6)
    B.box("roof", -W-1.15, -W, -D+0.4, D-26.7, 3.45, 3.62)
    B.strip(west[0], west[1], 7.75, 8.05, "trim", 0.14)
    # east/south unseen: sparse windows (inference)
    east = ([W, -D], [W, D]); south = ([W, -D], [-W, -D])
    for t in (0.2, 0.4, 0.6, 0.8):
        B.rect(east[0], east[1], t, 0.95, 5.15, 7.25)
        B.rect(east[0], east[1], t, 0.95, 1.7, 3.15)
    for t in (0.3, 0.5, 0.7):
        B.rect(south[0], south[1], t, 0.95, 5.15, 7.25)
    rotate(B, -14)
    return B

def main():
    result = write_model(REF, "Davidson Building", GERS, build(),
        [0.55,0.36,0.28,1], [0.36,0.34,0.32,1], [0.17,0.21,0.27,1],
        PARAPET, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "Davidson Building", "manual": True,
     "method": "manual-bespoke", "script": f"models/montana/deer_lodge/83001059/sculpt.py",
     "model": f"public/models/montana/{REF}.gltf", "bytes": result["bytes"],
     "triangles": result["triangles"], "eaveHeightM": PARAPET, "totalHeightM": TOTAL,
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
       "reviewRenders": REVIEW["renders"], "script": f"models/montana/deer_lodge/83001059/sculpt.py",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
