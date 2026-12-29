#!/usr/bin/env python3
"""MANUAL bespoke model: St. Joseph's Catholic Mission Church (98001339),
Townsend/Canton. Hand-built from nomination Section 7 + Photos PDF
(18 pp. viewed: 1891 pre-steeple view p.1, 1951/1953 views, 1998 views
to east/northwest/south/west + interiors). NOT the generic generator.
OSM footprint d7eee485 roots it: ~20.9x7.6 m E-W, west vestibule
projection resolved, east sacristy merged into main rectangle.

Evidence: built 1876, moved 2.5 mi east 1952, orientation identical,
faced west. Rectangular wood frame, Colonial, 6-in weatherboarding
(5-in exposure, not beveled) butting corner/fascia boards, rake moldings
in gable ends, concrete foundation (originally stone), gable roof,
cedar shingles (1926), fascia/soffit over projecting rafter tails.
Shed-roofed sacristy projects from rear (east) wall, matching materials;
sacristy windows 6/6: two east, one south; four-panel door south under
narrow shed porch on 4x4 posts. Vestibule+belfry+steeple added to facade
1902: two-story vestibule, beveled siding over sheathing; square belfry
with round-arched openings above vestibule roof; four gables (stylized
wood bas-relief cross in each, peak crosses now gone) from which rises a
four-sided steeple terminating in a large cross. Windows arched front
(west), rectangular sides (north/south), Colonial 9/6 double-hung except
2nd-floor vestibule nine-light fixed; amber/red textured glazing 1926;
plain heads with decorative moldings. Vestibule covers original oversized
four-panel double doors with fanlight; exterior vestibule door on south.
Photos: 3 tall rectangular windows each side elevation; west gable wall
arched windows flanking vestibule; small chimney on rear roof slope
(1891/1953); white-painted siding, dark shingle roof/steeple.
Heights: no Overture height; eave 4.7 m, ridge 7.6, belfry top 9.6,
steeple apex 12.6 + cross inferred from photo proportions (labeled).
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

REF, GERS = "98001339", "d7eee485-0bf3-4e78-bba7-dd740aa965c2"
EAVE, TOTAL = 4.7, 13.3
NOTE = ("Manual model from nomination Section 7 + Photos PDF (1891-1998 "
        "views); OSM footprint 20.9x7.6m roots it (west vestibule "
        "resolved, east sacristy merged in rectangle and sculpted as "
        "lower shed annex within extents), no Overture height, eave "
        "4.7m/ridge 7.6m/steeple apex 12.6m+cross inferred from photos.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": list(range(1, 19)),
 "photoPagesZoomed": [1, 3, 7, 9, 11, 13],
 "renders": ["public/data/nrhp-enrich/manual-review/98001339-render1.png",
             "public/data/nrhp-enrich/manual-review/98001339-render2.png",
             "public/data/nrhp-enrich/manual-review/98001339-render2-west.png"],
 "evidenceQuotes": [
  "constructed St. Joseph's Catholic Mission Church in 1876",
  "moved the church 2.5 miles due east in 1952",
  "rectangular, wood frame building imposing in its simplicity",
  "Before the addition of the belfry and steeple in 1902",
  "Six inch wide weather boarding (not beveled) laid with a 5-inch exposure covers the building's unsheathed frame",
  "The siding butts into comer boards and fascia boards on the sides, and rake moldings in the gable ends",
  "The church is roofed with cedar shingles dating to the building's 1926 golden anniversary",
  "A shed roofed sacristy projects from the rear wall of the church",
  "A vestibule, belfry, and steeple were added to the facade in 1902. The two story vestibule is detailed similar to the original church except the wood siding which is beveled",
  "A square belfry, with round arched openings, rises above the vestibule roof. Surmounting the belfry are four gables from which rise a four-sided steeple",
  "A stylized wood bas relief cross is within each of the gables; crosses mounted at each peak are now gone. The steeple terminates with a large a large cross",
  "Windows in the church take two forms: arched on the front (west) and rectangular on the sides (north and south). They are Colonial Style nine-over-six, double-hung sash (except the second floor vestibule which is a nine-light fixed sash)",
  "The clear glazing was replaced with amber and red textured lights in 1926",
  "The vestibule now covers the original oversized four-panel double doors. Above the doors is a fan light with radiating muntins. The exterior door into the vestibule is on the south side",
  "The sacristy windows are six-over-six, double-hung sash: two on the east side and one on the south side. A four-panel wood door accesses the sacristy on the south. A narrow, shed roofed porch covers the entrance"],
 "gaps": [
  "1891 photo p.1 predates 1902 vestibule/belfry/steeple (cross only at gable peak): photo-synthesis 'disagree' is temporal, not a mismatch. Modeled with 1902 tower as in 1951/1953/1998 photos and text.",
  "Footprint merges east sacristy into the main rectangle (no east projection); sacristy sculpted as lower shed-roof annex within the eastern footprint extents, nave gable shortened accordingly - flagged.",
  "No Overture height; eave/ridge/belfry/steeple heights inferred from photo proportions. White siding + dark shingles from B/W photos (weathered unpainted in 1998 views; modeled painted white as 1950s views).",
  "Side window count 3 per side from photos; exact spacing inferred. Amber/red glazing represented by dark accent glass (no photo textures)."]}

# plan: x east (rear/sacristy +x), y north; front/vestibule west (-x)
NX0, NX1, NY = -8.8, 6.9, 3.75      # nave
VX0, VX1, VY = -11.0, -8.8, 1.55    # vestibule projection (footprint)
RIDGE = 7.6

def cross(B, x, y, h0, h=0.95, w=0.55):
    B.box("trim", x - .045, x + .045, y - .045, y + .045, h0, h0 + h)
    B.box("trim", x - .045, x + .045, y - w / 2, y + w / 2,
          h0 + h * .62, h0 + h * .62 + .09)

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # --- nave + concrete foundation
    B.box("wall", NX0, NX1, -NY, NY, 0, EAVE)
    B.box("trim", NX0 - .1, NX1 + .1, -NY - .1, NY + .1, 0, 0.55)
    # corner boards + fascia (trim strips)
    for x in (NX0, NX1):
        for y in (-NY, NY):
            B.box("trim", x - .09, x + .09, y - .09, y + .09, 0.4, EAVE)
    for a, b in [([NX0, NY], [NX1, NY]), ([NX1, -NY], [NX0, -NY])]:
        B.strip(a, b, EAVE - .22, EAVE, "trim", 0.08)
    # gable roof, ridge E-W; west gable wall visible flanking vestibule
    B.gable(NX0, NX1, -NY, NY, EAVE, RIDGE, axis="x", over=0.38)
    # small chimney on rear (east) slope, photos 1891/1953
    B.chimney(4.6, 0.0, RIDGE - .5, RIDGE + .85, w=0.55, mat="roof")

    # --- sacristy: lower shed annex within eastern footprint extents
    SX0, SX1, SY = NX1, 9.85, 2.55
    B.box("wall", SX0, SX1, -SY, SY, 0, 3.15)
    B.box("trim", SX0 - .1, SX1 + .1, -SY - .1, SY + .1, 0, 0.5)
    # shed roof sloping down eastward
    B.roof_quad("roof", ([SX0 - .15, -SY - .3], 3.95), ([SX0 - .15, SY + .3], 3.95),
                ([SX1 + .35, SY + .3], 3.15), ([SX1 + .35, -SY - .3], 3.15))
    # sacristy windows: two east, one south; door south + shed porch on posts
    east = ([SX1, SY], [SX1, -SY])
    for t in (0.3, 0.7):
        B.rect(east[0], east[1], t, 0.8, 1.35, 2.75, "accent", mullions=1)
    south_s = ([SX1, -SY], [SX0, -SY])
    B.rect(south_s[0], south_s[1], 0.28, 0.8, 1.35, 2.75, "accent", mullions=1)
    B.door(south_s[0], south_s[1], 0.72, w=0.95, h0=0.45, h1=2.5, transom=False)
    B.roof_quad("roof", ([7.15, -SY], 3.05), ([8.75, -SY], 3.05),
                ([8.75, -SY - 1.05], 2.72), ([7.15, -SY - 1.05], 2.72))
    for x in (7.3, 8.6):
        B.column(x, -SY - 0.92, 0, 2.72, r=0.07, mat="trim", square=True)
    B.steps(south_s[0], south_s[1], 0.72, w=1.3, top=0.45, n=3)

    # --- side windows: 3 tall rectangular 9/6 each side (photos)
    for a, b in [([NX0, NY], [NX1, NY]), ([NX1, -NY], [NX0, -NY])]:
        for t in (0.24, 0.5, 0.76):
            B.rect(a, b, t, 0.95, 1.55, 3.85, "accent", mullions=2)
    # west gable wall: arched windows flanking vestibule + arched attic light
    west = ([NX0, -NY], [NX0, NY])
    for t in (0.16, 0.84):
        B.arch(west[0], west[1], t, 0.9, 1.5, 3.9)
    # east gable wall (above sacristy): small rectangular window, inferred
    B.rect([NX1, NY], [NX1, -NY], 0.5, 0.8, 5.1, 6.3, "accent", mullions=1)

    # --- 1902 vestibule (2-story) + belfry + four gables + steeple + cross
    B.box("wall", VX0, VX1, -VY, VY, 0, 6.55)
    B.box("trim", VX0 - .1, VX1 + .1, -VY - .1, VY + .1, 0, 0.55)
    for x in (VX0, VX1):
        for y in (-VY, VY):
            B.box("trim", x - .08, x + .08, y - .08, y + .08, 0.4, 6.55)
    # vestibule roof: shallow hip/gable cap under belfry (photo: gabled)
    B.gable(VX0, VX1, -VY, VY, 6.55, 7.35, axis="x", over=0.3)
    vwest = ([VX0, -VY], [VX0, VY])
    # west face: arched double door + fanlight below, 9-light fixed above
    B.arch(vwest[0], vwest[1], 0.5, 1.35, 0.45, 3.15)
    B.poly(vwest[0], vwest[1], 0.5, 0.07, [(-.5, 0.45), (.5, 0.45),
           (.5, 2.75), (-.5, 2.75)], "trim", 0.095)
    B.rect(vwest[0], vwest[1], 0.5, 1.0, 4.35, 5.95, "accent", mullions=2)
    # south vestibule door (text) + small arched window north, inferred
    vsouth = ([VX1, -VY], [VX0, -VY])
    B.door(vsouth[0], vsouth[1], 0.5, w=0.95, h0=0.45, h1=2.55, transom=False)
    B.steps(vsouth[0], vsouth[1], 0.5, w=1.3, top=0.45, n=3)
    B.arch([VX0, VY], [VX1, VY], 0.5, 0.8, 1.6, 3.6)
    B.rect(vsouth[0], vsouth[1], 0.5, 0.8, 4.35, 5.8, "accent", mullions=1)

    # square belfry with round-arched openings on 4 faces
    bx, by, bs = (VX0 + VX1) / 2, 0.0, 0.95
    B.box("wall", bx - bs, bx + bs, by - bs, by + bs, 7.0, 9.35)
    B.box("trim", bx - bs - .14, bx + bs + .14, by - bs - .14, by + bs + .14,
          9.35, 9.58)
    faces = [([bx - bs, -bs], [bx - bs, bs]), ([bx + bs, bs], [bx + bs, -bs]),
             ([bx - bs, bs], [bx + bs, bs]), ([bx + bs, -bs], [bx - bs, -bs])]
    for a, b in faces:
        B.arch(a, b, 0.5, 0.85, 7.75, 9.05)
    # four gables at belfry top with bas-relief crosses (trim discs/crosses)
    for a, b in faces:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        B.g.triangle("wall", P(a, 9.58), P(b, 9.58),
                     P([bx + (mx - bx) * 0.55, by + (my - by) * 0.55], 10.35))
        B.disc(a, b, 0.5, 0.42, 9.82, "trim", off=0.1, seg=10)
    # four-sided steeple (dark shingles) + large cross
    B.g.cone("roof", [bx, 9.85, -by], 1.28, 2.75, segments=4)
    cross(B, bx, by, 12.35, h=0.95)
    return B

def main():
    result = write_model(REF, "St. Joseph's Catholic Mission Church", GERS,
                         build(), [0.92, 0.90, 0.85, 1], [0.23, 0.22, 0.21, 1],
                         [0.35, 0.20, 0.14, 1], EAVE, TOTAL, NOTE,
                         texture="clapboard")
    out = {"ref": REF, "name": "St. Joseph's Catholic Mission Church",
           "manual": True, "method": "manual-bespoke",
           "script": f"models/montana/broadwater/98001339/sculpt.py",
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
               "script": f"models/montana/broadwater/98001339/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
