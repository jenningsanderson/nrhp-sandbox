#!/usr/bin/env python3
"""MANUAL bespoke model: Marcus Daly Memorial Hospital (78001690), Hamilton.
Built by hand from nomination Section 7 + Photos PDF pp.1,3,5 (viewed;
captions pp.2,4,6), NOT the generic generator. Text: 151x43 ft, faces
east, 2 stories on elevated basement, Lewistown red rug-faced brick,
cream pressed-brick basement/quoins, granite foundation, neo-Colonial,
large central east portico, triangular pediment w/ circular window,
4 Corinthian columns 23 ft, granite porch/steps, slightly projecting
end wings w/ pediments + semicircular fan windows, original extension
beyond south wing (solarium, casements, wall above cornice w/ terra
cotta coping), 3 arched portico openings (double doors centre, fixed
glass flanks, fanlights, terra cotta keystones), 3-over-1 double-hung
windows, jack-arch cream lintels 1st floor, hip roof + pediments green
asbestos shingles/copper ridges, central louvred ventilating cupola w/
hip roof, ridge railing, cream frieze + dentilled/bracketed wood
cornice, laundry NW basement projecting west, west ambulance entry.
Photos: portico north of centre (south extension lengthens south arm),
wing pediments are east-face gables with semicircular fan, recessed
bays between wing and portico have large+narrow-pair+large windows per
floor, south extension east face is a big multi-pane solarium grid on
both floors, basement cream brick with windows, quoins at wing corners.
Local coords: u=south(-) to north(+), v=west(-) to east(+), transformed
to footprint plan (building tilted ~4 deg). Overture height 6.94 m is
below the eave implied by 23-ft columns over raised basement: rejected.
Eave 8.6 / hip ridge 11.0 / portico apex 11.6 / cupola 13.2 m inferred.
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
 {'gersId':'98a9bfa9-f18f-4f58-89ad-d46c96b7bab7','version':2,
  'outline':[[-114.1603554,46.2452097],[-114.1603708,46.2453412],[-114.1606024,46.2453283],[-114.1605879,46.2452046],[-114.1605265,46.2452081],[-114.1604967,46.244953],[-114.1604798,46.2449539],[-114.160475,46.2449144],[-114.1603225,46.244925],[-114.1603319,46.2449897],[-114.1603463,46.2451049],[-114.1602637,46.2451096],[-114.160276,46.2452141],[-114.1603554,46.2452097]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model, ROOT

REF, GERS = "78001690", "98a9bfa9-f18f-4f58-89ad-d46c96b7bab7"
EAVE, RIDGE, TOTAL = 8.6, 11.0, 13.2
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5; "
        "151x43ft text vs footprint ~47m long w/ east portico + NW "
        "projection, Overture height 6.94m rejected (23ft columns over "
        "elevated basement), eave 8.6m/ridge 11.0m/cupola 13.2m inferred.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2, 3, 4, 5, 6],
 "photoPagesZoomed": [1, 3, 5],
 "evidenceQuotes": [
  "The two-story structure on elevated basement",
  "The building, 151 ft. by 43 ft., faces east",
  "built of Lewistown red rug-faced brick in slightly varigated colors and rests on a basement of cream-colored, smooth pressed brick. Quoins are of this latter brick, also",
  "neo-colonial style composition has a large central portico on the east with a triangular pediment having a single central circular window in the wooden tympanum",
  "pediment is supported by four pressed steel Corinthian columns, 23 feet high. The porch, its abutment, and the steps are of Montana granite",
  "At the ends of the building on the front, there are slightly projecting wings, each capped with a triangular-pediment having a semi-circular fan window in the center",
  "Three equal-sized arched openings look into the east wall of the portico",
  "central opening has double doors and the flanking openings have large fixed panes of glass. Semicircular fan windows fit within each arch",
  "windows of the building are primarily three-over-one double hung sash",
  "first floor windows feature jack arch lintels of the cream brick, with the keystone of terra cotta",
  "windows in the extension beyond the south wing are casements with metal sash",
  "hip roof & pediments are covered with green asbestos shingles accented by the copper ridges",
  "Centrally located on the main ridge is a ventilating cupola that has wood louvres and a hip roof",
  "entablature features a frieze of the smooth cream brick and a wood cornice with dentils and brackets",
  "wall of the south extension rises above the cornice and has terra cotta coping",
  "laundry is located in the northwest corner of the basement, projecting outward to the west",
  "service ambulance entry on the west"],
 "gaps": [
  "East elevation documented by 3 photos; west/north/south fenestration inferred from text (ambulance entry, laundry projection) and regular bays, labeled inference.",
  "Footprint NW projection (west of north wing) is larger than the text's basement laundry projection alone suggests; modeled full-height as footprint shows, flagged as footprint-vs-text mismatch.",
  "Overture height 6.94 m rejected; heights inferred from 23-ft columns + photo proportions. Green roof from text (photos B/W).",
  "Ridge railing, light standards, wrought-iron railings simplified/omitted at model scale; solarium grid simplified."]}

# local -> plan: u north along long axis, v east
U, V, O = (-0.075, 0.997), (0.997, 0.075), (0.25, -1.9)
def T(u, v): return [O[0] + u * U[0] + v * V[0], O[1] + u * U[1] + v * V[1]]

def vol(B, u0, u1, v0, v1, h0, h1, mat="wall", top=True):
    c = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
    ref = T((u0 + u1) / 2, (v0 + v1) / 2)
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def face(B, u0, v0, u1, v1):
    """Segment + interior ref (toward building centre u=0,v=0 side)."""
    return T(u0, v0), T(u1, v1), T((u0 + u1) / 2 * 0.6, (v0 + v1) / 2 * 0.6)

def hip_roof(B, u0, u1, v0, v1, eave, ridge, inset_u=5.5):
    # ridge along u at v centre; overhang 0.35
    u0, u1, v0, v1 = u0 - 0.35, u1 + 0.35, v0 - 0.35, v1 + 0.35
    vc = (v0 + v1) / 2
    def Q(a, b, c, d): B.g.quad("roof", P(T(*a), a[2]) if len(a) > 2 else P(T(a[0], a[1]), eave),
                                P(T(b[0], b[1]), b[2] if len(b) > 2 else eave),
                                P(T(c[0], c[1]), c[2] if len(c) > 2 else eave),
                                P(T(d[0], d[1]), d[2] if len(d) > 2 else eave), u=4, v=2)
    Q((u0, v1), (u1, v1), (u1 - inset_u, vc, ridge), (u0 + inset_u, vc, ridge))  # east slope
    Q((u1, v0), (u0, v0), (u0 + inset_u, vc, ridge), (u1 - inset_u, vc, ridge))  # west
    B.g.triangle("roof", P(T(u1, v1), eave), P(T(u1, v0), eave), P(T(u1 - inset_u, vc), ridge))
    B.g.triangle("roof", P(T(u0, v0), eave), P(T(u0, v1), eave), P(T(u0 + inset_u, vc), ridge))

def pediment(B, uc, vface, width, eave, apex, depth=2.2, fan=False):
    """East-face triangular pediment (trim tympanum) + roof back to main."""
    a, b, ref = face(B, uc - width / 2, vface, uc + width / 2, vface)
    B.poly_on_face(a, b, 0.5, width, [(-0.5, eave), (0.5, eave), (0, apex)], "trim", 0.10, ref)
    # sloped roof planes back (west) from pediment edges
    for s in (-1, 1):
        B.g.quad("roof", P(T(uc + s * width / 2, vface), eave),
                 P(T(uc, vface), apex), P(T(uc, vface - depth), apex),
                 P(T(uc + s * width / 2, vface - depth), eave), u=2, v=1)
    hc = eave + (apex - eave) * 0.42
    B.disc(a, b, 0.5, 0.85, hc, "accent", 0.16, ref=ref)
    if fan: B.rect(a, b, 0.5, 0.95, hc - 0.48, hc, "trim", 0.18, ref)

def win(B, seg, t, w=1.05, h0=2.7, h1=4.7):
    a, b, ref = seg
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=0, transom=True, ref=ref)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # main block u -16..23 (south wing to north end), v -6.5..6.5
    vol(B, -16, 23, -6.5, 6.5, 0, EAVE)
    # south extension (solarium) u -23..-16, parapet above cornice
    vol(B, -23, -16, -6.5, 6.5, 0, 9.05)
    vol(B, -23.15, -15.85, -6.65, 6.65, 9.05, 9.22, "roof")  # flat roof; coping strip below
    vol(B, -23.18, -15.82, -6.68, 6.68, 8.95, 9.08, "trim", top=False)
    # NW projection from footprint (laundry/north wing westward)
    vol(B, 8.5, 23, -12.8, -6.5, 0, EAVE)
    # cream basement band all around main + extension + NW proj
    for (u0, u1, v0, v1) in [(-23, 23, -6.5, 6.5), (8.5, 23, -12.8, -6.5)]:
        vol(B, u0 - 0.20, u1 + 0.20, v0 - 0.20, v1 + 0.20, 0, 1.9, "trim", top=False)
    # cornice/frieze strips east+west
    for v, s in [(6.5, 1), (-6.5, -1)]:
        a, b, ref = face(B, -16, v, 23, v)
        B.strip(a, b, EAVE - 0.55, EAVE - 0.18, "trim", 0.14, ref)
        B.dentils(a, b, EAVE - 0.18, ref)
    # hip roof over main (not extension), NW proj hip
    hip_roof(B, -16, 23, -6.5, 6.5, EAVE, RIDGE, inset_u=6.0)
    hip_roof(B, 8.5, 23, -12.8, -6.5, EAVE, 10.4, inset_u=3.2)
    # wing pediments east: north wing uc 19, south wing uc -12.5; projecting bays
    for uc in (19.0, -12.5):
        vol(B, uc - 3.6, uc + 3.6, 6.5, 7.05, 1.9, EAVE, top=False)
        pediment(B, uc, 7.05, 7.6, EAVE, 10.95, fan=True)
    # quoins at wing corners (cream strips)
    for uc in (15.4, 22.6, -16.1, -8.9):
        a, b, ref = face(B, uc - 0.3, 7.06, uc + 0.3, 7.06)
        B.strip(a, b, 1.9, EAVE - 0.55, "trim", 0.05, ref)

    # ---- east facade windows (photo pattern)
    east = face(B, -23, 6.5, 23, 6.5)  # t=(u+23)/46
    def te(u): return (u + 23) / 46
    # recessed bays: large, narrow pair, large each side of portico
    for u in (-6.8, 10.8):
        for du, w in [(-2.6, 1.1), (-0.45, 0.55), (0.45, 0.55), (2.6, 1.1)]:
            win(B, east, te(u + du), w, 2.7, 4.7)
            win(B, east, te(u + du), w, 5.5, 7.5)
    # wing windows on projecting bay face v=7.05
    for uc in (19.0, -12.5):
        seg = face(B, uc - 3.6, 7.05, uc + 3.6, 7.05)
        for t in (0.28, 0.72):
            win(B, seg, t, 1.15, 2.7, 4.7); win(B, seg, t, 1.15, 5.5, 7.5)
    # basement windows east
    for u in (-20, -12.5, -6.8, 0, 10.8, 19):
        a, b, ref = face(B, -23, 6.62, 23, 6.62)
        B.window(a, b, te(u), 1.0, 0.45, 1.55, "accent", trim=True, ref=ref)
    # south extension solarium grid east: big multi-pane both floors
    seg = face(B, -22.6, 6.5, -16.4, 6.5)
    for h0, h1 in [(2.45, 4.85), (5.25, 7.65)]:
        a, b, ref = seg
        B.rect(a, b, 0.5, 5.6, h0, h1, "accent", 0.07, ref)
        for i in range(7):
            B.rect(a, b, 0.06 + i * 0.147, 0.09, h0, h1, "trim", 0.10, ref)
        for hh in (h0 + 0.8, h0 + 1.6):
            B.rect(a, b, 0.5, 5.6, hh, hh + 0.09, "trim", 0.10, ref)

    # ---- portico: u -2..9.5, v 6.5..12.3, porch floor 1.9, columns 23ft
    vol(B, -2.2, 9.7, 6.5, 12.3, 0, 1.9, "trim")          # granite porch base
    a, b, ref = face(B, -2.2, 12.3, 9.7, 12.3)
    B.steps(a, b, 0.5, w=3.4, top=1.9, nsteps=6, ref=ref)
    for u in (-1.2, 2.4, 5.1, 8.7):                       # 4 Corinthian columns
        c = T(u, 11.55); B.column(c, 0.34, 1.9, 8.9, "trim", seg=14)
    for u in (-1.9, 9.4):                                 # pilasters at wall
        c = T(u, 6.85); B.column(c, 0.30, 1.9, 8.9, "trim", seg=10)
    vol(B, -2.6, 10.1, 6.2, 12.55, 8.9, 9.45, "trim", top=False)  # entablature
    pediment(B, 3.75, 12.55, 12.7, 9.45, 11.6, depth=6.0)
    # portico back wall: 3 arched openings, centre double doors
    seg = face(B, -2, 6.5, 9.5, 6.5)
    a, b, ref = seg
    for t in (0.18, 0.82):
        B.arch(a, b, t, 1.9, 2.0, 5.1, "accent", trim=True, ref=ref, mullion=True)
    B.arch(a, b, 0.5, 1.9, 3.55, 5.1, "accent", trim=True, ref=ref, mullion=True)
    B.door(a, b, 0.5, w=1.7, h0=1.9, h1=3.5, mat="accent", ref=ref)
    for t in (0.25, 0.5, 0.75):                           # 2nd floor windows behind portico
        win(B, seg, t, 1.25, 5.6, 7.6)
    # railings (simplified top rails)
    for (u0, u1) in [(-2.0, 1.9), (5.6, 9.5)]:
        aa, bb, rr = face(B, u0, 12.25, u1, 12.25)
        B.strip(aa, bb, 2.75, 2.85, "accent", 0.03, rr)

    # ---- cupola on main ridge + ridge railing hint
    vol(B, 2.5, 4.9, -1.2, 1.2, RIDGE - 0.4, 12.15, "trim", top=False)
    for (u0, v0, u1, v1) in [(2.5, 1.2, 4.9, 1.2), (4.9, -1.2, 2.5, -1.2),
                             (4.9, 1.2, 4.9, -1.2), (2.5, -1.2, 2.5, 1.2)]:
        a, b, ref = T(u0, v0), T(u1, v1), T(3.5, 0)
        for t in (0.3, 0.5, 0.7):
            B.rect(a, b, t, 0.5, 11.15, 11.95, "accent", 0.06, ref)
    hip_roof(B, 2.5, 4.9, -1.2, 1.2, 12.15, TOTAL, inset_u=1.1)

    # ---- west facade: ambulance entry + regular windows (inferred)
    west = face(B, 23, -6.5, -23, -6.5)
    for u in range(-20, 22, 4):
        if abs(u - 2) < 3: continue
        t = (23 - u) / 46
        win(B, west, t, 1.05, 2.7, 4.7); win(B, west, t, 1.05, 5.5, 7.5)
    a, b, ref = west
    B.door(a, b, (23 - 2) / 46, w=1.9, h0=0.1, h1=2.6, mat="accent", ref=ref, transom_h=0.5)
    B.steps(a, b, (23 - 2) / 46, w=2.6, top=0.25, nsteps=2, ref=ref)
    # NW projection west + north faces windows
    seg = face(B, 23, -12.8, 8.5, -12.8)
    for t in (0.2, 0.45, 0.7, 0.9):
        win(B, seg, t, 1.05, 2.7, 4.7); win(B, seg, t, 1.05, 5.5, 7.5)
    # north + south ends
    for (u, sgn) in [(23, 1), (-23, -1)]:
        seg = face(B, u, -6.5, u, 6.5) if sgn > 0 else face(B, u, 6.5, u, -6.5)
        for t in (0.25, 0.5, 0.75):
            win(B, seg, t, 1.05, 2.7, 4.7); win(B, seg, t, 1.05, 5.5, 7.5)
    return B

def main():
    result = write_model(REF, "Marcus Daly Memorial Hospital", GERS, build(),
                         [0.55, 0.27, 0.20, 1], [0.25, 0.42, 0.33, 1],
                         [0.14, 0.17, 0.20, 1], EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "Marcus Daly Memorial Hospital", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/ravalli/78001690/sculpt.py",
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
               "script": f"models/montana/ravalli/78001690/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
