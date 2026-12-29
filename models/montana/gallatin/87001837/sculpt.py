#!/usr/bin/env python3
"""MANUAL bespoke model: Story Motor Company (87001837), 202 W. Main,
Bozeman. Hand-built from nomination/inventory text + Photos PDF p.1
(202 West Main looking SW, Apr 1987; p.2 caption). NOT the generic
generator. Overture footprint 10057456 roots it: ~25.4x20.7 m rectangle,
north edge = Main St front, east edge = side street.

Evidence: c.1900 Story Iron Works, remodeled c.1925 by Fred Willson to
Mission Revival automobile showroom/parts store/garage; large one-story
building (significance) / large rectangular brick building occupying
eastern third of block, extends back from Main nearly full block length.
Central portion of eastern elevation full two stories, nine-over-nine
wood double-hung windows; open garage with steel truss roof between
front portion and two-story section (pre-1927). Present four-bay facade:
decorative stepped parapet, four arched window openings, metal fixed
commercial glazing with vertical 8-light arched transoms, entrance raw
aluminum door in third bay from east, facade covered with stucco.
Behind showroom/parts room: open garage, three large overhead aluminum
garage doors on both east and west elevations; next section back
two-story brick c.1900; rear brick section double overhead wooden garage
doors + two small fixed windows. Easternmost bay was auto parts store
(1927). Photo: stucco 4-bay arched front at east end with raised stepped
parapet centre, tall vertical Firestone sign at corner, long lower wing
extending west along Main with garage doors/small windows, flat roofs.
Heights: Overture 11.3 m rejected for building (taller than 2-story
section; may include sign/modern bank massing); showroom parapet 5.6 m,
stepped centre 6.6, two-story section 7.4, sign blade 9.8 inferred.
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
from manual_lib import Builder, footprint, write_model, ROOT, P

REF, GERS = "87001837", "10057456-121e-44f0-9142-85dc0c2556eb"
EAVE, TOTAL = 5.6, 9.8
NOTE = ("Manual model from nomination text + photo p.1 looking SW; "
        "Overture footprint 25.4x20.7m roots front portion only (text: "
        "extends back nearly full block - rear sections compressed "
        "within footprint depth, flagged), Overture height 11.3m "
        "rejected, showroom parapet 5.6m/stepped centre 6.6m/two-story "
        "section 7.4m/sign 9.8m inferred from photo.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2],
 "photoPagesZoomed": [1],
 "renders": ["public/data/nrhp-enrich/manual-review/87001837-render1.png",
             "public/data/nrhp-enrich/manual-review/87001837-render2.png",
             "public/data/nrhp-enrich/manual-review/87001837-render2-east.png"],
 "evidenceQuotes": [
  "This large, one-story building is an excellent example of early 20th century automobile showroom architecture",
  "remodeled with the present shaped parapet, segmented arched showroom windows and stucco walls by 1927",
  "large rectangular brick building that occupies the eastern third of the block",
  "The central portion of the eastern elevation is a full two stories in height and features nine-over-nine, wood frame, double hung windows",
  "an open garage with a steel truss roof was built between the original front portion of the building and this two-story section prior to 1927",
  "The present four-bay facade features a decorative stepped parapet and four arched window openings",
  "The windows are composed of metal, fixed commercial glazing with vertical 8light, arched transoms above",
  "The entrance is a raw aluminum door set in the third bay from the east. The facade is covered with stucco",
  "The building extends back from Main street nearly the full length of the block",
  "Three large overhead aluminum garage doors on both the east and west elevations provide through access to the garage",
  "The next section back is the two-story brick portion that likely dates to ca.1900",
  "The rear portion of the building is also of brick and features double overhead wooden garage doors and two small fixed windows"],
 "gaps": [
  "MISMATCH FLAGGED: footprint 25.4x20.7m / 528m2 / height 11.3m, named 'First Interstate Bank' in Overture, NRHP point 49.1m from footprint (address inside). Text building extends back nearly a full block: footprint appears to cover only the front portion (or merged modern massing). Historic sections (showroom, garage, 2-story, rear) compressed into footprint depth; proportions south of showroom are inferred, not surveyed.",
  "Text 'large, one-story' vs 'central portion full two stories': modeled as photographed - one tall showroom story front, two-story section behind/east. Photo-synthesis story disagreement resolved that way.",
  "Single wall material: stucco cream used throughout; brick rear/2-story sections recorded here, not color-split. West wing fenestration from single distant photo, counts inferred.",
  "Vertical sign blade modeled from 1987 photo (Firestone) as recognition feature, lettering not modeled; Overture 11.3m height rejected for building mass."]}

# plan: x east, y north (Main St). Footprint x[-12.7,12.7] y[-10.4,10.4]
def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # --- massing sections front (north) to rear (south)
    B.box("wall", 0.0, 12.7, 2.0, 10.4, 0, 5.6)       # showroom/parts (east front)
    B.box("wall", -12.7, 0.0, 4.2, 10.4, 0, 4.55)     # west wing along Main
    B.box("wall", -12.7, 12.7, -4.2, 4.2, 0, 4.95)    # open garage middle
    B.box("wall", 2.0, 12.7, -10.4, -4.2, 0, 7.4)     # two-story brick (SE)
    B.box("wall", -12.7, 2.0, -10.4, -4.2, 0, 4.8)    # rear brick (SW)
    # flat roofs
    for x0, x1, y0, y1, h in [(0, 12.7, 2.0, 10.4, 5.6), (-12.7, 0, 4.2, 10.4, 4.55),
                              (-12.7, 12.7, -4.2, 4.2, 4.95),
                              (2.0, 12.7, -10.4, -4.2, 7.4),
                              (-12.7, 2.0, -10.4, -4.2, 4.8)]:
        B.box("roof", x0 - .12, x1 + .12, y0 - .12, y1 + .12, h - .16, h + .04)
    # dark base band on street facades
    B.strip([-12.7, 10.4], [12.7, 10.4], 0, 0.55, "accent", 0.08)
    B.strip([12.7, 10.4], [12.7, -10.4], 0, 0.55, "accent", 0.08)

    # --- four-bay stucco front (north, east portion): arched glazing
    front = ([0.0, 10.4], [12.7, 10.4])
    bay_t = [0.135, 0.385, 0.635, 0.885]   # west -> east
    for i, t in enumerate(bay_t):
        B.arch(front[0], front[1], t, 2.35, 0.55, 4.55)
        # vertical 8-light arched transom mullions
        for dt in (-0.055, 0.0, 0.055):
            B.poly(front[0], front[1], t + dt, 0.07,
                   [(-.5, 3.55), (.5, 3.55), (.5, 4.45), (-.5, 4.45)],
                   "trim", 0.095)
        B.poly(front[0], front[1], t, 2.35,
               [(-.5, 3.5), (.5, 3.5), (.5, 3.62), (-.5, 3.62)], "trim", 0.095)
    # entrance: third bay from east = bay_t[1]; aluminum door inset in arch
    B.door(front[0], front[1], bay_t[1], w=1.15, h0=0.55, h1=2.75,
           transom=False)
    # stepped Mission parapet: raised centre, steps down to corners
    for x0, x1, h in [(0.0, 2.2, 5.95), (2.2, 4.4, 6.3), (4.4, 8.3, 6.65),
                      (8.3, 10.5, 6.3), (10.5, 12.7, 5.95)]:
        B.box("wall", x0, x1, 10.05, 10.52, 5.6, h)
        B.box("trim", x0 - .05, x1 + .05, 10.0, 10.57, h - .14, h)
    # east return of showroom: 2 arched windows (photo corner)
    east_front = ([12.7, 10.4], [12.7, 2.0])
    for t in (0.28, 0.68):
        B.arch(east_front[0], east_front[1], t, 1.7, 0.9, 4.3)
    # vertical sign blade at NE corner (1987 photo)
    B.box("accent", 11.85, 12.6, 9.92, 10.14, 5.4, TOTAL)
    B.box("trim", 11.78, 12.67, 9.88, 10.18, TOTAL - .35, TOTAL)

    # --- west wing along Main: garage doors + small arched windows
    wing = ([-12.7, 10.4], [0.0, 10.4])
    for t in (0.16, 0.44, 0.72):
        B.rect(wing[0], wing[1], t, 2.5, 0.35, 3.35, "accent", mullions=3)
        B.poly(wing[0], wing[1], t, 2.5,
               [(-.5, 2.55), (.5, 2.55), (.5, 2.68), (-.5, 2.68)], "trim", 0.095)
    for t in (0.30, 0.58, 0.88):
        B.arch(wing[0], wing[1], t, 0.85, 1.5, 3.6)
    B.strip(wing[0], wing[1], 4.3, 4.55, "trim", 0.1)

    # --- garage section: 3 overhead doors east + west elevations
    for a, b in [([12.7, 2.0], [12.7, -4.2]), ([-12.7, -4.2], [-12.7, 4.2])]:
        for t in (0.2, 0.5, 0.8):
            B.rect(a, b, t, 1.5, 0.3, 3.6, "accent", mullions=2)

    # --- two-story brick section: 9/9 windows east + north faces
    east2 = ([12.7, -4.2], [12.7, -10.4])
    for t in (0.28, 0.62):
        for h0, h1 in [(1.3, 3.1), (4.6, 6.5)]:
            B.rect(east2[0], east2[1], t, 1.15, h0, h1, "accent", mullions=2)
    north2 = ([2.0, -4.2], [12.7, -4.2])   # faces over garage roof
    for t in (0.25, 0.55, 0.85):
        B.rect(north2[0], north2[1], t, 1.15, 5.15, 6.9, "accent", mullions=2)
    B.strip(east2[0], east2[1], 7.05, 7.4, "trim", 0.1)

    # --- rear (south): double overhead wooden doors + 2 small windows
    rear = ([2.0, -10.4], [-12.7, -10.4])
    for t in (0.32, 0.62):
        B.rect(rear[0], rear[1], t, 2.7, 0.3, 3.5, "accent", mullions=1)
    for t in (0.12, 0.85):
        B.rect(rear[0], rear[1], t, 0.85, 2.2, 3.4, "accent", mullions=0)
    # west elevation small windows (inferred)
    west = ([-12.7, 4.2], [-12.7, 10.4])
    B.arch(west[0], west[1], 0.5, 0.9, 1.6, 3.5)
    return B

def main():
    result = write_model(REF, "Story Motor Company", GERS, build(),
                         [0.87, 0.81, 0.70, 1], [0.38, 0.36, 0.34, 1],
                         [0.16, 0.18, 0.20, 1], EAVE, TOTAL, NOTE,
                         texture="stucco")
    out = {"ref": REF, "name": "Story Motor Company", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/gallatin/87001837/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": TOTAL, "heightNote": NOTE,
           "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "photosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch this session)",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "photoPagesZoomed": REVIEW["photoPagesZoomed"],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/gallatin/87001837/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
