#!/usr/bin/env python3
"""MANUAL bespoke: First Presbyterian Church and Manse, Forsyth (90000089).
Section 7 + Photos PDF pp.1,3 viewed (captions 2,4; both looking SW).
Church 1920: large single-level, Prairie form + Gothic detailing, yellow
brick, concrete foundation, asphalt gable roof, axis N-S (grid), tall
gabled clerestory flanked lower aisles buttressed walls + multiple small
cross-gables (3 each side), north buttressed pavilion deeply-inset
Gothic arch double doors + large stained-glass window, stone medallions,
two-run concrete steps, rectangular windows gently-arched brick openings,
south windowless bricked-in Gothic arch + smaller bricked areas, clerestory
stained glass, 1/1 double-hung horizontal groups of 3, concrete sills,
south end brick chimney.
Manse 1910: two-story wood frame, low pyramidal hip roof green wood
shingles, clapboard painted yellow white trim, wide eaves exposed rafters,
concrete foundation, central + east end brick chimneys, symmetrical north
facade screened hip-roofed full-width porch solid balustrade, centered
hip dormer 2 eight-light horizontal windows shingled sides, large lower
pane + small fixed ten-pane street windows, 1/1 elsewhere symmetrical,
single-story gable rear addition full width.
FOOTPRINT: Overture polygon is a merged blob spanning church+manse
(29x31m, 8 pts); both buildings sculpted as separate masses inside its
extent, local front=+y rotated -58deg so fronts face NE (grid north,
photo looking SW). Church eave(clerestory) 8.55 ML kept, ridge/front
peak 11.9, cross finial total 12.3."""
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
from manual_lib import Builder, footprint, write_model, ROOT, P
REF, GERS = "90000089", "4eca5637-8133-46dd-9259-db183c9e2db5"
EAVE, TOTAL = 8.55, 12.3
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3; yellow-brick "
        "church clerestory/cross-gable aisles/Gothic pavilion + yellow "
        "clapboard manse pyramidal hip/screened porch; merged Overture "
        "footprint split into two masses; clerestory eave 8.55m (ML), "
        "peak 11.9m/finial 12.3m inferred.")
REVIEW = {"iterations": 2, "photoPagesViewed": [1,3], "captionPagesViewed": [2,4],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-east.png"],
 "evidenceQuotes": [
  "large, single-level traditional church structure displaying a form indicative of Prairie School design, although traditional Gothic detailing is present",
  "largely constructed of yellow brick, with a concrete foundation and asphalt-shingled gable roof",
  "tall, gabled clerestory of the nave is flanked by lower aisle areas displaying buttressed walls and multiple, small cross-gables (three on each side)",
  "primary entrance area (north) features a buttressed pavilion wall with a prominent, deeply-inset Gothic arch housing the double entry doors and a large, stained-glass window",
  "features prominent stone medallions and detail areas. A two-run series of concrete steps leads to the entry",
  "currently windowless south facade features a very large bricked-in Gothic arch window area",
  "window sets high in the clerestory feature stained glass",
  "two-story residence, woodframed with a low-pitched pyramidal hip roof",
  "screened, hip-roofed front porch with a solid balustrade (historic) running the width of the building",
  "centered, hip-roofed dormer with two eight-light windows placed horizontally",
  "building is painted yellow, with white trim"],
 "gaps": ["FOOTPRINT: Overture polygon merges church+manse into one 29x31m blob; separate masses placed inside its extent, gap/relative offset estimated from photos+text (manse west of church, both facing Cedar St).",
  "Church/manse share wall+roof materials in glTF writer: yellow brick texture also on manse clapboard (color correct, siding texture simplified); roof dark green-grey compromise asphalt/green shingles.",
  "West aisle + rear elevations inferred from east aisle photo + text (3 cross-gables each side, bricked south arch).",
  "Manse rear addition + east chimney from text; photo p.3 shows front/east only.",
  "Heights: ML 8.55m kept as clerestory eave; peaks inferred from photo proportions."]}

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
    # ---------- CHURCH (east, x0..14, front y=7.6, rear y=-11) ----------
    B.box("trim", -0.2, 14.2, -11.2, 7.8, 0, 0.85)          # concrete foundation
    B.box("wall", 0, 14, -11, 5.2, 0.7, 5.2)                # aisle block
    B.box("wall", 3.6, 10.4, -10.6, 5.2, 5.2, EAVE)         # clerestory nave
    B.gable(3.6, 10.4, -10.6, 5.2, EAVE, 11.55, axis="y", over=0.35)
    # aisle shed roofs clerestory->aisle eave
    B.roof_quad("roof", ([14.35,-11.2],5.25), ([14.35,5.4],5.25),
                ([10.55,5.4],7.7), ([10.55,-11.2],7.7))
    B.roof_quad("roof", ([-0.35,5.4],5.25), ([-0.35,-11.2],5.25),
                ([3.45,-11.2],7.7), ([3.45,5.4],7.7))
    # cross-gables 3 each side + buttresses + grouped aisle windows
    for side, (xa, xb) in enumerate(((14, 14), (0, 0))):
        face = ([xa,-11],[xa,5.2]) if side == 0 else ([xa,5.2],[xa,-11])
        for yy in (-8.2, -3.4, 1.4):
            t = (yy+11)/16.2 if side == 0 else (5.2-yy)/16.2
            # cross-gable: small gabled projection through aisle roof
            gx0, gx1 = (11.2, 14.45) if side == 0 else (-0.45, 2.8)
            B.box("wall", gx0, gx1, yy-1.55, yy+1.55, 4.6, 6.15)
            B.gable(gx0, gx1, yy-1.55, yy+1.55, 6.15, 7.55, axis="x", over=0.22)
            B.rect(face[0], face[1], t, 2.5, 1.9, 4.35, mullions=2)
            B.gothic(face[0], face[1], t, 0.85, 4.85, 6.55)
        for yy in (-10.4,-5.8,-1.0,3.8):
            bx0, bx1 = (14, 14.65) if side == 0 else (-0.65, 0)
            B.box("wall", bx0, bx1, yy-0.42, yy+0.42, 0.7, 4.9)
            B.box("trim", bx0-0.06, bx1+0.06, yy-0.5, yy+0.5, 4.9, 5.18)
        # clerestory stained-glass groups
        cface = ([10.4,-10.6],[10.4,5.2]) if side == 0 else ([3.6,5.2],[3.6,-10.6])
        for yy in (-8.2,-3.4,1.4):
            t = (yy+10.6)/15.8 if side == 0 else (5.2-yy)/15.8
            B.rect(cface[0], cface[1], t, 2.3, 6.7, 8.25, mullions=2)
    # front pavilion: buttressed, gabled, great Gothic window + entry
    B.box("wall", 2.9, 11.1, 5.2, 7.6, 0.7, 9.9)
    B.gable(2.9, 11.1, 5.2, 7.6, 9.9, 11.9, axis="y", over=0.3)
    for cx in (2.9, 11.1):  # corner buttress turrets w/ stone caps
        B.g.cylinder("wall", [cx, 0.7, -7.6], 0.78, 8.6, segments=8)
        B.g.cylinder("trim", [cx, 9.3, -7.6], 0.92, 0.32, segments=8)
        B.g.cone("roof", [cx, 9.62, -7.6], 0.95, 0.85, segments=8)
    front = ([2.9,7.6],[11.1,7.6])
    B.gothic(front[0], front[1], 0.5, 3.3, 4.35, 9.35)     # stained glass
    B.poly(front[0], front[1], 0.5, 0.1, [(-.5,4.35),(.5,4.35),(.5,8.6),(-.5,8.6)], "trim", 0.11)
    B.gothic(front[0], front[1], 0.5, 2.05, 1.25, 3.95)    # inset entry arch
    B.poly(front[0], front[1], 0.5, 0.09, [(-.5,1.25),(.5,1.25),(.5,3.5),(-.5,3.5)], "trim", 0.11)
    for t in (0.14, 0.86):  # stone medallions / detail panels
        B.disc(front[0], front[1], t, 0.95, 7.6, "trim", 0.1, ring=True)
        B.rect(front[0], front[1], t, 0.85, 4.6, 6.3, mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], t, 0.85, 2.0, 3.6)
    B.strip(front[0], front[1], 4.05, 4.3, "trim", 0.1)
    B.steps(front[0], front[1], 0.5, w=3.6, top=1.25, n=6)
    B.box("accent", 6.94, 7.06, 6.34, 6.46, 11.9, TOTAL)   # cross finial stem
    B.box("accent", 6.72, 7.28, 6.37, 6.43, 12.02, 12.13)
    # aisle front returns beside pavilion
    for face in [([0,5.2],[2.9,5.2]), ([11.1,5.2],[14,5.2])]:
        B.arch(face[0], face[1], 0.5, 1.5, 1.9, 4.3)
    # south rear: bricked-in Gothic arch + smaller bricked areas, chimney
    rear = ([14,-11],[0,-11])
    B.gothic(rear[0], rear[1], 0.5, 3.4, 2.2, 8.6, mat="wall")
    for t in (0.18, 0.82):
        B.arch(rear[0], rear[1], t, 1.3, 2.0, 4.2, mat="wall")
    B.chimney(7, -11.35, 5.5, 10.6, w=1.05)
    # ---------- MANSE (west, x-15.5..-4.5, front y=5, porch to 7.3) ----------
    B.box("trim", -15.7, -4.3, -6.2, 5.2, 0, 0.75)
    B.box("wall", -15.5, -4.5, -6, 5, 0.6, 6.35)
    B.hip(-15.5, -4.5, -6, 5, 6.35, 9.05, 3.4, over=0.72)  # pyramidal hip, wide eaves
    # rear 1-story gable addition full width
    B.box("wall", -15.5, -4.5, -9.2, -6, 0.5, 3.15)
    B.gable(-15.5, -4.5, -9.2, -6, 3.15, 4.55, axis="x", over=0.35)
    # screened full-width front porch, solid balustrade, hip roof
    B.box("wall", -15.5, -4.5, 5, 7.3, 0.55, 1.35)
    B.box("accent", -15.35, -4.65, 7.05, 7.3, 1.35, 2.95)  # screening
    for cx in (-15.3,-12.6,-9.9,-7.2,-4.7):
        B.column(cx, 7.18, 1.35, 3.05, r=0.1, square=True)
    B.hip(-15.7, -4.3, 4.85, 7.5, 3.0, 3.75, 1.15, over=0.18)
    mfront = ([-15.5,5],[-4.5,5])
    B.door(mfront[0], mfront[1], 0.86, w=1.05, h0=0.8, h1=3.0, transom=False)
    for t in (0.18, 0.42, 0.64):
        B.rect(mfront[0], mfront[1], t, 1.55, 1.25, 3.05, mullions=1)
    for t in (0.2, 0.5, 0.8):  # upper front windows
        B.rect(mfront[0], mfront[1], t, 1.25, 4.15, 5.95, mullions=1)
    B.steps([ -15.5,7.3],[-4.5,7.3], 0.86, w=2.0, top=0.8, n=3)
    # centered hip dormer, 2 horizontal eight-light windows
    B.box("wall", -11.9, -8.1, 3.4, 5.75, 6.15, 7.6)
    B.hip(-11.9, -8.1, 3.4, 5.75, 7.6, 8.5, 0.95, over=0.28)
    dface = ([-11.9,5.75],[-8.1,5.75])
    B.rect(dface[0], dface[1], 0.28, 1.35, 6.55, 7.35, mullions=3)
    B.rect(dface[0], dface[1], 0.72, 1.35, 6.55, 7.35, mullions=3)
    # sides symmetrical 1/1 windows
    for face in [([-4.5,5],[-4.5,-6]), ([-15.5,-6],[-15.5,5])]:
        for t in (0.25, 0.55, 0.85):
            B.rect(face[0], face[1], t, 1.05, 1.55, 3.35)
            B.rect(face[0], face[1], t, 1.05, 4.15, 5.95)
    rear_m = ([-4.5,-9.2],[-15.5,-9.2])
    for t in (0.25, 0.5, 0.75):
        B.rect(rear_m[0], rear_m[1], t, 1.1, 1.4, 2.9)
    B.chimney(-10, -0.5, 8.2, 10.15, w=0.95)   # central
    B.chimney(-4.75, -1.5, 6.0, 9.75, w=0.95)  # east end
    rotate(B, -58)
    return B

def main():
    result = write_model(REF, "First Presbyterian Church and Manse", GERS, build(),
        [0.86,0.69,0.41,1], [0.29,0.34,0.29,1], [0.20,0.24,0.30,1],
        EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "First Presbyterian Church and Manse", "manual": True,
     "method": "manual-bespoke", "script": f"models/montana/rosebud/90000089/sculpt.py",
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
       "scriptPath": f"models/montana/rosebud/90000089/sculpt.py",
       "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."},
     "footprintMismatch": "Overture polygon merges church+manse into one blob; sculpted as two separate masses inside its extent (manse west, church east), relative placement estimated."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
