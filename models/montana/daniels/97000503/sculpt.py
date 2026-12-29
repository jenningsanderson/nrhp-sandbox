#!/usr/bin/env python3
"""MANUAL bespoke model: Mansfield A. Daniels House (97000503), Scobey.
Built by hand from nomination Section 7 + Photos PDF pp.1,3,5,7,9
(viewed; captions even pp.), NOT the generic generator. Text: 2.5-story
Craftsman frame, square main block cross-gabled roof, projecting rear
(west) wing 1.5 stories, narrow lap siding, wooden shingling in front
gable, wood-shingle roof (asphalt in materials list), coursed stone
foundation, east facade symmetrical: central entrance, second-floor
door to balcony above, first-floor porch hipped roof, pedimented
balcony roof echoing main gable, shingled upper gable framing recessed
small multi-light window, large fixed front windows w/ leaded diamond
transoms 2nd story, battered square porch columns w/ bases/caps,
turned-spindle balcony railing, sidelights at front door; north/south
main block: widely spaced fixed transomed 1st-floor windows, pair of
1-over-1 under 2nd-floor (cross) gable, daylight basement windows;
rear wing shed porch full south side (enclosed, historic columns/
entablature remain), small pedimented gabled dormer w/ pair of windows
above porch; west rear entrance NW corner, upper gable window.
Photos: p.5 east front (steep dark-shingled front gable, small window
near peak, balcony centre w/ low pediment roof + railing, windows
flanking, full-width porch hip roof on 4 battered columns, central
door); p.1 north side (cross gable dark-shingled w/ pair windows, one
window below, rear wing lower gable right, brick chimney at ridge,
porch left edge); p.3 west rear (big dark gable, tall centre window,
1-story side extensions, door left, covered window right); p.7 south
side (main block right w/ balcony, rear wing left w/ dormer, enclosed
shed porch, chimney). Footprint (Microsoft ML only, no OSM) is a
rotated NE-SW rectangle ~23.5x10 m: east front = NE short end, rear
wing SW; text cardinal directions are approximate for this rotation.
ML height 4.31 m rejected (2.5 stories). Eave 6.1 / main ridge 9.7 /
chimney 10.6 m inferred from photo proportions.
Local: u=SW rear(-) to NE front(+), v=NW(-) to SE(+).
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

REF, GERS = "97000503", "9e5f2a06-0c8b-49ba-9e7f-0635b1a2bcd5"
EAVE, RIDGE, TOTAL = 6.1, 9.7, 10.6
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5,7; "
        "ML footprint rotated NE-SW ~23.5x10m (front NE end), ML height "
        "4.31m rejected for 2.5 stories, eave 6.1m/ridge 9.7m/chimney "
        "10.6m inferred from photo proportions.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
 "photoPagesZoomed": [1, 3, 5, 7],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-south.png"],
 "evidenceQuotes": [
  "Daniels Residence is a 2.5 story Craftsman style home of frame construction",
  "square main block with a cross gabled roof, and a projecting rear wing",
  "clad with narrow gauge lap siding; wooden shingling trimmed the front gable",
  "stands on a coursed stone foundation",
  "On the east elevation, the symmetrical design of the facade is dominated by the rooflines of projecting porches and the main gable",
  "main entrance is placed centrally on the first floor, directly above it a second floor doorway opens onto a balcony",
  "angles of the first floor porch's hipped roof, and the pedimented balcony roof echo that of the main gable",
  "shingled upper gable rounded in to frame a recessed, small, multi-light window",
  "porches are supported by gently battered square columns, with bases and caps; the balcony is enclosed at front by a turned spindle railing",
  "first floor doorway was framed by sidelights",
  "On the south and north elevations... In the main block fixed, transomed windows were originally widely spaced on the first floor, with a pair of double-hung, 1-over-1 windows under the second floor gable",
  "projecting rear wing is a single story and a half, with a shed porch fully extending along the south side",
  "small pedimented gabled dormer projects above the porch and houses a pair of windows",
  "On the west elevation, a rear entrance opens from the first floor, northwest corner. The window opening in the upper gable end remains"],
 "gaps": [
  "Footprint is Microsoft ML only (no OSM), a plain rotated rectangle; porch/balcony/wing breaks placed from text+photos within it, flagged. Text cardinal directions vs NE-SW rotation: front modeled at NE end.",
  "ML height 4.31 m rejected; heights inferred. Siding now steel/light per text+photos (original color unknown, B/W photos); dark shingled gables from photos.",
  "Replacement casements in photos vs original fixed/transomed units in text: modeled closer to original fenestration pattern, labeled.",
  "Turned spindles, leaded diamond transoms, battered column taper simplified; rear porch enclosure shown as glazed shed porch."]}

U, V, O = (0.54, 0.84), (0.84, -0.54), (0.35, -0.4)
def T(u, v): return [O[0] + u * U[0] + v * V[0], O[1] + u * U[1] + v * V[1]]

def vol(B, u0, u1, v0, v1, h0, h1, mat="wall", top=True):
    c = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
    ref = T((u0 + u1) / 2, (v0 + v1) / 2)
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def face(u0, v0, u1, v1, ref_uv=(4, 0)):
    return T(u0, v0), T(u1, v1), T(*ref_uv)

def gable_roof(B, u0, u1, v0, v1, eave, ridge, axis="u", over=0.45, gable_mat="roof"):
    """axis u: ridge along u, gable faces at u ends. axis v: ridge along v."""
    if axis == "u":
        vc = (v0 + v1) / 2
        for s, vv in [(1, v1 + over), (-1, v0 - over)]:
            B.g.quad("roof", P(T(u0 - over, vv), eave), P(T(u1 + over, vv), eave),
                     P(T(u1 + over, vc), ridge), P(T(u0 - over, vc), ridge), u=4, v=2)
        for uu in (u0, u1):
            B.g.triangle(gable_mat, P(T(uu, v0), eave), P(T(uu, v1), eave), P(T(uu, vc), ridge))
    else:
        uc = (u0 + u1) / 2
        for uu in (u0 - over, u1 + over):
            B.g.quad("roof", P(T(uu, v0 - over), eave), P(T(uu, v1 + over), eave),
                     P(T(uc, v1 + over), ridge), P(T(uc, v0 - over), ridge), u=4, v=2)
        for vv in (v0, v1):
            B.g.triangle(gable_mat, P(T(u0, vv), eave), P(T(u1, vv), eave), P(T(uc, vv), ridge))

def hip_cap(B, u0, u1, v0, v1, eave, top):
    uc, vc = (u0 + u1) / 2, (v0 + v1) / 2
    ru, rv = max(0.6, (u1 - u0) / 2 - 1.6), max(0.4, (v1 - v0) / 2 - 1.6)
    for (a, b, c, d) in [((u0, v1), (u1, v1), (uc + ru, vc + rv), (uc - ru, vc + rv)),
                         ((u1, v0), (u0, v0), (uc - ru, vc - rv), (uc + ru, vc - rv)),
                         ((u1, v1), (u1, v0), (uc + ru, vc - rv), (uc + ru, vc + rv)),
                         ((u0, v0), (u0, v1), (uc - ru, vc + rv), (uc - ru, vc - rv))]:
        B.g.quad("roof", P(T(a[0], a[1]), eave), P(T(b[0], b[1]), eave),
                 P(T(c[0], c[1]), top), P(T(d[0], d[1]), top), u=3, v=1)
    vol(B, uc - ru, uc + ru, vc - rv, vc + rv, top - 0.05, top, "roof")

def win(B, seg, t, w=1.0, h0=1.5, h1=3.1, mull=1):
    a, b, ref = seg
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=mull, transom=True, ref=ref)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # main block u 0.5..10.5, v -5..5; rear wing u -11..0.5, v -4.2..4.2
    vol(B, 0.5, 10.5, -5, 5, 0, EAVE)
    vol(B, -11, 0.5, -4.2, 4.2, 0, 4.35)
    # stone foundation bands
    vol(B, 0.38, 10.62, -5.12, 5.12, 0, 0.85, "trim", top=False)
    vol(B, -11.12, 0.62, -4.32, 4.32, 0, 0.85, "trim", top=False)
    # cross-gabled main roof: front gable ridge along u + cross ridge along v
    gable_roof(B, 0.5, 10.5, -5, 5, EAVE, RIDGE, axis="u")
    gable_roof(B, 2.2, 8.8, -5, 5, EAVE, 9.25, axis="v")
    # rear wing gable ridge along u
    gable_roof(B, -11, 0.5, -4.2, 4.2, 4.35, 7.35, axis="u")
    # brick chimney at main ridge (photos p.1/p.7) - accent-dark box via vol
    vol(B, 3.4, 4.25, -0.45, 0.45, 8.6, TOTAL, "accent")
    vol(B, 3.3, 4.35, -0.55, 0.55, TOTAL - 0.18, TOTAL, "trim")

    # ---- east front (u=10.5 face, v -5..5)
    front = face(10.5, -5, 10.5, 5, (5, 0))
    a, b, ref = front
    # porch: floor, hip roof, 4 battered square columns
    vol(B, 10.5, 12.35, -4.6, 4.6, 0, 0.55, "trim")
    hip_cap(B, 10.35, 12.55, -4.85, 4.85, 3.55, 4.45)
    for v in (-4.15, -1.45, 1.45, 4.15):
        vol(B, 11.95, 12.35, v - 0.24, v + 0.24, 0.55, 3.55, "trim")  # battered approx
        vol(B, 11.88, 12.42, v - 0.34, v + 0.34, 0.55, 1.05, "trim")  # base
        vol(B, 11.88, 12.42, v - 0.34, v + 0.34, 3.15, 3.55, "trim")  # cap
    B.steps(a, b, 0.5, w=2.2, top=0.55, nsteps=3, ref=ref)
    # central door + sidelights, large windows flanking
    B.door(a, b, 0.5, w=1.05, h0=0.55, h1=2.85, mat="accent", ref=ref, transom_h=0.4)
    for t in (0.415, 0.585):
        B.rect(a, b, t, 0.38, 0.7, 2.85, "accent", 0.07, ref)
    for t in (0.20, 0.80):
        win(B, front, t, 1.5, 1.15, 3.05, mull=1)
    # balcony: floor over porch centre, door, railing, pedimented roof
    vol(B, 10.5, 12.1, -1.7, 1.7, 4.35, 4.6, "trim")
    B.door(a, b, 0.5, w=0.95, h0=4.6, h1=6.75, mat="accent", ref=ref)
    for t in (0.22, 0.78):  # 2nd floor windows w/ transoms
        win(B, front, t, 1.25, 4.85, 6.65, mull=1)
    seg = face(12.1, -1.7, 12.1, 1.7, (5, 0))
    aa, bb, rr = seg
    B.strip(aa, bb, 5.45, 5.58, "trim", 0.03, rr)   # railing top rail
    for i in range(9):
        B.rect(aa, bb, 0.06 + i * 0.11, 0.07, 4.6, 5.45, "trim", 0.03, rr)
    for v in (-1.55, 1.55):  # balcony posts
        vol(B, 11.85, 12.1, v - 0.13, v + 0.13, 4.6, 7.15, "trim")
    gable_roof(B, 10.35, 12.35, -1.95, 1.95, 7.15, 7.95, axis="u", over=0.18, gable_mat="roof")
    # small multi-light window in shingled front gable
    win(B, front, 0.5, 0.95, 8.15, 9.05, mull=2)

    # ---- north (v=-5) & south (v=5) main block sides
    for v, sgn in [(-5, -1), (5, 1)]:
        seg = face(0.5, v, 10.5, v, (5, 0)) if sgn > 0 else face(10.5, v, 0.5, v, (5, 0))
        def tt(u, sgn=sgn): return (u - 0.5) / 10 if sgn > 0 else (10.5 - u) / 10
        for u in (2.6, 8.4):  # widely spaced 1st floor
            win(B, seg, tt(u), 1.35, 1.35, 3.25)
        for u in (4.9, 6.1):  # pair under cross gable
            win(B, seg, tt(u), 0.85, 6.55, 7.95, mull=0)
        win(B, seg, tt(5.5), 1.15, 1.35, 3.1)  # centre 1st (photo p.1)
        for u in (3.2, 7.8):  # daylight basement
            aa, bb, rr = seg
            B.window(aa, bb, tt(u), 0.9, 0.18, 0.78, "accent", trim=True, ref=rr)

    # ---- rear wing south (v=4.2): enclosed shed porch + dormer
    vol(B, -10.6, 0.2, 4.2, 5.55, 0, 2.75, "wall", top=False)
    # shed porch roof sloping down south
    B.g.quad("roof", P(T(-10.8, 4.1), 3.35), P(T(0.4, 4.1), 3.35),
             P(T(0.4, 5.8), 2.75), P(T(-10.8, 5.8), 2.75), u=5, v=1)
    seg = face(-10.6, 5.55, 0.2, 5.55, (-5, 0))
    for t in (0.14, 0.34, 0.54, 0.74, 0.92):  # glass panels of enclosure
        win(B, seg, t, 1.5, 0.85, 2.55, mull=1)
    # dormer above porch, pair of windows, pedimented gable
    vol(B, -6.6, -3.9, 2.6, 4.45, 4.2, 5.95, "wall", top=False)
    gable_roof(B, -6.6, -3.9, 2.6, 4.45, 5.95, 6.85, axis="v", over=0.22, gable_mat="trim")
    seg = face(-6.6, 4.45, -3.9, 4.45, (-5, 0))
    for t in (0.32, 0.68):
        win(B, seg, t, 0.8, 4.55, 5.75, mull=0)
    # rear wing north side windows (photo p.1: lower gable + window)
    seg = face(0.5, -4.2, -11, -4.2, (-5, 0))
    for t in (0.22, 0.48, 0.74):
        win(B, seg, t, 1.15, 1.35, 3.05)
    for t in (0.35, 0.65):  # upper wing windows under eave
        win(B, seg, t, 0.8, 3.55, 4.25, mull=0)
    # ---- west rear end (u=-11): gable window, NW-corner door, side exts
    rear = face(-11, 4.2, -11, -4.2, (-5, 0))
    win(B, rear, 0.5, 0.85, 5.0, 6.6, mull=0)       # upper gable window
    a, b, ref = rear
    B.door(a, b, 0.82, w=0.95, h0=0.15, h1=2.45, mat="accent", ref=ref)  # NW corner
    win(B, rear, 0.22, 1.25, 1.25, 2.9)              # covered window right in photo
    B.steps(a, b, 0.82, w=1.6, top=0.2, nsteps=2, ref=ref)
    return B

def main():
    result = write_model(REF, "Mansfield A. Daniels House", GERS, build(),
                         [0.86, 0.84, 0.78, 1], [0.20, 0.18, 0.16, 1],
                         [0.16, 0.20, 0.24, 1], EAVE, TOTAL, NOTE, texture="clapboard")
    out = {"ref": REF, "name": "Mansfield A. Daniels House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/daniels/97000503/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": TOTAL, "heightNote": NOTE,
           "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "photosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch)",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "photoPagesZoomed": REVIEW["photoPagesZoomed"],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "gersId": GERS,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/daniels/97000503/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
