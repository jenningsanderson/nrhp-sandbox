#!/usr/bin/env python3
"""MANUAL bespoke model: Hawthorne Grade School (87002304), Butte.
Built by hand from nomination Section 7 + Photos PDF pp.1,3,5,7,9,11,13
viewed (captions pp.2,4,6,8,10,12,14), NOT the generic generator.
OSM footprint f6d72a77 roots it: 1917 block west (west facade ~46 m,
depth to x~13) plus 1958 V-shaped rear wings radiating NE/SE.

Evidence: one-story U-shaped Collegiate Gothic, flat roof, concrete
foundation, polychromated brick veneer, sandstone + white terra cotta
trim. West facade main entrance, recessed entry flanked by towers
with mock crenellation: south tower three 1/1 windows (upper half
covered with wood), north tower taller, vents on three sides,
sandstone crenelated top + scuppers. Two wooden doors with 3-light
windows, Tudor arch with carved sandstone + "Hawthorne School" panel,
four 1/1 windows above arch, four sandstone quatrefoils, divided
crenellation. West bays divided by brick pilaster strips; bays
closest to entry two sets of three 1/1 windows in sandstone trim with
carved panels above; end bays white terra cotta + diamond brick
detailing, raised parapet. North/south facades: two sets of six 6/6
windows, single 6/6 at either end. Tall brick chimney, two white
terra cotta bands, diamond detailing, concrete cap. 1958 rear
extensions radiate from central gymnasium (V-shape), one-story
concrete block faced with brick, row of five 2-light windows under
flat-roof eaves, glass-door entrances at junctions. Gym 40x60 ft.
Photos confirm dark brick, light trim, octagonal north tower with
louver vents, shorter south turret, tall chimney behind entry/south
portion, large transomed window groups flanking entry.
Heights: ML/Overture 7.59 m approx tower/parapet scale; parapet
5.6 m, south tower 7.0 m, north tower 8.6 m, chimney 12.2 m inferred
from photos (labeled). Name lettering not modeled as text geometry.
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

REF, GERS = "87002304", "f6d72a77-7c1f-47a6-bfc9-1ff6cceade22"
EAVE, TOTAL = 5.6, 12.2
NOTE = ("Manual model from nomination Section 7 + Photos PDF pp.1,3,5,9,11; "
        "OSM footprint roots it (1917 west block + 1958 V wings), ML height "
        "7.59m approx tower scale, parapet 5.6m/north tower 8.6m/chimney "
        "12.2m inferred from photos.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
 "photoPagesZoomed": [1, 5, 9, 11],
 "renders": ["public/data/nrhp-enrich/manual-review/87002304-render1.png",
             "public/data/nrhp-enrich/manual-review/87002304-render2.png",
             "public/data/nrhp-enrich/manual-review/87002304-render2-north.png"],
 "evidenceQuotes": [
  "one-story, U-shaped, Collegiate Gothic style structure with a flat roof and concrete foundation",
  "original 1917 building is polychromated brick veneer with sandstone and white terra cotta trim",
  "west facade has the main entrance with a recessed entry flanked by towers with mock-crenelated towers",
  "south tower contains three 1/1 double-hung windows, one in each bay of the tower",
  "north tower is taller than the south tower and contains vents on three sides, has a sandstone crenelated top with sandstone scuppers",
  "Within the entry recession are two wooden doors with 3-light windows. A Tudor arch with carved sandstone detailing and a panel with the name \"Hawthorne School\" marks the entry",
  "Above the arch are four 1/1 double-hung windows. Above that are four sandstone quatrefoils topped with a divided crenellation",
  "west facade is divided symmetrically into bays by brick pilaster strips",
  "Within the bays closest to the entry are two sets of three 1/1 double-hung windows surrounded by sandstone trim",
  "White terra cotta and diamond-shaped brick detailing and raised parapet trim characterize the bays at the north and south end of the west facade",
  "north and south facades of the 1917 portion of the school have two sets of six 6/6 light double hung windows",
  "tall brick chimney extends from the structure which has two white terra cotta bands, white terra cotta diamond-shaped detailing and a concrete cap",
  "In 1958, two rear extensions were added",
  "additions radiate out from the central gymnasium giving the school a V-shape",
  "additions are one-story, concrete block structures faced with brick. A row of five 2-light windows run under the eaves of flat roofs"],
 "gaps": [
  "U-shaped plan modeled as solid 1917 block within footprint (courtyard/gym interior not visible from outside; east gym wall + wing junctions modeled). Chimney plan position inferred from photos (behind entry, south of centre).",
  "West window groups: text two sets of three per entry bay vs photos showing larger transomed groups; modeled five-light groups with transom panels as photographed, counts approximate.",
  "1958 wing window rows modeled six per long face (text row of five 2-light; photo p.11 shows longer ribbon on north wing).",
  "ML height 7.59 m retained only as tower-scale check; parapet 5.6 m / north tower 8.6 m / chimney 12.2 m inferred. Dark polychrome brick + white trim from text/photos; name panel modeled without lettering."]}

X0, X1, Y0, Y1 = -22.4, 12.8, -23.8, 22.8   # 1917 block
EY = -0.5                                   # entry centre (photo, near centre)

def crenellate(B, a, b, h, spacing=1.9):
    n, L = B.outward(a, b)
    count = max(2, int(L / spacing))
    for i in range(count):
        t = (i + 0.5) / count
        B.poly(a, b, t, 0.62, [(-.5, h), (.5, h), (.5, h + 0.30), (-.5, h + 0.30)],
               "trim", 0.14)

def win_group(B, a, b, ts, w=1.05, h0=1.55, h1=4.15, transom=True):
    for t in ts:
        B.rect(a, b, t, w, h0, h1, "accent", mullions=0)
    if transom and ts:
        t0, t1 = min(ts), max(ts)
        n, L = B.outward(a, b)
        B.poly(a, b, (t0 + t1) / 2, (t1 - t0) * L + w + 0.3,
               [(-.5, h1 + 0.08), (.5, h1 + 0.08), (.5, h1 + 0.62),
                (-.5, h1 + 0.62)], "trim", 0.06)
        for t in ts:
            B.rect(a, b, t, w, h1 + 0.14, h1 + 0.56, "accent", mullions=0)

def diamond(B, a, b, t, hc, size=0.85, mat="trim"):
    B.poly(a, b, t, size, [(0, hc + size / 2), (0.5, hc), (0, hc - size / 2),
                           (-0.5, hc)], mat, 0.09)

def tower(B, cx, cy, r, h, north=True):
    B.g.cylinder("wall", [cx, 0, -cy], r, h, segments=8)
    B.g.cylinder("trim", [cx, h - 0.55, -cy], r + 0.16, 0.55, segments=8)
    for k in range(8):   # crenellation blocks + scuppers on north tower
        ang = k * math.pi / 4 + math.pi / 8
        x, y = cx + (r + 0.05) * math.cos(ang), cy + (r + 0.05) * math.sin(ang)
        B.g.box("trim", [x, h + 0.21, -y], [0.55, 0.42, 0.55], yaw=-ang)
    # faces toward west / NW / SW: vents (north) or windows (south)
    for ang_deg in (180, 135, 225):
        ang = math.radians(ang_deg)
        fx, fy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        tx, ty = -math.sin(ang), math.cos(ang)
        a = [fx - tx * 0.55, fy - ty * 0.55]; b = [fx + tx * 0.55, fy + ty * 0.55]
        if north:
            for i in range(3):
                B.poly(a, b, 0.5, 0.62, [(-.5, h - 2.15 + i * 0.42),
                                         (.5, h - 2.15 + i * 0.42),
                                         (.5, h - 1.92 + i * 0.42),
                                         (-.5, h - 1.92 + i * 0.42)], "accent", 0.10)
            B.rect(a, b, 0.5, 0.6, 1.7, 3.1, "accent", mullions=0)
        else:
            B.rect(a, b, 0.5, 0.68, 2.1, 4.3, "accent", mullions=0)
            B.poly(a, b, 0.5, 0.68, [(-.5, 3.25), (.5, 3.25), (.5, 4.3),
                                     (-.5, 4.3)], "trim", 0.10)  # wood-covered upper half

def wing(B, poly):
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        B.wall(a, b, 4.6, "wall", 0.0)
        B.strip(a, b, 4.6, 4.85, "trim", 0.10)
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        B.g.triangle("roof", P([cx, cy], 4.78), P(a, 4.78), P(b, 4.78), normal=[0, 1, 0])
    # row of 2-light windows under eaves on the two long faces
    for i in (0, 2):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        for k in range(6):
            B.rect(a, b, 0.14 + k * 0.145, 1.25, 2.05, 3.85, "accent", mullions=1)

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # 1917 block, concrete foundation, flat roof behind parapet
    B.box("wall", X0, X1, Y0, Y1, 0, EAVE - 0.35)
    B.box("trim", X0 - 0.12, X1 + 0.12, Y0 - 0.12, Y1 + 0.12, 0, 0.85)
    B.box("roof", X0 + 0.3, X1 - 0.3, Y0 + 0.3, Y1 - 0.3, EAVE - 0.5, EAVE - 0.32)
    west = ([X0, Y0], [X0, Y1]); north = ([X0, Y1], [X1, Y1])
    south = ([X1, Y0], [X0, Y0]); east = ([X1, Y1], [X1, Y0])
    for a, b in (west, north, south, east):
        B.strip(a, b, EAVE - 0.35, EAVE, "wall", 0.02)   # parapet
    for a, b in (west, north, south):
        B.strip(a, b, EAVE - 0.32, EAVE, "trim", 0.13)
        crenellate(B, a, b, EAVE)
    # tall chimney behind entry, south of centre (photos)
    B.box("wall", 0.1, 1.9, -7.9, -6.1, EAVE - 1, TOTAL)
    for h in (10.55, 11.45):
        B.box("trim", -0.02, 2.02, -8.02, -5.98, h, h + 0.34)
    B.box("trim", -0.08, 2.08, -8.08, -5.92, TOTAL - 0.28, TOTAL)
    diamond(B, [0.1, -6.1], [1.9, -6.1], 0.5, 9.4, 0.8)
    # entry towers flanking recessed west entry
    tower(B, X0 + 0.55, EY + 3.55, 2.05, 8.6, north=True)
    tower(B, X0 + 0.55, EY - 3.55, 1.85, 7.0, north=False)
    # recessed entry bay proud of west face between towers
    B.box("wall", X0 - 0.55, X0 + 0.7, EY - 2.15, EY + 2.15, 0, 6.35)
    entry = ([X0 - 0.55, EY - 2.15], [X0 - 0.55, EY + 2.15])
    B.arch(entry[0], entry[1], 0.5, 2.15, 0.35, 3.35)          # Tudor arch
    B.door(entry[0], entry[1], 0.5, w=1.75, h0=0.3, h1=2.75,
           double=True, transom=False)
    B.poly(entry[0], entry[1], 0.5, 2.9, [(-.5, 3.55), (.5, 3.55),
                                          (.5, 4.25), (-.5, 4.25)], "trim", 0.10)
    for i, dy in enumerate((-1.35, -0.45, 0.45, 1.35)):        # 4 windows above
        t = (EY + dy - (EY - 2.15)) / 4.3
        B.rect(entry[0], entry[1], t, 0.68, 4.45, 5.75, "accent", mullions=0)
        B.disc(entry[0], entry[1], t, 0.42, 6.08, "trim", off=0.10, seg=10)
    crenellate(B, entry[0], entry[1], 6.35, spacing=0.95)
    B.steps(entry[0], entry[1], 0.5, w=2.6, top=0.3, n=2)
    # west facade: pilasters, transomed groups, end-bay diamonds/dots
    L = Y1 - Y0
    def WT(y): return (y - Y0) / L
    for y in (-16.5, -6.2, 5.2, 15.5):
        B.poly(west[0], west[1], WT(y), 0.55, [(-.5, 0.85), (.5, 0.85),
                                               (.5, EAVE - 0.3), (-.5, EAVE - 0.3)],
               "trim", 0.09)
    for cy in (EY + 10.6, EY - 10.6):
        win_group(B, west[0], west[1], [WT(cy + d) for d in (-3.0, -1.5, 0, 1.5, 3.0)])
        B.poly(west[0], west[1], WT(cy), 5.6, [(-.5, 4.95), (.5, 4.95),
                                               (.5, 5.35), (-.5, 5.35)], "trim", 0.06)
    for cy in (19.3, -20.3):
        diamond(B, west[0], west[1], WT(cy), 4.55, 0.95)
        B.rect(west[0], west[1], WT(cy), 0.95, 1.7, 3.9, "accent", mullions=0)
        for dy in (-2.2, 2.2):
            B.poly(west[0], west[1], WT(cy + dy), 0.34,
                   [(-.5, 3.5), (.5, 3.5), (.5, 3.84), (-.5, 3.84)], "trim", 0.09)
    # north/south facades: two sets of six + single at ends
    for a, b, flip in ((north, None, False), (south, None, True)):
        seg = a; segL = X1 - X0
        def XT(x, flip=flip): return (X1 - x) / segL if flip else (x - X0) / segL
        for cx in (-13.5, 1.5):
            win_group(B, seg[0], seg[1],
                      [XT(cx + d) for d in (-3.4, -2.05, -0.7, 0.7, 2.05, 3.4)],
                      w=1.0)
        for x in (-20.3, 10.6):
            B.rect(seg[0], seg[1], XT(x), 1.0, 1.55, 4.15, "accent", mullions=0)
            diamond(B, seg[0], seg[1], XT(x), 4.85, 0.7)
    # east gym wall: high windows + junction glass doors
    for y in (-8, -4, 0, 4, 8):
        B.rect(east[0], east[1], (Y1 - y) / (Y1 - Y0), 1.3, 3.1, 4.9,
               "accent", mullions=1)
    for y in (14.5, -15.5):
        B.door(east[0], east[1], (Y1 - y) / (Y1 - Y0), w=1.7, h0=0.1, h1=2.7,
               double=True, transom=True)
    # 1958 V wings from footprint polygons
    wing(B, [[13.1, 13.5], [27.7, 28.1], [16.9, 38.8], [0.4, 22.2]])
    wing(B, [[1.7, -24.0], [17.7, -39.3], [26.4, -30.4], [13.3, -17.8]])
    return B

def main():
    result = write_model(REF, "Hawthorne Grade School", GERS, build(),
                         [0.42, 0.27, 0.22, 1], [0.38, 0.37, 0.35, 1],
                         [0.18, 0.22, 0.26, 1], EAVE, TOTAL, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "Hawthorne Grade School", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/silver_bow/87002304/sculpt.py",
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
               "script": f"models/montana/silver_bow/87002304/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
