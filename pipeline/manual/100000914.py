#!/usr/bin/env python3
"""MANUAL bespoke: Crump--Howard House (100000914), Helena.
TEXT-ONLY (no Photos PDF in cache; per task, sculpted from Section 7
and labeled as such -- no NPS fetch). Evidence: 1.5-story wood-frame
N-S Queen Anne on stone foundation, steeply pitched hipped roof with
lower cross gables, dominant decorated front (north) gable with
stickwork + pent roof, fiber-cement board 1st / patterned shingle 2nd,
original wood-shingle gables, enclosed 1-story front-porch component
(clipped NE corner, widow's walk above NW), applied entry porch north
with hex window west of door + paired window east, upper paired window
breaking pent roof; west: 1st single, 4-light stair window, 2nd single
into gable, louvered vent; south 1-story hipped carport-cum-addition
(1960/2008) with west integral porch + secondary door, paired 10-light
French doors south-west, 3x 4/1 south, 1x 4/1 east; east primary pair
1st + single 2nd into gable + vent. Rear house/garage is a second
contributing building, NOT in matched footprint, not modeled.
Footprint 8.3x15.3m: north front component only west 4.2m wide,
east wall recessed 2m -- followed as-is (flagged vs text pair-east).
Eave 4.5/ridge 7.5 inferred (ML height 5.49 is mean-like); color
inferred (text gives materials, no color)."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model, ROOT
REF, GERS = "100000914", "eb24164b-a8c8-4986-bd85-9788a297a4e4"
EAVE, RIDGE = 4.5, 7.5
NOTE = ("Manual TEXT-ONLY model (no Photos PDF cached) from nomination "
        "Section 7; 1.5-story Queen Anne, steep hip + cross gables, "
        "enclosed front porch + widow's walk, south hipped addition; "
        "eave 4.5m/ridge 7.5m and color inferred, rear house not modeled.")
REVIEW = {"iterations": 2, "photoPagesViewed": [],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png"],
 "evidenceQuotes": [
  "main house is a 1.5 story wood-frame north-south oriented Queen Anne building constructed on a stone foundation",
  "steeply-pitched hipped roof with lower cross gables (with a dominant, decorated front-facing gable)",
  "pent roof enclosing the gables, a variety of wall textures (including patterned shingles)",
  "widow's walk is located on the northwest corner of the house, above the original front porch (now enclosed)",
  "single-story original front-porch component has a clipped northeast corner",
  "small fixed hexagonal window is located west of the entrance in the north wall",
  "front-gabled upper level of the north wall is a window opening, filled with a pair of windows, that extends into the gable and breaks the pent roof",
  "west wall of the primary component holds a single window on the first floor, a four-light fixed-sash half way up the wall, and a single window on the second floor",
  "one-story hipped-roof addition extends off the south side of the house",
  "south wall contains a large entry opening, filled with paired ten-light French doors, and three window openings, each filled with a single four-over-one light window",
  "east wall of the primary component contains two window openings; first floor a pair, second floor a single which extends into the pedimented gable",
  "property contains two dwellings, main house north, smaller back house at south end"],
 "gaps": ["TEXT-ONLY: no Photos PDF in .cache-nrhp-photos; no photo comparison possible, colors/proportions inferred from Section 7 only.",
  "FOOTPRINT: OSM outline north front component is only 4.2m wide (west) with east wall recessed 2m; text paired window east of entrance placed on recessed north wall. Clipped NE corner approximated.",
  "Rear house/garage (second contributing dwelling) not in matched footprint, not modeled.",
  "Eave/ridge, widow's-walk railing, stickwork simplified; spindlework porch/bay/flared walls are non-extant per text and omitted."]}

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # primary block x-4..4.2 y-2..6.1; front component y6.1..8.05 x-4..0.25
    # south addition y-7.2..-2
    B.box("trim", -4.05, 4.25, -2.05, 6.15, 0, 0.55)          # stone found.
    B.box("wall", -4, 4.2, -2, 6.1, 0.4, EAVE)                 # primary
    B.box("wall", -4, 0.25, 6.1, 8.05, 0.4, 3.1)               # enclosed porch
    B.box("trim", -4.05, 0.3, 6.05, 8.1, 0, 0.45)
    B.box("wall", -3.8, 4.28, -7.15, -2, 0.3, 3.0)             # south addition
    # shingle band 2nd story (patterned shingle form) as trim strip
    for a, b in [([-4,6.1],[4.2,6.1]),([4.2,6.1],[4.2,-2]),([-4,-2],[-4,6.1])]:
        B.strip(a, b, 3.05, 3.22, "trim", 0.06)
    # steep hip roof primary + cross gables N/E/W (lower)
    B.hip(-4, 4.2, -2, 6.1, EAVE, RIDGE, inset=2.6, over=0.35)
    B.gable(-1.9, 2.1, 3.4, 6.45, 5.1, 7.15, axis="y", over=0.25)   # front gable
    B.gable(-4.35, -1.2, 0.4, 3.6, 5.0, 6.7, axis="x", over=0.2)    # west gable
    B.gable(1.4, 4.55, 0.4, 3.6, 5.0, 6.7, axis="x", over=0.2)      # east gable
    # pent roofs at gable bases
    for a, b in [([-2.1,6.5],[2.3,6.5]),([-4.4,0.2],[-4.4,3.8]),([4.6,0.2],[4.6,3.8])]:
        B.strip(a, b, 4.92, 5.12, "roof", 0.12)
    # stickwork on front gable: verticals + diagonal braces
    nf = ([-1.9, 6.46], [2.1, 6.46])
    for t, top in ((0.18, 5.9), (0.5, 6.85), (0.82, 5.9)):
        B.poly(nf[0], nf[1], t, 0.09, [(-.5,5.15),(.5,5.15),(.5,top),(-.5,top)], "trim", 0.06)
    B.poly(nf[0], nf[1], 0.5, 3.4, [(-.5,5.55),(.5,5.55),(.5,5.68),(-.5,5.68)], "trim", 0.06)
    # widow's walk above enclosed porch NW: deck + railing posts/rails
    B.box("roof", -4.05, 0.3, 6.05, 8.1, 3.1, 3.28)
    for x in [i*0.55-3.95 for i in range(8)]:
        B.box("trim", x, x+0.07, 7.95, 8.02, 3.28, 4.05)
    for y in [6.3+i*0.55 for i in range(4)]:
        B.box("trim", -4.0, -3.93, y, y+0.07, 3.28, 4.05)
    B.box("trim", -4.05, 0.3, 7.93, 8.04, 3.98, 4.08)
    B.box("trim", -4.05, -3.94, 6.05, 8.1, 3.98, 4.08)
    # north front component: door, hex window west, pair east on recess
    front = ([-4, 8.05], [0.25, 8.05])
    B.door(front[0], front[1], 0.62, w=1.0, h0=0.45, h1=2.55, transom=False)
    B.steps(front[0], front[1], 0.62, w=1.6, top=0.45, n=3)
    B.disc(front[0], front[1], 0.22, 0.55, 2.0, "accent", 0.08, ring=True, seg=6)
    recess = ([0.25, 6.1], [4.2, 6.1])
    B.rect(recess[0], recess[1], 0.45, 1.5, 1.25, 2.65, mullions=2)
    # clipped NE: single window on diagonal approx face
    diag = ([0.25, 8.05], [0.25, 6.1])
    B.rect(diag[0], diag[1], 0.5, 0.85, 1.25, 2.65)
    # upper paired window breaking pent roof (front gable)
    B.rect(nf[0], nf[1], 0.5, 1.45, 3.7, 5.65, mullions=2)
    # west wall primary + porch component
    west = ([-4, -2], [-4, 6.1]); wp = ([-4, 6.1], [-4, 8.05])
    B.rect(wp[0], wp[1], 0.5, 0.9, 1.25, 2.65)
    B.rect(west[0], west[1], 0.78, 0.95, 1.25, 2.7)
    B.rect(west[0], west[1], 0.55, 0.8, 2.9, 3.7, mullions=2)   # 4-light stair
    wg = ([-4.36, 0.4], [-4.36, 3.6])
    B.rect(wg[0], wg[1], 0.5, 0.95, 3.7, 5.5)
    B.disc(wg[0], wg[1], 0.5, 0.42, 6.25, "accent", 0.08, seg=8)  # vent
    # east primary pair + single + vent
    east = ([4.2, 6.1], [4.2, -2])
    B.rect(east[0], east[1], 0.55, 1.5, 1.25, 2.7, mullions=2)
    eg = ([4.56, 3.6], [4.56, 0.4])
    B.rect(eg[0], eg[1], 0.5, 0.95, 3.7, 5.5)
    B.disc(eg[0], eg[1], 0.5, 0.42, 6.25, "accent", 0.08, seg=8)
    # south addition: hip roof, French doors + 3 windows south, east win
    B.hip(-3.8, 4.28, -7.15, -2, 3.0, 4.35, inset=1.7, over=0.3)
    south = ([4.28, -7.15], [-3.8, -7.15])
    B.door(south[0], south[1], 0.82, w=1.7, h0=0.3, h1=2.45, double=True, transom=False)
    for t in (0.18, 0.38, 0.58):
        B.rect(south[0], south[1], t, 0.9, 1.15, 2.5)
    ea = ([4.28, -2], [4.28, -7.15])
    B.rect(ea[0], ea[1], 0.5, 0.9, 1.15, 2.5)
    # west integral side porch: roof slab, turned supports, door
    B.box("roof", -4.75, -3.75, -5.6, -2.6, 2.75, 2.92)
    for y in (-5.45, -4.1, -2.75):
        B.column(-4.6, y, 0.3, 2.75, r=0.07)
    wa = ([-3.8, -7.15], [-3.8, -2])
    B.door(wa[0], wa[1], 0.62, w=0.95, h0=0.3, h1=2.4, transom=False)
    B.steps(wa[0], wa[1], 0.62, w=1.4, top=0.3, n=2)
    return B

def main():
    result = write_model(REF, "Crump--Howard House", GERS, build(),
        [0.62,0.66,0.60,1], [0.32,0.30,0.29,1], [0.18,0.22,0.26,1],
        EAVE, RIDGE, NOTE, texture="clapboard")
    out = {"ref": REF, "name": "Crump--Howard House", "manual": True,
     "method": "manual-bespoke-text-only", "script": f"pipeline/manual/{REF}.py",
     "model": f"public/models/montana/{REF}.gltf", "bytes": result["bytes"],
     "triangles": result["triangles"], "eaveHeightM": EAVE, "totalHeightM": RIDGE,
     "heightNote": NOTE, "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read)",
       "photosCache": None, "photoPagesViewed": [],
       "photoNote": "No Photos PDF in cache; text-only per task, no NPS fetch.",
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0",
       "gersId": GERS, "footprintMismatch": REVIEW["gaps"][1],
       "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "reviewRenders": REVIEW["renders"], "script": f"pipeline/manual/{REF}.py",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
