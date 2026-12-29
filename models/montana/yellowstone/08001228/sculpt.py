#!/usr/bin/env python3
"""MANUAL bespoke: Oliver Building (08001228), Billings, 1910/1930.
TEXT-ONLY from nomination Section 7 (.cache-nrhp-text/08001228.txt);
Photos PDF is NPS not-yet-digitized placeholder (viewed p.1). Cross-checked
against Historic Montana exterior photo (corner view, Montana Ave/N 27th).
Evidence: 4-story 37,500sf light-brown brick, concrete base/foundation,
flat TPO roof, primary facades east (N 27th) + north (Montana Ave),
ground plate glass+transoms, upper punched paired windows (2nd 3/3 fixed,
3rd/4th 1/1 DH), dark-brown headers/sills, Art Deco geometric band at
4th floor, basement paired deep windows w/ grates, rear (tracks) red
brick utilitarian, 2 vertical window rows, fire escapes west end,
elevator penthouse + 2003 roof-access penthouse, main entry centre of
north facade (moved 1930).
FOOTPRINT FLAG (MAJOR): Overture polygon 91x23.5m rotated rectangle
(~2,140m2) vs 37,500sf/4 floors ~=871m2 footprint. Model is evidence
form 37x23.5m anchored at east (N 27th) corner along north edge;
western ~54m of polygon (neighbouring warehouse/parking) left empty.
Height: Overture ML 10.22m rejected - 4 tall floors+basement in photo
~14.6m parapet (13ft ceilings reported); eave 14.2/total 14.6 inferred.
Local u: east corner -> west along Montana Ave; v: inward (south)."""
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
REF, GERS = "08001228", "12e8e46d-3d80-471b-8925-932de5eb6e28"
EAVE, TOTAL = 14.2, 16.8  # total incl elevator penthouse
NOTE = ("Manual TEXT-ONLY model (Photos PDF NPS not-digitized placeholder) "
 "from nomination Section 7 + Historic Montana corner photo; 4-story "
 "light-brown brick, flat roof, paired punched windows, plate-glass "
 "ground floor, Deco geometric band, rear fire escapes/penthouses. "
 "Footprint merged/oversized (91x23.5m vs ~871m2 evidence): modeled "
 "37x23.5m at east corner, flagged. Height 14.6m inferred, ML 10.22 rejected.")
REVIEW = {"iterations": 2, "photoPagesViewed": [1], "captionPagesViewed": [],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-rear.png"],
 "footprintMismatch": "MAJOR: Overture footprint is a 91x23.5m rotated rectangle (~2140 m2), far larger than 37500 sq ft / 4 floors (~871 m2). Modeled evidence form 37x23.5m anchored at east/N 27th corner along north/Montana Ave edge; western portion of polygon left empty (likely merged neighbouring warehouse/parking).",
 "evidenceQuotes": [
  "four-story, 37,500 square-foot brick commercial building with a concrete foundation",
  "flat roof that is constructed of a wood structure and a thermoplastic polyolefin (TPO) membrane",
  "two primary facades face east onto North 27th Street and north onto Montana Avenue",
  "majority are large plate glass with transoms",
  "second, third, and fourth floors have an established rhythm of punched opening pairs",
  "light brown brick accented with dark brown brick headers and sills at all of the windows",
  "At the fourth floor level, an enriched brick geometric-patterned band caps the windows",
  "rear elevation of the building facing the railroad tracks is very utilitarian in character. The wall is built with red brick",
  "includes iron fire escapes on the exterior original to the 1910 construction",
  "main entry vestibule was moved from the northeast corner to the center of the Montana Avenue (north) facade",
  "basement exhibits a series of deep paired window openings"],
 "gaps": ["TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder (p.1 viewed); fenestration counts from Section 7 rhythm + Historic Montana corner photo, not nomination photos.",
  "FOOTPRINT MAJOR mismatch (see footprintMismatch); west party wall placement inferred from floor area.",
  "Height inferred 14.6m parapet; Overture ML 10.22m rejected as too low for 4 tall stories + basement.",
  "Rear window/fire-escape layout simplified; penthouse sizes inferred."]}
EU = (-0.825, -0.565); EV = (0.570, -0.822); ORIGIN = (31.0, 35.5)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
L, D = 37.0, 23.5
def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"north": S(0,0,L,0), "west": S(L,0,L,D), "rear": S(L,D,0,D), "east": S(0,D,0,0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.15, "trim", 0.08)          # concrete base
        for h in (5.15, 8.45, 11.55):                            # floor bands
            B.strip(seg[0], seg[1], h, h+0.22, "wall", 0.07)
        B.strip(seg[0], seg[1], 13.95, EAVE, "wall", 0.14)       # parapet cap
    a,b,c,d = T(0,0),T(L,0),T(L,D),T(0,D)
    g.quad("roof", P(a,14.05),P(b,14.05),P(c,14.05),P(d,14.05), u=8, v=5, normal=[0,1,0])
    # Deco geometric band: small dark squares above 4th-floor windows, N+E
    for name, n in (("north", 10), ("east", 6)):
        seg = faces[name]
        for i in range(n*2):
            B.rect(seg[0], seg[1], (i+0.5)/(n*2), 0.42, 13.35, 13.85, mat="accent", trim=False, mullions=0)
    def bays(seg, n, entry_t=None):
        for i in range(n):
            t = (i+0.5)/n
            # basement paired deep windows
            B.rect(seg[0], seg[1], t, 1.5, 0.35, 0.95, mullions=1)
            if entry_t is None or abs(t-entry_t) > 0.6/n:
                B.rect(seg[0], seg[1], t, 2.3, 1.55, 4.55, mullions=1)   # plate glass
                B.rect(seg[0], seg[1], t, 2.3, 4.62, 5.05, mat="trim", trim=False, mullions=2)
            for h0, h1 in ((5.75,7.95),(9.05,11.25),(12.05,13.25)):      # paired punched
                for dt in (-0.62, 0.62):
                    tt = t + dt/(L if n==10 else D)
                    B.rect(seg[0], seg[1], tt, 0.82, h0, h1, mullions=0)
    bays(faces["north"], 10, entry_t=0.5)
    bays(faces["east"], 6)
    n = faces["north"]
    B.door(n[0], n[1], 0.5, w=2.0, h0=1.15, h1=4.3, double=True, transom=True)
    B.steps(n[0], n[1], 0.5, w=3.0, top=1.15, n=4)
    # rear: red-brick utilitarian - sparse rows, doors, fire escapes west end
    r = faces["rear"]
    for t in (0.12, 0.30, 0.78, 0.92):
        for h0, h1 in ((5.75,7.95),(9.05,11.25),(12.05,13.25)):
            B.rect(r[0], r[1], t, 1.4, h0, h1, mullions=1)
    for t in (0.5, 0.62):
        for h0, h1 in ((5.9,7.6),(9.2,10.9)):
            B.rect(r[0], r[1], t, 0.9, h0, h1, mullions=0)
    B.door(r[0], r[1], 0.06, w=1.1, h0=0.2, h1=2.9, transom=True)
    B.door(r[0], r[1], 0.86, w=1.8, h0=0.2, h1=3.1, double=True, transom=True)
    for t in (0.72, 0.97):
        B.rect(r[0], r[1], t, 2.0, 1.2, 3.6, mullions=1)
    # fire-escape platforms + diagonal stairs at west end of rear (t small = west)
    def out_box(u, v, w, dep, h0, h1, mat="accent"):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, dep], yaw=yaw)
    for lvl, h in enumerate((5.5, 8.8, 11.8)):
        out_box(L-3.2, D+0.65, 3.4, 1.1, h, h+0.12)
        out_box(L-3.2, D+1.15, 3.4, 0.07, h+0.95, h+1.05)
        for i in range(6):
            out_box(L-4.6+i*0.5, D+0.65, 0.52, 0.9, h-0.45-i*0.48, h-0.33-i*0.48)
    # west party wall: few high windows
    w = faces["west"]
    for t in (0.3, 0.7):
        B.rect(w[0], w[1], t, 1.0, 9.05, 11.25, mullions=0)
        B.rect(w[0], w[1], t, 1.0, 12.05, 13.25, mullions=0)
    # penthouses: elevator (east rear) + roof access (west rear)
    for u, v, ww, dep, hh in ((6, D-4, 4.5, 4.0, 2.6), (L-6, D-4, 3.6, 3.2, 2.2)):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("wall", [c[0], 14.05+hh/2, -c[1]], [ww, hh, dep], yaw=yaw)
        g.box("roof", [c[0], 14.05+hh+0.08, -c[1]], [ww+0.3, 0.16, dep+0.3], yaw=yaw)
    return B
def finish():
    B = build()
    result = write_model(REF, "Oliver Building", GERS, B,
        [0.72,0.54,0.38,1],[0.42,0.42,0.43,1],[0.16,0.20,0.22,1], EAVE, TOTAL, NOTE, texture="brick")
    mp = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": "Oliver Building", "manual": True, "method": "manual-bespoke",
     "script": f"models/montana/yellowstone/08001228/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
     "bytes": mp.stat().st_size, "triangles": result["triangles"],
     "eaveHeightM": EAVE, "totalHeightM": TOTAL, "iterations": REVIEW["iterations"],
     "gaps": REVIEW["gaps"], "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "footprintMismatch": REVIEW["footprintMismatch"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt", "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"], "captionPagesViewed": [],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0", "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"models/montana/yellowstone/08001228/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish()
