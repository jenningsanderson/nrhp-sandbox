#!/usr/bin/env python3
"""MANUAL bespoke: Foust, Perry, House (91000740), Stevensville.
Read Section 7 + Photos PDF p.1 (caption p.2, east elevation):
white clapboard pyramidal-hip cottage, full-width front (east)
porch with chamfered posts + spindle frieze + railing, window-door
front under porch, north wing projecting east with tall window,
side window, central brick chimney, small rear addition right.
Text: single-story low hip/pyramidal cottage 1902, irregular plan,
full-width front porch east to Mission St, composition shingles,
clapboard, rubble stone foundation, central brick chimney, north
wing original, rear additions later (enclosed glass porch between
core and rear-most gable addition, hipped west addition), 2/2 wood
double-hung, cottage window stained-glass upper panel east, molded
architraves/entablatures, wide water table, corner boards, frieze
under boxed cornice, main door wood single light.
Footprint OSM 10.0x7.5m axis-aligned: main rect + east protrusion
(porch south part + north wing east face aligned x=5.2, SE notch).
Local x=east(front), y=north, no rotation. Eave 3.2/ridge 5.4/
chimney 6.2 (ML eave 2.94/total 6.05 broadly kept)."""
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
REF, GERS = "91000740", "4180d7b2-b5b8-4d4d-9154-798db10104c9"
EAVE, TOTAL = 3.2, 6.2
NOTE = ("Manual model from nomination Section 7 + Photo p.1 (east); "
        "pyramidal-hip clapboard cottage, east porch spindle frieze, "
        "north wing, rear additions, central brick chimney; eave "
        "3.2m/ridge 5.4m/chimney 6.2m (ML 2.94/6.05 broadly kept).")
REVIEW = {"iterations": 2, "photoPagesViewed": [1], "captionPagesViewed": [2],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-south.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "single-story, low hip-roofed cottage with a rather irregular foot print",
  "full width front porch with chamfered support posts and a spindle frieze spans the primary elevation, which faces east toward Mission Street",
  "roof is covered with composition shingles and the house is sided with clapboard",
  "rubble stone foundation and has a central brick chimney",
  "wing to the north of the house is part of the original design",
  "windows throughout the house are wooden 2-over-2 double-hung sash",
  "cottage window with a stained glass upper panel located on the east (primary) elevation",
  "wide wooden water table, corner boards and a wooden frieze beneath the boxed cornice",
  "main entrance door is wooden with a single light",
  "hipped-roof addition that protrudes to the west"],
 "gaps": ["Only east elevation photographed; west/rear fenestration inferred from text (rear 1/1 windows, enclosed glass porch, gable rear addition).",
  "Stained-glass panel shown as dark glazed upper sash; no color/pattern sourced.",
  "Match confidence low/provisional in manifest; footprint form fits text/photo but join should be re-checked by coordinator."],
 "footprintMismatch": "Minor: OSM polygon (10.0x7.5m, east protrusion with SE notch) followed; east protrusion interpreted as porch (south) + north-wing east face (north) aligned at x=5.2 per photo, so porch is full width of core front but narrower than whole house width. Provisional/low-confidence join in manifest."}

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # stone foundation / water table
    B.box("trim", -4.9, 3.5, -3.85, 2.65, 0, 0.45)
    B.box("trim", -0.1, 5.3, 1.1, 3.75, 0, 0.45)
    # core (pyramidal), north wing, rear additions
    B.box("wall", -2.2, 3.4, -3.7, 1.2, 0.3, EAVE)
    B.box("wall", 0.0, 5.2, 1.2, 3.65, 0.3, 3.1)       # north wing
    B.box("wall", -4.8, -2.2, -2.9, 0.6, 0.3, 2.9)     # rear gable addition (west)
    B.box("wall", -4.8, -2.2, 0.6, 2.6, 0.3, 2.75)     # enclosed rear porch / hipped addition
    # roofs: pyramidal hip core, lower hip north wing, rear gable + hip
    B.hip(-2.2, 3.4, -3.7, 1.2, EAVE, 5.4, inset=2.55, over=0.32)
    B.hip(0.0, 5.2, 1.2, 3.65, 3.1, 4.55, inset=1.55, over=0.3)
    B.gable(-4.8, -2.2, -2.9, 0.6, 2.9, 4.55, axis="x", over=0.28)
    B.hip(-4.8, -2.2, 0.6, 2.6, 2.75, 3.9, inset=1.15, over=0.25)
    # boxed cornice / frieze strips on core + north wing
    for (a, b) in [([3.4, -3.7], [3.4, 1.2]), ([-2.2, -3.7], [3.4, -3.7]),
                   ([5.2, 1.2], [5.2, 3.65]), ([0.0, 3.65], [5.2, 3.65])]:
        B.strip(a, b, 2.92, 3.2, "trim", 0.09)
        B.strip(a, b, 0.42, 0.62, "trim", 0.07)  # water table
    # central brick chimney through pyramid apex area
    B.chimney(0.7, -1.1, 4.6, TOTAL, w=0.62, mat="roof")
    # east porch: deck, chamfered posts, spindle frieze, railing, low hip roof
    B.box("trim", 3.4, 5.25, -2.45, 1.25, 0, 0.42)
    B.hip(3.3, 5.3, -2.55, 1.35, 2.78, 3.35, inset=0.95, over=0.18)
    for y in (-2.3, -1.1, 0.1, 1.1):
        B.column(5.08, y, 0.42, 2.78, r=0.075, square=True)
    B.box("trim", 4.98, 5.18, -2.45, 1.25, 2.42, 2.58)  # frieze beam
    for i in range(22):  # spindles
        y = -2.35 + i * 0.165
        B.box("trim", 5.03, 5.13, y, y + 0.045, 2.58, 2.78)
    B.box("trim", 5.0, 5.16, -2.45, -0.15, 0.95, 1.05)  # railing (gap at door steps)
    B.box("trim", 5.0, 5.16, 0.75, 1.25, 0.95, 1.05)
    for i in range(12):
        y = -2.35 + i * 0.2
        if -0.2 < y < 0.8: continue
        B.box("trim", 5.03, 5.13, y, y + 0.04, 0.42, 0.95)
    # front wall under porch: cottage window (stained upper) + main door
    front = ([3.4, -3.7], [3.4, 1.2])
    B.rect(front[0], front[1], 0.3, 1.05, 1.05, 2.55, mullions=1)
    B.poly(front[0], front[1], 0.3, 1.05, [(-.5, 2.18), (.5, 2.18), (.5, 2.55), (-.5, 2.55)], "roof", 0.1)
    B.door(front[0], front[1], 0.68, w=0.98, h0=0.42, h1=2.5, transom=False)
    B.steps(front[0], front[1], 0.68, w=1.3, top=0.42, n=3)
    # north wing east + north windows; core south windows
    nwing_e = ([5.2, 1.2], [5.2, 3.65])
    B.rect(nwing_e[0], nwing_e[1], 0.5, 0.8, 1.05, 2.65, mullions=1)
    north = ([5.2, 3.65], [0.0, 3.65])
    for t in (0.3, 0.68):
        B.rect(north[0], north[1], t, 0.9, 1.15, 2.55, mullions=1)
    south = ([3.4, -3.7], [-2.2, -3.7])
    for t in (0.28, 0.62):
        B.rect(south[0], south[1], t, 0.9, 1.15, 2.55, mullions=1)
    # rear additions: smaller 1/1 windows, enclosed glass porch band
    rear = ([-4.8, 0.6], [-4.8, -2.9])
    for t in (0.3, 0.7):
        B.rect(rear[0], rear[1], t, 0.75, 1.2, 2.35, mullions=0)
    glass = ([-4.8, 2.6], [-4.8, 0.6])
    B.rect(glass[0], glass[1], 0.5, 1.5, 1.0, 2.4, mullions=2)
    rear_south = ([-2.2, -2.9], [-4.8, -2.9])
    B.rect(rear_south[0], rear_south[1], 0.5, 0.75, 1.2, 2.35, mullions=0)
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
     "script": f"models/montana/ravalli/91000740/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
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
       "scriptPath": f"models/montana/ravalli/91000740/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish("Foust, Perry, House", build(), [0.92,0.90,0.85,1], [0.32,0.30,0.29,1], [0.20,0.24,0.30,1], "clapboard")
