#!/usr/bin/env python3
"""MANUAL bespoke model: Deer Lodge County Courthouse (78001681), Anaconda.
Built by hand from nomination Section 7 + Photos PDF p.1 (north facade,
viewed; p.2 caption), NOT the generic generator. Text: stately 3-story
stone structure, lofty dome above two-tiered tower centrally positioned
in balanced composition, load-bearing dressed sandstone buff in color,
steep hip roof broken by gabled roofs of slightly projecting east/west
wings and main (north) entry projection, corners and rear wing project
slightly with hipped roofs, tower tiers (upper smaller) penetrated by
arched / small circular / flatheaded openings, four-point dome
surmounted by small cupola with steep pyramidal roof, dormer-like
projections on all four dome sides with circular clock-like openings,
majority windows tall narrow double-hung with rectangular transoms,
single + double units on two upper floors, ground-level semicircular
heads, north main entry large semicircular arch from pseudo-Ionic
columns, above it large window in huge semicircular arch with stone
balustrade at base, south rear doorway, east entry pseudo-Doric
columns + small rectangular windows each side.
Photo p.1 MISMATCHES text: roof behind cornice reads shallow (not
steep hip), dome is a smooth bell/round dome (not four-point) with
small open cupola + spire (not steep pyramidal cap), tower tiers are
open arcades with corner turrets/pinnacles, central pavilion pediment
lettered DEER LODGE COUNTY, wings have pyramidal/hip caps and small
arched attic windows, ground floor rusticated with arched windows.
Modeled as photographed, mismatches flagged. Overture height 10.66 m
taken as approx cornice/eave; tower+dome to ~25 m by photo ratio.
Local: u=west(-) to east(+), v=south(-) to north(+), slight tilt.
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
import footprints
FOOTPRINTS=[
 {'gersId':'a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3','version':3,
  'outline':[[-112.9552322,46.1233079],[-112.9553215,46.1233229],[-112.9553405,46.1232689],[-112.9553607,46.1232724],[-112.9553879,46.123195],[-112.9553704,46.1231921],[-112.9553904,46.123135],[-112.955369,46.1231314],[-112.9552944,46.1231188],[-112.9552913,46.1231278],[-112.9552242,46.1231166],[-112.9552306,46.1230983],[-112.9551315,46.1230816],[-112.9551238,46.1231036],[-112.955051,46.1230914],[-112.9550537,46.1230838],[-112.9549736,46.1230704],[-112.9549543,46.1231258],[-112.9549332,46.1231223],[-112.9549223,46.1231536],[-112.9549086,46.1231931],[-112.9549255,46.1231959],[-112.9549067,46.1232506],[-112.9549921,46.1232647],[-112.9549948,46.1232569],[-112.9550678,46.1232689],[-112.9550642,46.1232793],[-112.9550922,46.1232839],[-112.9551496,46.1232934],[-112.9551657,46.123296],[-112.9551719,46.1232878],[-112.9552354,46.1232985],[-112.9552322,46.1233079]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model, ROOT

REF, GERS = "78001681", "a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3"
EAVE, TOTAL = 10.9, 27.6
NOTE = ("Manual model from nomination Section 7 + photo p.1 (north); "
        "photo overrides text roof/dome (shallow roof, round bell dome "
        "+ spired cupola vs text steep hip/four-point dome/pyramidal "
        "cap - flagged), Overture 10.66m ~ cornice, total 27.6m by "
        "photo ratio.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2], "photoPagesZoomed": [1],
 "evidenceQuotes": [
  "stately three story stone structure has a lofty dome elevated above a two-tiered tower centrally positioned in the balanced composition",
  "exterior walls are load bearing and are of a dressed sandstone, buff in color",
  "steep hip roof is broken in line by the gabled roofs of the east and west wings which project slightly and by the main (north) entry projection",
  "corners project slightly, as does the rear wing, and these have hipped roofs",
  "central tower has two tiers, with the upper one being smaller than the lower. Both are penetrated by openings, arched, small circular or flatheaded",
  "four point dome surmounted by a small cupola with a steep pyramidal roof",
  "On all four sides of the dome small dormer-like projections contain circular openings which look like they were designed to house clocks",
  "majority of the window openings of the building are tall narrow double hung units with rectangular transom lights above",
  "window units on the ground level have semi-circular heads",
  "main entry on the north is framed in a large semi-circular arch springing from pseudo-ionic columns",
  "Above this main arch is a large window opening set in a huge semi-circular arch. The base of this window unit is enhanced by a stone balustrade",
  "entryway on the east facade faces toward the county jail. This entry is framed by pseudo-Doric columns and small rectangular windows, one on each side"],
 "gaps": [
  "TEXT-vs-PHOTO MISMATCH flagged: text steep hip roof + four-point dome + steep pyramidal cupola cap; photo p.1 shows shallow roof behind cornice, smooth round/bell dome, small open cupola with spire. Modeled as photographed.",
  "Single north photo, trees obscure wing bays; east entry from text, south/west fenestration inferred symmetrically. Tower arcade interiors dark/inferred.",
  "Overture height 10.66 m treated as cornice approx; tower/dome heights by photo proportion, labeled inference. Lettering on pediment not modeled as text geometry."]}

U, V, O = (0.995, -0.10), (0.10, 0.995), (0.0, 0.0)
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

def hip(B, u0, u1, v0, v1, eave, top, inset=4.5, over=0.3):
    u0, u1, v0, v1 = u0 - over, u1 + over, v0 - over, v1 + over
    vc, uc = (v0 + v1) / 2, (u0 + u1) / 2
    ru, rv = max(0.5, (u1 - u0) / 2 - inset), max(0.3, (v1 - v0) / 2 - inset * 0.75)
    for (a, b, c, d) in [((u0, v1), (u1, v1), (uc + ru, vc + rv), (uc - ru, vc + rv)),
                         ((u1, v0), (u0, v0), (uc - ru, vc - rv), (uc + ru, vc - rv)),
                         ((u1, v1), (u1, v0), (uc + ru, vc - rv), (uc + ru, vc + rv)),
                         ((u0, v0), (u0, v1), (uc - ru, vc + rv), (uc - ru, vc - rv))]:
        B.g.quad("roof", P(T(a[0], a[1]), eave), P(T(b[0], b[1]), eave),
                 P(T(c[0], c[1]), top), P(T(d[0], d[1]), top), u=4, v=2)
    vol(B, uc - ru, uc + ru, vc - rv, vc + rv, top - 0.06, top, "roof")

def tall(B, seg, t, w=0.95, h0=4.3, h1=6.9):
    a, b, ref = seg
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=0, transom=True, ref=ref)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # main block u -18..18, v -12.5..12.5; wings project north at ends;
    # central pavilion projects north; rear wing projects south centre
    vol(B, -18, 18, -12.5, 12.5, 0, EAVE)
    vol(B, -18, -11.5, 12.5, 13.6, 0, EAVE, top=False)
    vol(B, 11.5, 18, 12.5, 13.6, 0, EAVE, top=False)
    vol(B, -5.2, 5.2, 12.5, 14.3, 0, EAVE + 0.7, top=False)   # pavilion
    vol(B, -5, 5, -14.2, -12.5, 0, EAVE - 1.2, top=False)     # rear wing
    # rusticated ground floor band + string courses + cornice (north/east/west/south)
    for (u0, v0, u1, v1) in [(-18, 12.5, 18, 12.5), (18, -12.5, -18, -12.5),
                             (18, 12.5, 18, -12.5), (-18, -12.5, -18, 12.5)]:
        a, b, ref = face(u0, v0, u1, v1)
        B.strip(a, b, 0, 3.55, "wall", 0.10, ref)
        B.strip(a, b, 3.55, 3.85, "wall", 0.16, ref)
        B.strip(a, b, 7.25, 7.5, "trim", 0.13, ref)
        B.strip(a, b, EAVE - 0.65, EAVE, "trim", 0.22, ref)
    # shallow hip roof (photo) + wing pyramidal caps + pavilion pediment
    hip(B, -18, 18, -12.5, 12.5, EAVE, 13.4, inset=6.5)
    hip(B, -17.7, -11.8, 10.8, 13.4, EAVE, 12.45, inset=2.6, over=0.12)
    hip(B, 11.8, 17.7, 10.8, 13.4, EAVE, 12.45, inset=2.6, over=0.12)
    hip(B, -5, 5, -14.2, -11, EAVE - 1.2, 11.6, inset=3.2)
    # pavilion pediment (north face v=14.3)
    a, b, ref = face(-5.2, 14.3, 5.2, 14.3)
    B.poly_on_face(a, b, 0.5, 10.4, [(-0.5, EAVE + 0.7), (0.5, EAVE + 0.7), (0, EAVE + 3.1)], "wall", 0.12, ref)
    B.strip(a, b, EAVE + 0.35, EAVE + 0.72, "trim", 0.18, ref)  # lettered frieze band
    for s in (-1, 1):
        B.g.quad("roof", P(T(s * 5.2, 14.3), EAVE + 0.7), P(T(0, 14.3), EAVE + 3.1),
                 P(T(0, 11.5), EAVE + 3.1), P(T(s * 5.2, 11.5), EAVE + 0.7), u=2, v=1)

    # ---- north facade
    north = face(-18, 12.5, 18, 12.5)
    def tn(u): return (u + 18) / 36
    for u in (-9.6, -7.4, 7.4, 9.6):          # flanking tall windows, 2 upper floors
        tall(B, north, tn(u), 0.95, 4.3, 6.9)
        tall(B, north, tn(u), 0.95, 7.8, 10.15)
    for u in (-9.6, -7.4, 7.4, 9.6):          # ground arched
        a, b, ref = north
        B.arch(a, b, tn(u), 0.95, 0.85, 3.05, "accent", trim=True, ref=ref)
    # wings north face v=13.6: pair tall + small arched attic + ground arch
    for uc in (-14.75, 14.75):
        seg = face(uc - 3.25, 13.6, uc + 3.25, 13.6)
        for t in (0.32, 0.68):
            tall(B, seg, t, 0.9, 4.3, 6.9); tall(B, seg, t, 0.9, 7.8, 10.15)
            a, b, ref = seg
            B.arch(a, b, t, 0.8, 0.85, 3.05, "accent", trim=True, ref=ref)
            B.arch(a, b, t, 0.62, 10.25, 11.05, "accent", trim=True, ref=ref)
    # central pavilion: huge arch window + balustrade, entry arch below
    pav = face(-5.2, 14.3, 5.2, 14.3)
    a, b, ref = pav
    B.arch(a, b, 0.5, 3.1, 5.0, 10.35, "accent", trim=True, ref=ref, mullion=True)
    B.rect(a, b, 0.5, 3.5, 4.55, 5.0, "trim", 0.14, ref)      # balustrade
    for i in range(9):
        B.rect(a, b, 0.36 + i * 0.035, 0.09, 4.58, 4.97, "wall", 0.17, ref)
    B.arch(a, b, 0.5, 3.0, 0.25, 4.15, "accent", trim=True, ref=ref, mullion=True)
    for t in (0.14, 0.86):  # pseudo-Ionic columns flanking entry
        c = T(-5.2 + 10.4 * t, 14.55); B.column(c, 0.30, 0.25, 3.9, "trim", seg=12)
    B.steps(a, b, 0.5, w=4.2, top=0.3, nsteps=3, ref=ref)
    for t in (0.14, 0.86):  # pavilion side tall windows upper
        tall(B, pav, t, 0.8, 7.8, 10.15)

    # ---- east facade: entry pseudo-Doric + windows; west mirrored windows
    for sgn, uu in [(1, 18), (-1, -18)]:
        seg = face(uu, 12.5, uu, -12.5) if sgn > 0 else face(uu, -12.5, uu, 12.5)
        def tv(v, sgn=sgn): return (12.5 - v) / 25 if sgn > 0 else (v + 12.5) / 25
        for v in (-9, -5.5, 5.5, 9):
            tall(B, seg, tv(v), 0.95, 4.3, 6.9); tall(B, seg, tv(v), 0.95, 7.8, 10.15)
            a, b, ref = seg
            B.arch(a, b, tv(v), 0.9, 0.85, 3.05, "accent", trim=True, ref=ref)
        if sgn > 0:
            a, b, ref = seg
            B.door(a, b, tv(0), w=1.5, h0=0.2, h1=3.1, mat="accent", ref=ref, transom_h=0.5)
            for v in (-2.2, 2.2):
                B.window(a, b, tv(v), 0.7, 1.4, 2.9, "accent", trim=True, ref=ref)
                c = T(18.35, v * 0.55); B.column(c, 0.26, 0.2, 3.6, "trim", seg=10)
            B.steps(a, b, tv(0), w=2.6, top=0.25, nsteps=2, ref=ref)
    # ---- south facade + rear door
    south = face(18, -12.5, -18, -12.5)
    for u in (-14, -9.6, -7.4, 7.4, 9.6, 14):
        t = (18 - u) / 36
        tall(B, south, t, 0.95, 4.3, 6.9); tall(B, south, t, 0.95, 7.8, 10.15)
        a, b, ref = south
        B.arch(a, b, t, 0.9, 0.85, 3.05, "accent", trim=True, ref=ref)
    seg = face(5, -14.2, -5, -14.2)
    a, b, ref = seg
    B.door(a, b, 0.5, w=1.6, h0=0.15, h1=3.0, mat="accent", ref=ref, transom_h=0.5)
    for t in (0.2, 0.8):
        tall(B, seg, t, 0.9, 4.3, 6.9); tall(B, seg, t, 0.9, 7.8, 9.6)

    # ---- tower: two open tiers + dome + cupola/spire (photo)
    # lower tier base block emerging from roof
    vol(B, -4.6, 4.6, -4.6, 4.6, 11.8, 13.6, "wall", top=False)
    # corner piers + dark arcade openings each face, lower tier 13.6..17.2
    vol(B, -4.3, 4.3, -4.3, 4.3, 13.6, 18.3, "accent", top=False)
    for (u, v) in [(-4.3, -4.3), (4.3, -4.3), (4.3, 4.3), (-4.3, 4.3)]:
        vol(B, u - 0.75, u + 0.75, v - 0.75, v + 0.75, 13.4, 18.6, "wall")
        # corner turret cap (small dome-ish cone via cylinder taper)
        c = T(u, v)
        B.g.cylinder("roof", [c[0], 18.6, -c[1]], 0.85, 0.9, segments=12, radius_top=0.25)
    for (u0, v0, u1, v1) in [(-4.3, 4.3, 4.3, 4.3), (4.3, -4.3, -4.3, -4.3),
                             (4.3, 4.3, 4.3, -4.3), (-4.3, -4.3, -4.3, 4.3)]:
        a, b, ref = face(u0, v0, u1, v1)
        B.strip(a, b, 17.95, 18.45, "trim", 0.10, ref)
        for t in (0.30, 0.50, 0.70):  # arcade columns
            B.rect(a, b, t, 0.42, 13.6, 18.0, "wall", 0.09, ref)
        B.arch(a, b, 0.5, 1.7, 13.7, 17.9, "accent", trim=False, ref=ref)
    vol(B, -4.9, 4.9, -4.9, 4.9, 18.45, 18.9, "trim")  # tier cornice
    # upper tier smaller 17.8..20.6, arched centre + circular openings
    vol(B, -3.4, 3.4, -3.4, 3.4, 18.9, 21.9, "wall", top=False)
    for (u, v) in [(-3.4, -3.4), (3.4, -3.4), (3.4, 3.4), (-3.4, 3.4)]:
        vol(B, u - 0.55, u + 0.55, v - 0.55, v + 0.55, 18.9, 22.2, "wall")
        c = T(u, v)
        B.g.cylinder("roof", [c[0], 22.2, -c[1]], 0.62, 0.8, segments=10, radius_top=0.18)
    for (u0, v0, u1, v1) in [(-3.4, 3.4, 3.4, 3.4), (3.4, -3.4, -3.4, -3.4),
                             (3.4, 3.4, 3.4, -3.4), (-3.4, -3.4, -3.4, 3.4)]:
        a, b, ref = face(u0, v0, u1, v1)
        B.arch(a, b, 0.5, 1.55, 19.15, 21.55, "accent", trim=True, ref=ref)
        for t in (0.18, 0.82):
            B.disc(a, b, t, 0.62, 21.1, "accent", 0.09, ref=ref)
            B.rect(a, b, t, 0.55, 19.25, 20.35, "accent", 0.07, ref)
    vol(B, -3.85, 3.85, -3.85, 3.85, 21.9, 22.35, "trim")
    # round bell dome (photo) - sphere squashed, centre at tower centre
    c = T(0, 0)
    B.g.sphere("roof", [c[0], 22.3, -c[1]], 3.45, y_scale=0.92, segments=24, rings=12)
    # clock-like circular openings in dome dormers, 4 sides
    for (u0, v0, u1, v1) in [(-1.6, 3.35, 1.6, 3.35), (1.6, -3.35, -1.6, -3.35),
                             (3.35, 1.6, 3.35, -1.6), (-3.35, -1.6, -3.35, 1.6)]:
        a, b, ref = face(u0, v0, u1, v1)
        B.disc(a, b, 0.5, 1.15, 23.25, "accent", 0.10, ref=ref)
    # cupola + spire
    B.g.cylinder("wall", [c[0], 25.15, -c[1]], 0.85, 1.15, segments=12)
    for k in range(4):
        ang = k * math.pi / 2
        cc = T(0.82 * math.cos(ang), 0.82 * math.sin(ang))
        vol(B, 0.82 * math.cos(ang) - 0.16, 0.82 * math.cos(ang) + 0.16,
            0.82 * math.sin(ang) - 0.16, 0.82 * math.sin(ang) + 0.16,
            25.3, 26.05, "accent", top=False)
    B.g.cylinder("roof", [c[0], 26.3, -c[1]], 1.0, TOTAL - 26.3, segments=12, radius_top=0.03)
    return B

def main():
    result = write_model(REF, "Deer Lodge County Courthouse", GERS, build(),
                         [0.76, 0.66, 0.52, 1], [0.42, 0.40, 0.38, 1],
                         [0.15, 0.18, 0.22, 1], EAVE, TOTAL, NOTE, texture="ashlar")
    out = {"ref": REF, "name": "Deer Lodge County Courthouse", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/deer_lodge/78001681/sculpt.py",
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
               "script": f"models/montana/deer_lodge/78001681/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
