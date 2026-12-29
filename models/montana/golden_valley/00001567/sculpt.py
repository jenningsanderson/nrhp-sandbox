#!/usr/bin/env python3
"""MANUAL bespoke model: Slayton Mercantile Co. (00001567), 23 Main St.,
Lavina. Built by hand from nomination Section 7 + Photos PDF exterior
pp.1,3,5,7,9,11 viewed (interiors pp.13-31 also on sheet), NOT the
generic generator. Cache-first; no NPS fetch.

Rooted in matched footprint bounds (east/south edges) but built to text
dimensions: front (east) mass 59x46 ft = 18.0x14.0 m, rear (west) mass
58x30 ft = 17.7x9.1 m, lower and recessed on south/north. FOOTPRINT
PARTIAL MISMATCH: ML polygon also includes a north tab
(x -6.8..-2.0, y 6.5..14.9) -- a low annex/adjacent building visible in
photo p.7, not part of the documented 1910 two-mass building; omitted.
ML height 6.02 m rejected (2-story commercial + parapet in photos).

Evidence: 1910 Western Commercial, two rectangular masses, flat asphalt
roofs, east interior chimneys x2, west x4. Primary east elevation hard
yellow brick; south/north/west red brick. East: plate-glass windows
flank double entry in alcove (later vestibule), green awning full front,
5 evenly spaced 2nd-story double-hung, gray stone sills, flat brick
arches with raised keystones/end voussoirs tying into soldier course
below decorative cornice; soldier course+cornice wrap east+south and
west corners of south bays. Painted sign "SLAYTON MERCANTILE CO." white
on black below 2nd-story windows above awning (east) and across south
parapet. South east bay: 2 segmental-arched single doors at west end of
1st story, small fixed arched window east of them, 5 double-hung above.
South west bay lower/recessed: centered segmental-arched double doors,
small fixed segmental windows either side, segmental double-hung above
(photo p.5: 4 upper). West: segmental entry north side, fixed window
centered high 1st story. North: west bay 3 infilled small arched fixed
1st + 3 segmental double-hung 2nd; east bay 5 infilled 2nd-story.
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
from manual_lib import Builder, write_model, ROOT, P

REF, GERS = "00001567", "95f828d2-5249-4367-a090-a53e082d9952"
# front mass (east), rear mass (west); x east, y north
FX0, FX1, FY0, FY1, FH = -1.9, 16.98, -8.9, 5.1, 8.35
RX0, RX1, RY0, RY1, RH = -19.6, -1.9, -5.4, 3.7, 7.35
NOTE = ("Manual model from nomination Section 7 + photos; two masses to "
        "text dims front 59x46ft rear 58x30ft rooted at footprint "
        "east/south edges; footprint north tab (low annex, photo p.7) "
        "not documented 1910 building, omitted; ML height 6.02m "
        "rejected, front parapet 8.35m/rear 7.35m from 2 stories+photos.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31],
 "photoPagesZoomed": [1, 5, 11],
 "renders": ["public/data/nrhp-enrich/manual-review/00001567-render1.png",
             "public/data/nrhp-enrich/manual-review/00001567-render2.png",
             "public/data/nrhp-enrich/manual-review/00001567-render2-south.png"],
 "evidenceQuotes": [
  "large brick, two-story building is a good example of turn of the 20th century Western commercial architecture",
  "building consists of two rectangular masses connected by one door. The larger (front) portion measures 59 ft x 46 ft, while the rear portion measures 58 ft x 30 ft, and is lower in height",
  "Both sections have flat roofs, the east side containing two interior chimneys, and the west containing four",
  "primary (east) elevation is constructed of hard yellow brick, while the south, north, and west elevations are red brick",
  "plate glass windows flank a double entry door that is set back into an alcove. A green awning extends the length of the front facade",
  "second story has five, evenly-spaced double-hung sash windows. The windows feature gray stone sills",
  "flat brick arch, with raised keystones and end voussoirs. These arches tie into a soldier course directly below a decorative cornice",
  "Painted below the second story windows and above the awning is SLAYTON MERCANTILE CO. in white block lettering with a black background",
  "south elevation east bay: two segmental-arched single door openings at the west end of the first story, small fixed arched window immediately east, five double-hung windows second story",
  "sign panel painted across the parapet on the south: SLAYTON MERCANTILE CO.",
  "west bay of the south elevation is lower in height and recessed; centered segmental-arched double doors, small fixed segmental-arched windows either side, segmental-arched double-hung above",
  "west elevation: one segmental-arched entryway on the north side, fixed-sash window centered high in the first story",
  "north west bay: three small arched fixed-pane windows now in-filled, three double-hung second story; east bay five second-story openings in-filled with brick"],
 "gaps": [
  "FOOTPRINT PARTIAL MISMATCH: ML polygon north tab (approx x -6.8..-2.0, y 6.5..14.9 in footprint-local metres) is a low annex/adjacent building (photo p.7), not in the 1910 two-mass description; omitted from model. Main masses built to text dimensions rooted at footprint east/south edges; ML outline is inflated vs 59x46/58x30 ft.",
  "ML height 6.02 m rejected as incompatible with two commercial stories + parapet; front parapet 8.35 m, rear 7.35 m inferred from photos/door scale.",
  "Only four material slots in writer: east wall = yellow brick texture, red-brick elevations = solid roof-material color, flat roofs/awning/sign bands = dark accent (awning green-black); sign lettering is simplified block geometry, not a texture.",
  "South west-bay upper count 4 from photo p.5 (text wording ambiguous); chimney positions approximate; infilled north windows shown as bricked panels with stone sills."]}

FONT = {  # 3x5 block letters for painted sign
 "S": ["111","100","111","001","111"], "L": ["100","100","100","100","111"],
 "A": ["010","101","111","101","101"], "Y": ["101","101","010","010","010"],
 "T": ["111","010","010","010","010"], "O": ["111","101","101","101","111"],
 "N": ["101","111","111","101","101"], "M": ["101","111","111","101","101"],
 "E": ["111","100","110","100","111"], "R": ["110","101","110","101","101"],
 "C": ["111","100","100","100","111"], "I": ["111","010","010","010","111"],
 " ": ["000"]*5, ".": ["000","000","000","000","010"]}

def sign(B, a, b, text, h0, h1):
    """Black sign band + white block letters on a face."""
    B.poly(a, b, 0.5, 999, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.06) \
        if False else None
    n, L = B.outward(a, b)
    B.strip(a, b, h0, h1, "accent", 0.07)
    cw = min(0.62, (L - 1.2) / (len(text) * 4 - 1) * 3)
    total = len(text) * cw * 4 / 3 - cw / 3
    lh = (h1 - h0) * 0.72; cell_h = lh / 5; cell_w = cw / 3
    for i, ch in enumerate(text):
        glyph = FONT.get(ch, FONT[" "])
        xoff = -total / 2 + i * cw * 4 / 3
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                if bit == "1":
                    t = 0.5 + (xoff + c * cell_w + cell_w / 2) / L
                    hh = h0 + (h1 - h0) * 0.14 + (4 - r) * cell_h
                    B.poly(a, b, t, cell_w * 0.92,
                           [(-.5, hh), (.5, hh), (.5, hh + cell_h * .92),
                            (-.5, hh + cell_h * .92)], "trim", 0.10)

def mass(B, x0, x1, y0, y1, h, east_yellow=False):
    # walls: east face textured yellow (front only), others red solid
    B.box("roof", x0, x1, y0, y1, 0, h - .20)  # red-brick solid base volume
    if east_yellow:
        B.wall([x1, y0], [x1, y1], h, "wall", 0, 0.03)
    B.box("accent", x0 + .25, x1 - .25, y0 + .25, y1 - .25, h - .18, h - .02)  # flat roof
    # parapet cap
    for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                 ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
        B.strip(a, b, h - .22, h, "roof", 0.10)

def cornice(B, a, b, h):
    B.strip(a, b, h - 1.05, h - .82, "roof", 0.14)   # soldier course band
    B.strip(a, b, h - .82, h - .48, "trim", 0.20)   # decorative cornice
    n, L = B.outward(a, b)
    for i in range(int(L / 0.55)):                  # dentils
        B.poly(a, b, (i + .5) / int(L / 0.55), 0.22,
               [(-.5, h - .82), (.5, h - .82), (.5, h - .58), (-.5, h - .58)],
               "roof", 0.23)

def upper_win(B, a, b, t, h0=4.85, h1=6.95, infilled=False):
    if infilled:
        B.poly(a, b, t, 1.02, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "roof", 0.06)
        B.poly(a, b, t, 1.20, [(-.5, h0 - .16), (.5, h0 - .16), (.5, h0 - .02),
               (-.5, h0 - .02)], "trim", 0.09)
        B.arch(a, b, t, 1.02, h1 - .55, h1 + .28, mat="roof", keystone=True)
    else:
        B.rect(a, b, t, 0.98, h0, h1, "accent", mullions=0)
        B.poly(a, b, t, 1.18, [(-.5, h0 - .16), (.5, h0 - .16), (.5, h0 - .02),
               (-.5, h0 - .02)], "trim", 0.10)      # stone sill
        # flat brick arch + keystone above
        B.poly(a, b, t, 1.30, [(-.5, h1 + .04), (.5, h1 + .04), (.5, h1 + .34),
               (-.5, h1 + .34)], "roof", 0.08)
        B.poly(a, b, t, 0.24, [(-.5, h1 + .02), (.5, h1 + .02), (.5, h1 + .48),
               (-.5, h1 + .48)], "trim", 0.11)

def build():
    B = Builder([[RX0, FY0], [FX1, FY0], [FX1, FY1], [RX0, FY1]])
    mass(B, FX0, FX1, FY0, FY1, FH, east_yellow=True)
    mass(B, RX0, RX1, RY0, RY1, RH)
    east = ([FX1, FY0], [FX1, FY1])
    south_f = ([FX0, FY0], [FX1, FY0])
    south_r = ([RX0, RY0], [RX1, RY0])
    north_f = ([FX1, FY1], [FX0, FY1])
    north_r = ([RX1, RY1], [RX0, RY1])
    west = ([RX0, RY1], [RX0, RY0])
    # cornices east+south (wrap), soldier course
    cornice(B, east[0], east[1], FH); cornice(B, south_f[0], south_f[1], FH)
    cornice(B, south_r[0], south_r[1], RH)
    # --- east front: storefront, alcove entry, awning, sign, 5 upper ---
    for cy in (-5.6, -3.4, 1.6, 3.8):   # plate glass flanking entry (center y=-1.9)
        B.rect(east[0], east[1], (cy - FY0) / (FY1 - FY0), 1.95, 0.55, 3.15,
               "accent", mullions=1)
    B.box("accent", FX1 - .15, FX1 + .55, -3.05, -0.75, 0, 3.35)  # vestibule/alcove
    B.door([FX1 + .55, -3.05], [FX1 + .55, -0.75], 0.5, w=1.65, h0=0.05,
           h1=2.75, double=True, transom=True)
    B.roof_quad("accent", ([FX1 + 1.85, FY0 + .25], 2.95), ([FX1 + 1.85, FY1 - .25], 2.95),
                ([FX1 + .05, FY1 - .25], 3.85), ([FX1 + .05, FY0 + .25], 3.85))  # green awning
    sign(B, east[0], east[1], "SLAYTON MERCANTILE CO.", 3.95, 4.72)
    for i in range(5):
        cy = FY0 + 1.9 + i * 2.62
        upper_win(B, east[0], east[1], (cy - FY0) / (FY1 - FY0))
    # --- south front bay: 5 upper, 2 doors west end, small window, parapet sign ---
    sign(B, south_f[0], south_f[1], "SLAYTON MERCANTILE CO.", FH - .48, FH - .02)
    for i in range(5):
        cx = FX0 + 2.6 + i * 3.35
        upper_win(B, south_f[0], south_f[1], (cx - FX0) / (FX1 - FX0))
    for cx in (0.2, 1.75):
        B.arch(south_f[0], south_f[1], (cx - FX0) / (FX1 - FX0), 1.02, 0.05, 2.85)
    B.arch(south_f[0], south_f[1], (3.35 - FX0) / (FX1 - FX0), 0.78, 1.55, 2.75)
    # south front ground floor is largely blank brick in photo p.5 (ghost sign)
    # --- south rear bay: double doors, small fixed, 4 upper segmental ---
    for i in range(4):
        cx = RX0 + 2.7 + i * 4.05
        B.rect(south_r[0], south_r[1], (cx - RX0) / (RX1 - RX0), 0.98, 4.15, 6.05, "accent", mullions=0)
        B.arch(south_r[0], south_r[1], (cx - RX0) / (RX1 - RX0), 0.98, 5.85, 6.28)
    B.arch(south_r[0], south_r[1], 0.5, 1.85, 0.05, 3.05, mat="accent")
    B.poly(south_r[0], south_r[1], 0.5, 0.09, [(-.5, 0.05), (.5, 0.05),
           (.5, 2.85), (-.5, 2.85)], "trim", 0.10)
    for cx in (RX0 + 2.7, RX0 + 5.4, RX1 - 5.4, RX1 - 2.7):
        B.arch(south_r[0], south_r[1], (cx - RX0) / (RX1 - RX0), 0.85, 1.75, 2.85)
    # --- north: infilled east upper x5; rear 3 upper + 3 infilled lower ---
    for i in range(5):
        cx = FX0 + 2.6 + i * 3.35
        upper_win(B, north_f[0], north_f[1], (FX1 - cx) / (FX1 - FX0), infilled=True)
    for i in range(3):
        cx = RX0 + 3.4 + i * 5.2
        B.rect(north_r[0], north_r[1], (RX1 - cx) / (RX1 - RX0), 0.98, 4.15, 6.05, "accent", mullions=0)
        B.arch(north_r[0], north_r[1], (RX1 - cx) / (RX1 - RX0), 0.98, 5.85, 6.28)
        B.arch(north_r[0], north_r[1], (RX1 - cx) / (RX1 - RX0), 0.85, 1.75, 2.85,
               mat="roof")
    # --- west: entry north side, fixed window centered high ---
    B.arch(west[0], west[1], 0.16, 1.15, 0.05, 2.95)
    B.arch(west[0], west[1], 0.55, 0.92, 2.15, 3.25)
    # chimneys: 2 east mass, 4 west mass (positions approximate)
    for cx, cy in [(13.5, 2.5), (4.0, -5.5)]:
        B.chimney(cx, cy, FH - .3, FH + .75, w=0.72, mat="roof")
    for cx, cy in [(-16.5, 1.8), (-11.0, -3.2), (-6.5, 1.8), (-3.6, -3.0)]:
        B.chimney(cx, cy, RH - .3, RH + .70, w=0.68, mat="roof")
    return B

def main():
    result = write_model(REF, "Slayton Mercantile Co.", GERS, build(),
                         [0.82, 0.68, 0.45, 1], [0.62, 0.37, 0.28, 1],
                         [0.14, 0.20, 0.16, 1], FH, FH + 0.75, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "Slayton Mercantile Co.", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/golden_valley/00001567/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": FH, "totalHeightM": FH + 0.75, "heightNote": NOTE,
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
               "footprintMismatch": True,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/golden_valley/00001567/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; documented two masses rooted at footprint east/south edges, undocumented north annex tab omitted and flagged. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
