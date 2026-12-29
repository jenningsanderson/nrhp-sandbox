#!/usr/bin/env python3
"""MANUAL bespoke model: First National Bank of Glasgow (02000698).
Hand-built from nomination Section 7 + Photos PDF exterior pp.1,7,11,
13,15,17 (all 18 pp. viewed; interiors/captions otherwise), NOT the
generic generator. Text: L-shaped 2-story flat-roofed Beaux Arts
masonry, brick walls, sandstone water table, terra cotta sills/
lintels/cornice, elaborate dentilled terra cotta cornice + uncarved
frieze to top of 2nd-story windows, large fixed 1st-story windows
w/ 2-light transoms, paired 1-over-1 2nd-story windows w/ terra
cotta surround + brick panels below, brick pilasters w/ stepped
terra cotta capitals + sandstone bases. East facade: arched doorway
off-centre south, sidelights+2-light fanlight, Corinthian columns on
sandstone kneewalls supporting extended cornice/entablature+2nd-story
balcony, circular terra cotta tiles flanking arch, recessed retail
entry south w/ 3 tall windows each side + broad sandstone cornice
between stories, 10 upper openings. North elevation: matching main
entrance, recessed storefront west end, 8 upper openings. South:
east half whitewashed blank, west half original 1-story flat-roofed
extension (multi-light windows, door cut from window, corbelled
brick chimney SW corner), 2 paired upper windows. West rear:
stuccoed blank north wing + extension, 2 modern doors, small stair
extension, 6 upper openings, brick chimneys. Large square vent
chimney centre roof west half of north wing.
Photos: p.11 (2001, view SW) NE corner: dark brick, light terra
cotta cornice/pilaster capitals/panels, both arched entries w/
columns+balconies, tall ground windows, paired upper windows;
p.17 entry detail (arch, keystone, round tiles, Corinthian columns
on kneewalls, balcony, dentils); p.13 (view NE) west rear stucco,
1-story extension w/ sign wall, chimneys, AC units; p.15 (view E)
whitewashed blank south wall + big vent chimney; p.1 1914 / p.7 1955
same corner earlier epochs.
Local: u=NE(+)/SW(-) along east facade, v=NW(+)/SE(-) along north
facade. Footprint L: north wing u-8.5..16.0 v-12..14.5, east wing
u-20.3..-8.5 v-12..2.4. FOOTPRINT MISMATCH (flagged): 1-story south/
west extension (text+pp.13,15) lies in L notch west of east wing and
is absent from OSM footprint; sculpted in notch per evidence.
ML height 7.17m low for tall 2-story+parapet; parapet 8.9m, vent
chimney 10.4m inferred from photo proportions.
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

REF, GERS = "02000698", "f2f549fd-87c1-4ba8-aed0-fd1c64e59ec1"
EAVE, TOTAL = 8.9, 10.4
NOTE = ("Manual model from nomination Section 7 + photos pp.1,7,11,13,"
        "15,17; L footprint roots it, 1-story extension sculpted in L "
        "notch per text/photos (absent from footprint, flagged); ML "
        "height 7.17m rejected as low, parapet 8.9m/vent chimney "
        "10.4m inferred from photo proportions.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": list(range(1, 19)),
 "photoPagesZoomed": [11, 13, 15, 17],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-rear.png"],
 "evidenceQuotes": [
  "an \"L\" shaped, two-story, flat-roofed masonry building with a full basement",
  "exterior walls are brick, with sandstone water table and terra cotta sills, lintels, and cornice",
  "windows are all large, wood-frame, and fixed with one large light below divided two-light transoms",
  "second story level are also wood-frame, set in pairs of one-overone light double-hungs. Terra-cotta trim surrounds the window space, as well as brick panels below",
  "elaborate, terra cotta cornice with decorative dentils and uncarved frieze that extends to the top of the windows",
  "large square ventilation chimney protrudes from the center of the roof at the west half of the north wing",
  "façade (east elevation) contains an arched, wood-frame doorway off-center to the south",
  "Graceful terra cotta Corinthian columns set on sandstone kneewalls support an extended terra cotta cornice with elaborate entablature. The cornice supports a second story balcony above",
  "small, circular terra cotta tile is located on either side of the arch",
  "Fenestration across the facade is divided by brick pilasters",
  "north elevation contains a main entrance like that on the façade",
  "east half of the south elevation is immediately adjacent to a narrow alley. Its whitewashed brick wall contains no fenestration",
  "west half of the south elevation has a one-story flat-roofed extension that is original to the building",
  "brick wall of the west (rear) elevation is stuccoed across the north wing of the \"L\" and the one-story extension. The stuccoed areas contain no fenestration"],
 "gaps": [
  "FOOTPRINT MISMATCH: original 1-story extension west/south (text, photos pp.13/15) is absent from OSM L footprint; sculpted in the L notch (u-19.5..-8.5, v2.4..8.6) per evidence, flagged.",
  "Text window counts (east 5+10, north 3+2+8) vs photo p.11 bay counts do not cleanly agree (openings vs pairs); modeled to photo p.11 rhythm with text counts noted, flagged.",
  "ML height 7.17 m rejected; parapet/chimney heights inferred. Dark brick + light terra cotta from B/W photos; exact brick hue unknown.",
  "Corinthian capitals, dentils, balcony railing simplified; AC units/signage omitted as non-historic clutter."]}

U = (0.4509, 0.8926); V = (-0.8926, 0.4509); O = (0.0, 0.0)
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

def cornice(B, seg, h=EAVE):
    a, b, ref = seg
    B.strip(a, b, h - 1.15, h - 0.42, "trim", 0.16, ref)   # frieze band
    B.dentils(a, b, h - 0.42, ref=ref, spacing=0.38)
    B.strip(a, b, h - 0.2, h, "trim", 0.26, ref)           # crown/parapet cap

def pilasters(B, seg, ts, h0=0.55, h1=7.75):
    a, b, ref = seg
    for t in ts:
        B.pilaster(a, b, t, 0.62, h0, h1, mat="wall", off=0.13, ref=ref)

def ground_win(B, seg, t, w=1.55):
    a, b, ref = seg
    B.window(a, b, t, w, 0.95, 3.85, "accent", trim=True, mullions=0, transom=True, ref=ref)

def upper_pair(B, seg, t):
    a, b, ref = seg
    # terra cotta surround + paired 1-over-1 + brick panel below
    B.rect(a, b, t, 1.62, 4.55, 7.72, "trim", 0.055, ref)
    B.window(a, b, t, 1.42, 5.05, 7.6, "accent", trim=False, mullions=1, ref=ref)
    B.rect(a, b, t, 1.42, 4.62, 5.0, "wall", 0.075, ref)

def arched_entry(B, seg, t, out_uv):
    """Arched door, sidelights/fanlight, columns on kneewalls, balcony."""
    a, b, ref = seg
    B.arch(a, b, t, 1.95, 0.55, 3.95, mat="accent", trim=True, ref=ref, mullion=True)
    for dt in (-0.045, 0.045):  # circular terra cotta tiles flanking arch
        B.disc(a, b, t + dt, 0.34, 3.55, "trim", 0.1, ref=ref)
    # columns + kneewalls + entablature/balcony slab, proud of facade
    (cu, cv), (du, dv) = out_uv  # centre uv, outward unit in uv
    for s in (-1.45, 1.45):
        # offset along facade: perpendicular to outward in uv
        pu, pv = cu + (-dv) * s + du * 0.55, cv + du * s + dv * 0.55
        vol(B, pu - 0.32, pu + 0.32, pv - 0.32, pv + 0.32, 0, 0.95, "trim")
        cx, cy = T(pu, pv)
        B.column([cx, cy], 0.21, 0.95, 4.15, mat="trim", seg=12)
    bu, bv = cu + du * 0.3, cv + dv * 0.3
    vol(B, bu - (1.95 if du == 0 else 0.62), bu + (1.95 if du == 0 else 0.62),
        bv - (0.62 if du == 0 else 1.95), bv + (0.62 if du == 0 else 1.95),
        4.15, 4.62, "trim")
    # balcony parapet rail
    ru, rv = cu + du * 0.82, cv + dv * 0.82
    vol(B, ru - (1.85 if du == 0 else 0.09), ru + (1.85 if du == 0 else 0.09),
        rv - (0.09 if du == 0 else 1.85), rv + (0.09 if du == 0 else 1.85),
        4.62, 5.25, "trim")
    B.steps(a, b, t, w=2.2, top=0.55, nsteps=2, ref=ref)

def build():
    pts, _ = footprint(GERS)
    print(REF, "footprint pts", [[round(v, 2) for v in p] for p in pts])
    B = Builder(pts)
    # L volumes: north wing + east wing, flat roof behind parapet
    vol(B, -8.5, 16.0, -12.0, 14.5, 0, EAVE - 0.25, "wall")
    vol(B, -20.3, -8.5, -12.0, 2.4, 0, EAVE - 0.25, "wall")
    vol(B, -8.65, 16.15, -12.15, 14.65, EAVE - 0.35, EAVE - 0.18, "roof")
    vol(B, -20.45, -8.35, -12.15, 2.55, EAVE - 0.35, EAVE - 0.18, "roof")
    # sandstone water table
    vol(B, -8.62, 16.12, -12.12, 14.62, 0, 0.55, "trim", top=False)
    vol(B, -20.42, -8.38, -12.12, 2.52, 0, 0.55, "trim", top=False)
    # 1-story extension in L notch (text/photos; absent from footprint)
    vol(B, -19.5, -8.5, 2.4, 8.6, 0, 3.55, "trim")          # stuccoed/whitewashed
    vol(B, -19.65, -8.35, 2.25, 8.75, 3.55, 3.78, "roof")   # flat roof cap
    # large square vent chimney, west half of north wing roof
    vol(B, -4.5, -1.5, 0.5, 3.5, EAVE - 0.3, TOTAL, "wall")
    vol(B, -4.7, -1.3, 0.3, 3.7, TOTAL - 0.25, TOTAL, "trim")
    # rear brick chimneys (west elevation / SW extension corner)
    vol(B, -9.3, -8.5, 12.8, 13.6, EAVE - 1.2, EAVE + 0.85, "wall")
    vol(B, -20.3, -19.5, 7.8, 8.6, 3.5, 5.1, "wall")
    vol(B, -20.45, -19.35, 7.65, 8.75, 4.95, 5.18, "trim")

    # ---- east facade (v=-12, u-20.3..16; photo p.11 right)
    east = face(16.0, -12.0, -20.3, -12.0, (0, 0))
    cornice(B, east)
    pilasters(B, east, [i / 10 for i in range(11)])
    # upper: 10 paired openings (text)
    for i in range(10):
        upper_pair(B, east, (i + 0.5) / 10)
    # ground: 5 large windows north of entry (toward corner, t small),
    # arched entry off-centre south, 2 windows, recessed retail south
    for t in (0.07, 0.17, 0.27, 0.37, 0.47):
        ground_win(B, east, t)
    # entry centre u = 16 - 0.60*36.3 = -5.8
    arched_entry(B, east, 0.60, ((-5.8, -12.0), (0, -1)))
    for t in (0.70, 0.79):
        ground_win(B, east, t, w=1.35)
    # recessed retail entry far south: paired doors + transom + cornice band
    a, b, ref = east
    B.door(a, b, 0.905, w=1.8, h0=0.4, h1=3.1, mat="accent", ref=ref, transom_h=0.55)
    B.strip(a, b, 3.95, 4.35, "trim", 0.2, ref)
    ground_win(B, east, 0.97, w=1.1)

    # ---- north facade (u=16, v-12..14.5; photo p.11 left)
    north = face(16.0, -12.0, 16.0, 14.5, (0, 0))
    cornice(B, north)
    pilasters(B, north, [i / 8 for i in range(9)])
    for i in range(8):  # 8 upper openings (text)
        upper_pair(B, north, (i + 0.5) / 8)
    for t in (0.10, 0.22, 0.34, 0.46):
        ground_win(B, north, t)
    # main entrance like facade, west-of-centre in photo p.11
    arched_entry(B, north, 0.62, ((16.0, 4.4), (1, 0)))
    ground_win(B, north, 0.76, w=1.35)
    # recessed storefront west end: picture window + door + cornice
    a, b, ref = north
    ground_win(B, north, 0.90, w=1.9)
    B.door(a, b, 0.975, w=0.95, h0=0.4, h1=3.0, mat="accent", ref=ref)
    B.strip(a, b, 3.95, 4.35, "trim", 0.2, ref)

    # ---- south elevation (u=-20.3, v-12..2.4): whitewashed blank east
    # half, extension west; 2 paired upper windows (text)
    south = face(-20.3, 2.4, -20.3, -12.0, (0, 0))
    a, b, ref = south
    B.strip(a, b, 0, EAVE - 0.25, "trim", 0.06, ref)  # whitewash coat
    cornice(B, south)
    for t in (0.18, 0.38):
        upper_pair(B, south, t)
    # extension south face (u=-19.5): 2 multi-light windows + louver
    ext_s = face(-19.5, 8.6, -19.5, 2.4, (-14, 0))
    for t in (0.3, 0.62):
        aa, bb, rr = ext_s
        B.window(aa, bb, t, 1.15, 0.9, 2.9, "accent", trim=True, mullions=2, ref=rr)
    # ---- west rear (v=14.5 north wing stucco blank; v=2.4 east wing
    # upper windows; extension west face door+windows, text/p.13)
    rear_n = face(16.0, 14.5, -8.5, 14.5, (0, 0))
    a, b, ref = rear_n
    B.strip(a, b, 0, EAVE - 0.25, "trim", 0.06, ref)  # stucco
    cornice(B, rear_n)
    rear_e = face(-8.5, 2.4, -20.3, 2.4, (0, -5))
    for i in range(6):  # 6 upper openings (text), above extension roof
        upper_pair(B, rear_e, (i + 0.5) / 6)
    # inner south wall of north wing (u=-8.5) plain + cornice return
    inner = face(-8.5, 14.5, -8.5, 2.4, (5, 8))
    cornice(B, inner)
    # extension west face (v=8.6): door cut from window + flanking windows
    ext_w = face(-8.5, 8.6, -19.5, 8.6, (-14, 0))
    a, b, ref = ext_w
    B.door(a, b, 0.5, w=0.95, h0=0.25, h1=2.6, mat="accent", ref=ref)
    for t in (0.22, 0.78):
        B.window(a, b, t, 1.15, 0.9, 2.9, "accent", trim=True, mullions=1, ref=ref)
    return B

def main():
    result = write_model(REF, "First National Bank of Glasgow", GERS, build(),
                         [0.42, 0.26, 0.20, 1], [0.32, 0.30, 0.28, 1],
                         [0.15, 0.19, 0.23, 1], EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "First National Bank of Glasgow", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/valley/02000698/sculpt.py",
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
               "script": f"models/montana/valley/02000698/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
