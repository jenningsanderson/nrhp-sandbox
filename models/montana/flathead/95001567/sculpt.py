#!/usr/bin/env python3
"""MANUAL bespoke: Fish Creek Bay Boathouse (95001567), Glacier NP.
Read Section 7 (.cache-nrhp-text/95001567.txt) + Photos PDF pp.1,3,5
(captions 2,4,6): p.1 view to SW = lakeside gable with enormous
side-hinged boat doors + shed-roofed north addition with boarded
window/louver, exposed rafter ends, metal roof; p.3 boat cradle
detail (not building); p.5 view to SE = rear gable, pedestrian door
offset, gable vent, boarded window in south wall, lapped siding.
Text: one-story wood frame perpendicular to shore, rectangular +
shed addition 3/4 length of north elevation, front-gable main roof,
shed roof from just under north eave, metal sheeting, exposed
dimensional-lumber rafter ends, metal vents both gables, boarded
windows 2 north / 3 south, rear pedestrian T&G door + boarded
addition rear door, boat doors beach-to-eave (each half 4 plywood
sheets), double doors centered in addition lakeside elevation.
Footprint: OSM polygon 20.9m long rotated -18deg (long axis ESE to
lake), ~10.7m wide. Local x=to lake (ESE), y=north side; rotate -18.
Main 20.8x6.4m, addition 2.6m wide front 3/4. Eave 4.4/ridge 7.2
from photo proportions (ML height 5.14 set aside, see REVIEW)."""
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
REF, GERS = "95001567", "cea477cf-0b47-4e84-a176-5d16dc55b6a1"
EAVE, TOTAL = 4.4, 7.2
NOTE = ("Manual model from nomination Section 7 + Photos pp.1,3,5; "
        "front-gable boathouse, enormous boat doors, north shed "
        "addition, metal roof; eave 4.4m/ridge 7.2m photo-inferred "
        "(Overture ML height 5.14m set aside).")
REVIEW = {"iterations": 2, "photoPagesViewed": [1, 3, 5], "captionPagesViewed": [2, 4, 6],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-rear.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "one-story wood-frame building oriented perpendicular to the lakeshore",
  "shed-roofed addition running 3/4 of the length of the north elevation",
  "Lapped horizontal siding covers all exterior walls",
  "front-gable roof covers the primary component; the shed-roof of the addition originates just under the eave of the north gable slope",
  "Metal sheeting covers all roof surfaces. Dimensional-lumber rafter ends are exposed. Both gable ends contain metal vents",
  "Boarded-over windows are symmetrically placed across both side elevations (two within the north elevation; three within the south elevation)",
  "rear elevation of the primary component are limited to a pedestrian door constructed of vertical tongue-and-groove planks",
  "enormous set of side-hinged boat doors (each half constructed of four sheets of plywood) dominates the lakeside elevation",
  "These doors extend from the beach to the widest point of the gable eave",
  "set of double doors is centered within the lakeside elevation of the addition"],
 "gaps": ["Heights photo-inferred; ML 5.14m is between eave and ridge and was set aside.",
  "Siding color weathered brown from B/W photos (no color stated); metal roof light gray per photo tone.",
  "Boat cradle/track (photo p.3) is site furniture, not modeled; beach slope not modeled (flat datum).",
  "Addition rear boarded door placed per text; rear addition wall unseen in photos."],
 "footprintMismatch": "Moderate: OSM polygon (20.9x~10.7m, -18deg) followed for overall length/width/rotation, but its stepped north edge widens the rear ~40% whereas text+photo put the shed addition along the front 3/4 of the north elevation reaching the lakeside double doors; addition sculpted per text/photo inside the polygon bbox. Boundary text (~40x40ft) is smaller than polygon length; polygon kept as Overture-rooted."}

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # concrete foundation + main block + north addition
    B.box("trim", -10.5, 10.5, -3.7, 2.9, 0, 0.35)
    B.box("wall", -10.4, 10.4, -3.6, 2.8, 0, EAVE)
    B.box("trim", -5.3, 10.5, 2.7, 5.5, 0, 0.3)
    B.box("wall", -5.2, 10.4, 2.8, 5.4, 0, 3.35)
    # front-gable main roof (ridge to lake), metal; shed roof addition
    B.gable(-10.4, 10.4, -3.6, 2.8, EAVE, TOTAL, axis="x", over=0.35, gable_mat="wall")
    B.roof_quad("roof", ([-5.5, 2.55], 4.15), ([10.7, 2.55], 4.15),
                ([10.7, 5.75], 3.2), ([-5.5, 5.75], 3.2))
    B.box("wall", -5.35, -5.05, 2.8, 5.4, 3.35, 4.0)  # addition rear end wall under shed
    # exposed rafter ends: south eave + addition shed eave
    for i in range(18):
        x = -10.0 + i * 1.18
        B.box("trim", x - 0.05, x + 0.05, -4.05, -3.55, EAVE - 0.18, EAVE - 0.04)
    for i in range(14):
        x = -5.0 + i * 1.18
        B.box("trim", x - 0.05, x + 0.05, 5.35, 5.85, 3.02, 3.16)
    # lakeside boat doors: two huge leaves, 4 plywood sheets each
    front = ([10.4, -3.6], [10.4, 2.8])
    B.poly(front[0], front[1], 0.5, 5.9, [(-.5, 0.05), (.5, 0.05), (.5, 4.45), (-.5, 4.45)], "trim", 0.06)
    for t in (0.27, 0.73):
        B.poly(front[0], front[1], t, 2.8, [(-.5, 0.12), (.5, 0.12), (.5, 4.38), (-.5, 4.38)], "accent", 0.09)
        for h in (1.18, 2.25, 3.32):  # plywood sheet seams
            B.poly(front[0], front[1], t, 2.8, [(-.5, h), (.5, h), (.5, h + 0.05), (-.5, h + 0.05)], "trim", 0.11)
    B.poly(front[0], front[1], 0.5, 0.09, [(-.5, 0.05), (.5, 0.05), (.5, 4.45), (-.5, 4.45)], "trim", 0.12)
    # gable metal vent, lakeside + rear
    for face in (front, ([-10.4, 2.8], [-10.4, -3.6])):
        B.rect(face[0], face[1], 0.5, 0.7, 5.55, 6.25, mat="accent", trim=True, mullions=2)
    # addition lakeside double doors
    add_front = ([10.4, 2.8], [10.4, 5.4])
    B.door(add_front[0], add_front[1], 0.5, w=1.9, h0=0.1, h1=2.9, double=True, transom=False)
    # south wall: 3 boarded windows
    south = ([10.4, -3.6], [-10.4, -3.6])
    for t in (0.22, 0.5, 0.8):
        B.rect(south[0], south[1], t, 0.95, 1.7, 3.1, mat="trim", trim=True, mullions=0)
    # north addition wall: 2 boarded windows + louver near front (photo p.1)
    north_add = ([-5.2, 5.4], [10.4, 5.4])
    for t in (0.3, 0.62):
        B.rect(north_add[0], north_add[1], t, 0.95, 1.6, 2.9, mat="trim", trim=True, mullions=0)
    B.rect(north_add[0], north_add[1], 0.9, 0.8, 1.7, 2.9, mat="accent", trim=True, mullions=0)
    for i in range(5):
        h = 1.85 + i * 0.2
        B.poly(north_add[0], north_add[1], 0.9, 0.8, [(-.5, h), (.5, h), (.5, h + 0.06), (-.5, h + 0.06)], "trim", 0.11)
    # exposed north main wall (rear of addition): one boarded window
    north_main = ([-10.4, 2.8], [-5.2, 2.8])
    B.rect(north_main[0], north_main[1], 0.5, 0.95, 1.7, 3.1, mat="trim", trim=True, mullions=0)
    # rear: pedestrian T&G door offset south (photo p.5), addition rear boarded door
    rear = ([-10.4, 2.8], [-10.4, -3.6])
    B.door(rear[0], rear[1], 0.68, w=0.95, h0=0.05, h1=2.25, transom=False)
    add_rear = ([-5.2, 5.4], [-5.2, 2.8])
    B.rect(add_rear[0], add_rear[1], 0.5, 1.0, 0.1, 2.2, mat="trim", trim=True, mullions=0)
    rotate(B, -18)
    return B

def rotate(B, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, y = v[i], -v[i+2]
                v[i] = x*c - y*s; v[i+2] = -(x*s + y*c)
def finish(name, B, wall, roof, accent, texture):
    result = write_model(REF, name, GERS, B, wall, roof, accent, EAVE, TOTAL, NOTE, texture=texture)
    model_path = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": name, "manual": True, "method": "manual-bespoke",
     "script": f"models/montana/flathead/95001567/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
     "bytes": model_path.stat().st_size, "triangles": result["triangles"],
     "eaveHeightM": EAVE, "totalHeightM": TOTAL, "iterations": REVIEW["iterations"],
     "gaps": REVIEW["gaps"], "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "footprintMismatch": REVIEW["footprintMismatch"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt", "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"], "captionPagesViewed": REVIEW["captionPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0", "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"models/montana/flathead/95001567/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish("Fish Creek Bay Boathouse", build(), [0.45,0.36,0.27,1], [0.72,0.74,0.75,1], [0.38,0.30,0.22,1], "clapboard")
