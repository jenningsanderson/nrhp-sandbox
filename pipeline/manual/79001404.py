#!/usr/bin/env python3
"""MANUAL bespoke model: Hauser Mansion (79001404), 720 Madison Ave.,
Helena. Built by hand from nomination Section 7 + Photos PDF p.1
viewed (p.2 caption; view looking northwest, Apr 1977, trees heavily
obscure), NOT the generic generator. Overture/OSM footprint
w776411731 (24.9x19.2 m, axis-aligned) roots it: east front to
Madison, north to Stuart St.

Evidence: 1885, stately 2-story red brick, steep gable+hip wood-
shingled roof containing attic (6 attic rooms), full dressed-granite
basement partially raised, ~3,000 sq ft/floor. East front: 9 steps
to entry porch set between square SE turret and rectangular NE front
parlor projection; wooden north porch alongside parlor terminating
in dining-room bay projection. Windows wood 1/1 squared heads in
brick arches, stone trim; parlor east triple (center wider) with
stained-glass transoms, basement triple below ~half height, 2nd-floor
front pairs in arched openings, attic square-headed fixed small-pane
(group of 4 in gable above entry: 2 tall center + flanking smaller).
Main entry paired paneled oak doors, stained-glass transom + vertical
lights. Stone window trim, brick mouldings, dormers, ornate chimney
pots. One-story brick carriage house behind (west) is a separate
building, not in footprint, NOT modeled.
Heights: no Overture height; eave 8.4 m (raised basement+2 stories),
ridge 13.0 m, turret cap 12.6 m inferred from text+photo (labeled).
"""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model, ROOT

REF, GERS = "79001404", "2edb67ba-7167-49d5-b21a-ebe6c2cd312f"
EAVE, RIDGE = 8.4, 13.0
NOTE = ("Manual model from nomination Section 7 + photo p.1; Overture/OSM "
        "footprint w776411731 roots it, no Overture height so eave 8.4m "
        "(raised granite basement+2 stories) / ridge 13.0m / SE turret "
        "12.6m inferred from text+photo proportions.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2],
 "photoPagesZoomed": [1],
 "renders": ["public/data/nrhp-enrich/manual-review/79001404-render1.png",
             "public/data/nrhp-enrich/manual-review/79001404-render2.png",
             "public/data/nrhp-enrich/manual-review/79001404-render2-north.png"],
 "evidenceQuotes": [
  "stately two-story red brick structure has a steep gable and hip roof containing an attic",
  "full basement of dressed granite partially raised above grade to allow for basement windows",
  "approximate square footage of the building is 3,000 square feet on each of the two floors",
  "building faces to the east on Madison Avenue. Access is gained by a flight of nine steps leading to the entry porch",
  "square turret on the southeast corner of the building and the porch is set between this turret and the rectangular projection of the front parlor located on the northeast",
  "Another wooden porch is located on the north side of the building alongside the front parlor and terminates in the dining room bay projection",
  "windows are wood double-hung units of 1/1 lights with squared heads",
  "tall windows of the front parlor on the east are in a group of three units. The center unit is wider",
  "windows on the second floor of the front facade are grouped in pairs of two. They have no transom lights but are set in arched openings",
  "group of four windows in the gable above the entry where there are two tall central windows having flanking smaller windows",
  "main entry has two large paneled oak doors with a rectangular stained glass transom",
  "stone window trim, brick mouldings, stained glass, leaded and frosted glass, and a steep wood shingled combination and gable roof",
  "crowned with ornate chimney pots",
  "one-story brick carriage house is loacted behind the house"],
 "gaps": [
  "Single 1977 photo, bare trees heavily obscure facade/roof; fenestration of south/west/north elevations largely from text + footprint, counts inferred and labeled.",
  "No Overture height and no dimensions in text; eave 8.4 m / ridge 13.0 m / turret 12.6 m inferred from raised basement + 2 stories + attic and photo proportions.",
  "Footprint SE corner is chamfered in OSM although text says square turret; turret built square and proud, chamfer not reproduced. West footprint wing treated as rear kitchen/servants wing; separate 1-story carriage house behind not modeled (not in footprint).",
  "Stained/leaded glass flat accent; ornate chimney pots simplified to capped stacks; porch woodwork/balustrade simplified."]}

def win(B, a, b, t, w, h0, h1, arch=False):
    if arch:
        B.arch(a, b, t, w + 0.28, h0, h1, keystone=True)
    else:
        B.rect(a, b, t, w, h0, h1, "accent", mullions=0)

def dormer(B, cx, cy, facing):
    """Gabled dormer; facing = outward plan direction ('E','S','N','W')."""
    if facing in "EW":
        s = 1 if facing == "E" else -1
        B.box("wall", cx - .85, cx + .85, cy - .8, cy + .8, 8.6, 10.15)
        B.gable(cx - 1.0, cx + 1.0, cy - .95, cy + .95, 10.15, 11.05,
                axis="x", over=0.05)
        a, b = [cx + s * .86, cy - .8], [cx + s * .86, cy + .8]
        win(B, a, b, 0.5, 0.85, 8.95, 10.0)
    else:
        s = 1 if facing == "N" else -1
        B.box("wall", cx - .8, cx + .8, cy - .85, cy + .85, 8.6, 10.15)
        B.gable(cx - .95, cx + .95, cy - 1.0, cy + 1.0, 10.15, 11.05,
                axis="y", over=0.05)
        a, b = [cx - .8, cy + s * .86], [cx + .8, cy + s * .86]
        win(B, a, b, 0.5, 0.85, 8.95, 10.0)

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # --- massing blocks inside OSM footprint extents
    B.box("wall", -9.0, 9.8, -8.8, 8.0, 0, EAVE)            # main block
    B.box("wall", 9.8, 11.3, -2.8, 8.1, 0, EAVE)            # NE parlor proj.
    B.box("wall", -4.0, 3.2, 8.0, 9.5, 0, EAVE)             # N dining bay
    B.box("wall", -13.6, -9.0, -3.4, 4.0, 0, 7.4)           # W rear wing
    B.box("wall", 6.0, 9.95, -9.7, -5.6, 0, 10.0)           # SE square turret
    # raised dressed-granite basement band
    for (x0, x1, y0, y1) in [(-9.08, 9.88, -8.88, -8.72), (-9.08, 11.38, 7.92, 8.18),
                             (11.22, 11.38, -2.8, 8.1), (5.92, 10.03, -9.78, -9.62),
                             (-13.68, -9.0, -3.48, -3.32), (-4.08, 3.28, 9.42, 9.58)]:
        B.box("trim", x0, x1, y0, y1, 0, 1.55)
    # stone string course at 2nd-floor sill level, east+south
    B.box("trim", 9.7, 11.4, -2.9, 8.2, 5.25, 5.45)
    B.box("trim", -9.1, 6.0, -8.9, -8.7, 5.25, 5.45)
    # --- roofs: steep hip main + cross gables + turret pyramid cap
    B.hip(-9.35, 11.6, -9.1, 8.35, EAVE, RIDGE, inset=4.4, over=0.0)
    B.gable(3.5, 11.55, -0.2, 5.6, EAVE + .05, 12.4, axis="x", over=0.05)  # parlor gable E
    B.gable(-13.85, -8.8, -3.65, 4.25, 7.4, 10.1, axis="x", over=0.0)      # west wing
    B.hip(5.75, 10.2, -9.95, -5.35, 10.0, 12.6, inset=2.1, over=0.0)       # turret cap
    B.box("trim", 5.85, 10.1, -9.85, -5.45, 9.72, 10.02)                   # turret cornice
    # gable dormer above entry porch (group of 4 attic windows, text)
    B.box("wall", 8.3, 10.2, -5.45, -2.95, 8.4, 10.25)
    B.gable(8.15, 10.35, -5.6, -2.8, 10.25, 11.15, axis="x", over=0.0)
    dormer(B, -3.0, -7.3, "S"); dormer(B, 2.5, -7.3, "S")
    dormer(B, -0.5, 7.6, "N"); dormer(B, -11.5, 2.6, "N")
    # chimneys with pots (8 fireplaces; 3 stacks visible/inferred)
    for cx, cy, top in [(-6.5, 0.5, 13.1), (1.5, -3.5, 13.0), (5.0, 4.5, 12.9)]:
        B.chimney(cx, cy, 8.5, top, w=0.95)
        for dx in (-0.24, 0.24):
            B.column(cx + dx, cy, top, top + 0.42, r=0.13, mat="trim")
    # --- east front: parlor triple, pairs above, basement triple
    east = ([11.3, -2.8], [11.3, 8.1])
    for cy, w in [(1.2, .95), (2.7, 1.35), (4.2, .95)]:       # parlor triple+transom
        t = (cy + 2.8) / 10.9
        win(B, east[0], east[1], t, w, 2.15, 4.75, arch=True)
        win(B, east[0], east[1], t, w, 4.85, 5.2)
        win(B, east[0], east[1], t, w * .85, 0.35, 1.35)     # basement
    for cy in (0.9, 2.1, 3.6, 4.8, 6.6):                     # 2nd-floor pairs
        win(B, east[0], east[1], (cy + 2.8) / 10.9, 0.8, 5.65, 7.75, arch=True)
    win(B, east[0], east[1], (7.3 + 2.8) / 10.9, 0.8, 2.3, 4.6, arch=True)
    # entry porch between turret and parlor: deck, columns, roof, 9 steps
    B.box("trim", 9.8, 11.75, -5.6, -2.8, 1.35, 1.62)
    for py in (-5.35, -4.2, -3.05):
        B.column(11.55, py, 1.62, 4.55, r=0.13)
    B.box("roof", 9.65, 11.95, -5.8, -2.6, 4.55, 4.82)
    B.box("trim", 11.8, 11.95, -5.8, -2.6, 4.25, 4.58)       # porch frieze
    entry = ([9.8, -5.6], [9.8, -2.8])
    B.rect(entry[0], entry[1], 0.5, 1.7, 1.62, 4.15, "accent", mullions=1)
    B.rect(entry[0], entry[1], 0.5, 1.7, 4.25, 4.7, "accent", mullions=1)  # stained transom
    B.steps(entry[0], entry[1], 0.5, w=2.2, top=1.62, n=7)
    # gable above entry: group of 4 attic windows (2 tall + flanking)
    gable_e = ([10.21, -5.3], [10.21, -3.1])
    for t, h0, h1 in [(0.14, 9.25, 9.95), (0.38, 9.0, 10.05),
                      (0.62, 9.0, 10.05), (0.86, 9.25, 9.95)]:
        win(B, gable_e[0], gable_e[1], t, 0.42, h0, h1)
    for cy in (1.2, 2.7, 4.2):  # parlor gable attic windows (east)
        win(B, [11.56, -0.2], [11.56, 5.6], (cy + 0.2) / 5.8, 0.7, 9.3, 10.45)
    # turret windows east + south, arched, both floors + basement
    tur_e = ([9.95, -9.7], [9.95, -5.6]); tur_s = ([9.95, -9.7], [6.0, -9.7])
    for a, b in (tur_e, tur_s):
        win(B, a, b, 0.5, 1.15, 2.2, 4.8, arch=True)
        win(B, a, b, 0.5, 1.15, 5.7, 7.9, arch=True)
        win(B, a, b, 0.5, 0.85, 0.35, 1.35)
        win(B, a, b, 0.5, 0.8, 8.55, 9.55, arch=True)
    # --- south facade pairs + basement; north dining bay + porch
    south = ([6.0, -8.8], [-9.0, -8.8])
    for cx in (3.8, 1.2, -2.2, -4.8, -7.6):
        t = (6.0 - cx) / 15.0
        win(B, south[0], south[1], t, 1.05, 2.25, 4.65, arch=True)
        win(B, south[0], south[1], t, 1.05, 5.65, 7.75, arch=True)
        win(B, south[0], south[1], t, 0.85, 0.35, 1.35)
    north_bay = ([-4.0, 9.5], [3.2, 9.5])
    for cx in (-2.6, -0.4, 1.8):
        t = (cx + 4.0) / 7.2
        win(B, north_bay[0], north_bay[1], t, 1.1, 2.25, 4.65, arch=True)
        win(B, north_bay[0], north_bay[1], t, 1.1, 5.65, 7.75, arch=True)
    # wooden north porch alongside parlor (deck/columns/roof/steps E end)
    B.box("trim", 3.2, 11.3, 8.1, 9.65, 1.3, 1.57)
    B.box("trim", 3.2, 11.3, 9.5, 9.65, 0, 1.3)   # porch skirt
    for px in (3.7, 5.7, 7.7, 9.7, 11.0):
        B.column(px, 9.45, 1.57, 4.45, r=0.12)
    B.box("roof", 3.05, 11.5, 7.95, 9.85, 4.45, 4.72)
    north_wall = ([3.2, 8.1], [11.3, 8.1])
    for cx in (5.2, 8.6):
        win(B, north_wall[0], north_wall[1], (cx - 3.2) / 8.1, 1.15, 2.2, 4.6, arch=True)
        win(B, north_wall[0], north_wall[1], (cx - 3.2) / 8.1, 1.0, 5.65, 7.75, arch=True)
    for i in range(6):  # north porch steps descending north at east end
        hh = 1.57 * (6 - i) / 6
        B.box("trim", 9.7, 11.2, 9.65 + i * .3, 9.95 + i * .3, 0, hh)
    # west rear wing windows (inferred) + rear door
    west = ([-13.6, 4.0], [-13.6, -3.4])
    for cy in (2.4, 0.2, -2.0):
        t = (4.0 - cy) / 7.4
        win(B, west[0], west[1], t, 0.95, 2.1, 4.2, arch=True)
        win(B, west[0], west[1], t, 0.95, 5.0, 6.7, arch=True)
    B.rect(west[0], west[1], 0.85, 1.0, 0.25, 2.45, "accent", mullions=0)
    return B

def main():
    result = write_model(REF, "Hauser Mansion", GERS, build(),
                         [0.53, 0.29, 0.22, 1], [0.33, 0.29, 0.26, 1],
                         [0.24, 0.30, 0.38, 1], EAVE, 13.5, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "Hauser Mansion", "manual": True,
           "method": "manual-bespoke", "script": f"pipeline/manual/{REF}.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": 13.5, "heightNote": NOTE,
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
               "script": f"pipeline/manual/{REF}.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
