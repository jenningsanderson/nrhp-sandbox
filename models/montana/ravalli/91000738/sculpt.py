#!/usr/bin/env python3
"""MANUAL bespoke model: First State Bank, Dowling and Emhoff
Buildings (91000738), Stevensville. Hand-built from nomination
Section 7 + Photos PDF p.1 (caption p.2: north and west elevations),
NOT the generic generator. Text: triad of matching 1910 buildings
melded into single L facade (foot of L north to Third St, leg west
to Main), ashlar-faced cast concrete block in soldier courses,
rusticated-stone appearance. Corner 2-story two-part bank block:
original entrance at canted NW corner, pair of fluted Doric-variant
columns w/ egg-and-dart capitals supporting entablature, duplicate
columns+entablature above 1st story, large single-pane upper corner
window, rock-faced spandrel; concrete entablature (plain architrave,
olive-wreath frieze two per block, cornice) forms parapet; two
smooth-block cordons below; pilasters foundation to lower cordon on
six soldier courses of brick. Ground: large single-pane flat-arch
windows w/ transoms (1 west of entry, 3 north), small double-hung
at run ends; 2nd story small matching double-hung, 5 north + 2 west,
concrete sills/lintels. South along Main: single-story 3-bay
Dowling + 2-bay Emhoff enframed blocks, same block/cordons/wreath
cornice, storefronts between ashlar piers (Dowling modern aluminium
in stucco infill; Emhoff recessed central doorways wood/bronze sash,
modern wood-shingle awning over transoms). East alley: modern
drive-up addition NE, sliding freight door, brick shed-roof storage
addition; south wall abuts another building.
Photo p.1: NW corner centre, north elevation left (3 large ground
windows + small door/window west end, 4-5 small upper windows),
canted corner columns both levels, west elevation right (bank large
window, then 1-story store bays, awning far south).
Local: u=N(+)/S(-) along Main, v=W(+)/E(-). Footprint west facade
v=13.78 u-17.5..18.5, north facade u=21 v-6.6..11.4, canted corner
between, east rear steps. Bank 2-story u6..21, stores 1-story
u-17.5..6 (5 bays), rear block v-16.7..-6 plain (additions).
ML height 5.37m is average; bank parapet 7.9m, stores 5.0m inferred
from photo proportions.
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

REF, GERS = "91000738", "1e227924-16aa-45a2-a995-fe285f5d93a3"
EAVE, TOTAL = 5.0, 7.9
NOTE = ("Manual model from nomination Section 7 + photo p.1; footprint "
        "roots L facade/canted corner, bank 2-story north + Dowling/"
        "Emhoff 1-story stores south, rear additions plain; ML height "
        "5.37m average rejected, bank parapet 7.9m/stores 5.0m "
        "inferred from photo proportions.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2],
 "photoPagesZoomed": [1],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png"],
 "evidenceQuotes": [
  "triad of connected matching buildings, constructed sequentially during the same year, and skillfully melded into a single facade",
  "first section, a two-story, two-part commercial block",
  "adjoining single-story, three-bay, enframed commercial block",
  "third southernmost section is a matching two-bay, enframed commercial block",
  "mass presents an \"L\" shaped facade, the foot of the \"L\" oriented north toward Third Street, and the leg west toward Main",
  "constructed from ashlar-faced cast concrete block laid in soldier courses, giving the appearance of rusticated stone",
  "original bank entrance is at the canted northwest corner",
  "pair of fluted columns with decorative egg-and-dart capitals (a variation of Doric) support an entablature over the main entrance. A duplicate set of columns and entablature are placed above the first story entablature",
  "concrete entablature with a plain architrave, a raised cast concrete, olive wreath motif (two per block) decorative frieze and cast concrete cornice forms the parapet",
  "Three courses below the entablature there is a cordon of smooth block, and three courses below that another cordon of smooth block",
  "Pilasters rise from the foundation to the lower cordon",
  "second story there are symmetrically-spaced, small, matching double-hung windows—five on the north and two on the west",
  "three storefronts of equal size spaced across the facade of the Dowling Building, and two across the Emhoff Building",
  "Emhoff Building appear to be original, with recessed central doorways set in wood and bronze sash",
  "modern, wood-shingled awning covers the transom area on both commercial bays"],
 "gaps": [
  "Bank/store boundary along Main (u=6) inferred from photo p.1 proportions and bay counts; footprint gives no internal break, flagged.",
  "Rear (east) volume is footprint-deep (30 m from Main) including modern drive-up/freight/shed additions per text; modeled plain lower rear block, not historic facade detail.",
  "ML height 5.37 m rejected as mixed-height average; parapet heights inferred. Ashlar block light grey from B/W photo; exact tint unknown.",
  "Egg-and-dart capitals, olive wreaths (shown as discs), fluting simplified; modern aluminium storefronts shown as glazed bays in original openings."]}

U = (0.1771, 0.9842); V = (-0.9842, 0.1771); O = (0.0, 0.0)
def T(u, v): return [O[0] + u * U[0] + v * V[0], O[1] + u * U[1] + v * V[1]]

def vol(B, u0, u1, v0, v1, h0, h1, mat="wall", top=True):
    c = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
    ref = T((u0 + u1) / 2, (v0 + v1) / 2)
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def face(u0, v0, u1, v1, ref_uv=(0, 0)):
    return T(u0, v0), T(u1, v1), T(*ref_uv)

def entablature(B, seg, h):
    """Parapet entablature + wreath frieze + two smooth cordons."""
    a, b, ref = seg
    B.strip(a, b, h - 0.95, h - 0.28, "trim", 0.18, ref)   # frieze
    B.strip(a, b, h - 0.28, h, "trim", 0.3, ref)           # cornice cap
    n, L = B.outward(a, b, ref)
    for t in (0.28, 0.72):                                  # olive wreaths
        B.disc(a, b, t, 0.42, h - 0.62, "wall", 0.22, ref=ref)
    B.strip(a, b, h - 1.45, h - 1.22, "trim", 0.14, ref)   # cordon 1
    B.strip(a, b, h - 1.95, h - 1.72, "trim", 0.14, ref)   # cordon 2

def pilasters(B, seg, ts, h1):
    a, b, ref = seg
    for t in ts:
        B.pilaster(a, b, t, 0.55, 0.5, h1, mat="wall", off=0.12, ref=ref)

def large_win(B, seg, t, w=1.7):
    a, b, ref = seg
    B.window(a, b, t, w, 0.85, 3.35, "accent", trim=True, mullions=0, transom=True, ref=ref)

def small_win(B, seg, t, h0=4.55, h1=6.05, w=0.85):
    a, b, ref = seg
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=0, ref=ref)

def build():
    pts, _ = footprint(GERS)
    print(REF, "footprint pts", [[round(v, 2) for v in p] for p in pts])
    B = Builder(pts)
    BANK_H, STORE_H = TOTAL, EAVE
    # main volumes: bank block (N, 2-story), stores (S, 1-story),
    # plain rear block (E additions), NE drive-up block
    vol(B, 6.0, 18.48, -6.6, 13.78, 0, BANK_H - 0.2, "wall")
    vol(B, 18.48, 21.0, -6.6, 11.39, 0, BANK_H - 0.2, "wall")  # canted NW corner clipped
    vol(B, -17.5, 6.0, -6.0, 13.78, 0, STORE_H - 0.2, "wall")
    vol(B, -17.5, 8.1, -16.74, -6.0, 0, 4.3, "wall")
    vol(B, 8.1, 21.0, -10.54, -6.6, 0, 3.9, "wall")  # drive-up addition
    # flat roofs behind parapets
    vol(B, 6.15, 18.4, -6.45, 13.63, BANK_H - 0.32, BANK_H - 0.16, "roof")
    vol(B, 18.4, 20.85, -6.45, 11.3, BANK_H - 0.32, BANK_H - 0.16, "roof")
    vol(B, -17.35, 5.85, -5.85, 13.63, STORE_H - 0.32, STORE_H - 0.16, "roof")
    vol(B, -17.35, 7.95, -16.59, -6.15, 4.18, 4.32, "roof")
    # brick soldier-course base band
    vol(B, 5.9, 18.55, -6.7, 13.88, 0, 0.5, "accent", top=False)
    vol(B, 18.55, 21.1, -6.7, 11.48, 0, 0.5, "accent", top=False)
    vol(B, -17.6, 6.1, -6.1, 13.88, 0, 0.5, "accent", top=False)

    # ---- canted NW corner: cut face between west & north facades.
    # Corner volume proud: columns both levels + entablatures + door.
    cant = face(18.48, 13.78, 20.96, 11.39, (10, 0))
    a, b, ref = cant
    B.wall(a, b, BANK_H - 0.2, "wall", 0, 0.02, ref)
    entablature(B, cant, BANK_H)
    B.strip(a, b, 3.55, 3.95, "trim", 0.3, ref)        # 1st-story entablature
    B.door(a, b, 0.5, w=1.25, h0=0.3, h1=2.75, mat="accent", ref=ref, transom_h=0.5)
    for t in (0.16, 0.84):                              # glass-block sidelights
        B.rect(a, b, t, 0.42, 0.5, 2.9, "trim", 0.08, ref)
    # upper corner window + rock-faced spandrel
    B.window(a, b, 0.5, 1.35, 4.45, 6.15, "accent", trim=True, mullions=0, ref=ref)
    B.rect(a, b, 0.5, 1.5, 6.25, 6.85, "wall", 0.1, ref)
    # paired fluted columns both levels, flanking corner face
    for (uu, vv) in [(19.15, 13.95), (21.15, 12.05)]:
        cx, cy = T(uu, vv)
        B.column([cx, cy], 0.19, 0.5, 3.55, mat="trim", seg=12)
        B.column([cx, cy], 0.19, 3.95, 6.95, mat="trim", seg=12)
        vol(B, uu - 0.3, uu + 0.3, vv - 0.3, vv + 0.3, 0, 0.5, "trim")

    # ---- north facade (u=21, v-6.6..11.39; photo p.1 left)
    north = face(21.0, 11.39, 21.0, -6.6, (10, 0))
    entablature(B, north, BANK_H)
    pilasters(B, north, [i / 6 for i in range(7)], BANK_H - 1.95)
    for t in (0.16, 0.38, 0.60):       # 3 large ground windows
        large_win(B, north, t)
    small_win(B, north, 0.84, h0=0.95, h1=2.75, w=0.8)  # small end window/door
    a, b, ref = north
    B.door(a, b, 0.95, w=0.85, h0=0.3, h1=2.5, mat="accent", ref=ref)
    for t in (0.12, 0.30, 0.48, 0.66, 0.84):  # 5 upper small (text)
        small_win(B, north, t)

    # ---- west/Main facade, bank portion (v=13.78, u6..18.48)
    west_bank = face(18.48, 13.78, 6.0, 13.78, (10, 0))
    entablature(B, west_bank, BANK_H)
    pilasters(B, west_bank, [0.02, 0.5, 0.98], BANK_H - 1.95)
    large_win(B, west_bank, 0.30)                    # 1 large west of entry
    small_win(B, west_bank, 0.78, h0=0.95, h1=2.75, w=0.8)
    for t in (0.30, 0.72):                           # 2 upper small (text)
        small_win(B, west_bank, t)

    # ---- west/Main facade, stores (v=13.78, u-17.5..6): Dowling
    # 3 bays (north) + Emhoff 2 bays (south), piers between
    stores = face(6.0, 13.78, -17.5, 13.78, (0, 0))
    entablature(B, stores, STORE_H)
    pilasters(B, stores, [i / 5 for i in range(6)], STORE_H - 1.95)
    a, b, ref = stores
    for i in range(5):
        t = (i + 0.5) / 5
        if i < 3:  # Dowling: modern glazed bay in original opening
            B.window(a, b, t, 3.1, 0.65, 3.15, "accent", trim=True, mullions=2, ref=ref)
            B.door(a, b, t, w=1.15, h0=0.3, h1=2.6, mat="accent", ref=ref)
        else:      # Emhoff: recessed central door, flanking windows, awning
            B.door(a, b, t, w=1.05, h0=0.3, h1=2.65, mat="accent", ref=ref, transom_h=0.4)
            for dt in (-0.055, 0.055):
                B.window(a, b, t + dt, 1.15, 0.75, 2.85, "accent", trim=True, mullions=0, ref=ref)
            # wood-shingle awning over transom area (sloped slab)
            cu = 6.0 - t * 23.5
            B.g.quad("roof", P(T(cu - 2.0, 13.85), 3.45), P(T(cu + 2.0, 13.85), 3.45),
                     P(T(cu + 2.0, 14.75), 2.95), P(T(cu - 2.0, 14.75), 2.95), u=3, v=1)
    # ---- rear east + south (plain; freight door, shed addition)
    rear = face(-17.5, -16.74, 8.1, -16.74, (0, 0))
    a, b, ref = rear
    B.door(a, b, 0.72, w=1.9, h0=0.2, h1=2.9, mat="accent", ref=ref)  # freight
    for t in (0.2, 0.42, 0.9):
        small_win(B, rear, t, h0=1.4, h1=2.8, w=0.9)
    south = face(-17.5, 13.78, -17.5, -16.74, (0, 0))
    a, b, ref = south
    B.strip(a, b, 0, STORE_H - 0.2, "wall", 0.03, ref)  # abuts building
    return B

def main():
    result = write_model(REF, "First State Bank, Dowling and Emhoff Buildings",
                         GERS, build(),
                         [0.72, 0.68, 0.62, 1], [0.38, 0.36, 0.34, 1],
                         [0.16, 0.20, 0.24, 1], EAVE, TOTAL, NOTE, texture="ashlar")
    out = {"ref": REF, "name": "First State Bank, Dowling and Emhoff Buildings",
           "manual": True, "method": "manual-bespoke",
           "script": f"models/montana/ravalli/91000738/sculpt.py",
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
               "script": f"models/montana/ravalli/91000738/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
