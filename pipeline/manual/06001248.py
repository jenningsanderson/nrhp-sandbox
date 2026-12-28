#!/usr/bin/env python3
"""MANUAL bespoke: Fisk, Robert and Elizabeth, House (06001248), Helena.
TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder (1 page,
viewed and labeled as such); sculpted from Section 7 + continuation
p.1 exterior description only. No photo viewpoint exists.
Text: Late Victorian/Queen Anne, two-story + large attic third
level + basement, wood frame, stone foundation, clapboard 1st/2nd
with decorative shingle band between floors continued around,
hipped roof front/rear/sides with protruding gabled bays west,
south, east, imitation wood-shake shingles, nine ridges/ten
valleys, original double-hung windows. Front entry west: covered
porch on four round columns, hand-carved 8ft door, small fixed
sidelights; north of porch 9ft x 3ft bay window (picture flanked by
double-hung) with paired 2nd-story windows above; south curved
turret-like bay repeating window pattern both floors + attic dormer;
north wrap-around porch (4 decorative + 1 square column, spindle
balustrade) to east rear, dining-room bay (4 double-hung), 2nd-story
windows, two-story brick chimney north; east rear two-story hipped
kitchen wing, wrap porch across north, rear door + small windows,
cellar entry; south second two-story brick chimney, evenly spaced
double-hung windows.
Footprint OSM complex polygon ~21x16.7m, main axis -30deg (front
WNW to Rodney St, rear ESE, north side NE). Local x=east/rear,
y=north; rotate -30. Main 10x10m eave 6.6/ridge 9.6 (ML height
4.12 set aside: two stories + attic cannot fit)."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model, ROOT
REF, GERS = "06001248", "bb0ba44d-3e99-4917-aba3-054748655028"
EAVE, TOTAL = 6.6, 9.6
NOTE = ("Manual TEXT-ONLY model (Photos PDF not digitized) from "
        "nomination Section 7 + continuation exterior description; "
        "Queen Anne hipped roof, gabled bays, west entry porch, "
        "curved south bay, north wrap porch, east kitchen wing; "
        "eave 6.6m/ridge 9.6m (Overture ML height 4.12m set aside).")
REVIEW = {"iterations": 2, "photoPagesViewed": [], "captionPagesViewed": [],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-east.png"],
 "evidenceQuotes": [
  "massing, bays, large porch and complicated roofline frequently associated with Late Victorian style",
  "two-story building with a large attic making up an unfinished third level",
  "wood frame residence with a sturdy stone foundation",
  "roofline is hipped toward the front, rear and sides. There are protruding gabled bays on the west, south and east sides",
  "siding separating the 1st and 2nd floor is decorative shingle siding. This siding pattern is continued completely around the home",
  "front entry to the building faces west and includes a covered porch that is held up by four round columns",
  "hand carved 8' tall wood door original to the house. On each side of the entry door is a small fixed frame window",
  "North of the entry porch is a large bay window, 9' wide and 3' deep",
  "south side if the building is curved, resembling a turret bay",
  "wrap around porch that continues to the east (rear) of the building held up by four more decorative columns and one square column",
  "rear elevation(east) of the building features, the two-story hipped kitchen wing",
  "south elevation shows the second two-story brick chimney"],
 "gaps": ["TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder; no photo viewpoint, colors, or exact fenestration counts available. Cream clapboard/dark shake are conventional placeholders, labeled inference.",
  "Nine ridges/ten valleys simplified to main hip + 3 gabled bays/dormers; exact roof geometry inferred.",
  "Window counts on south/north/east inferred from 'evenly/intermittently spaced' text; bay/porch dimensions only where text gives them (entry bay 9x3ft, door 8ft).",
  "Heights inferred from two stories + attic; ML 4.12m set aside."],
 "footprintMismatch": "Moderate: complex OSM polygon (~21x16.7m, axis -30deg) followed for orientation/extent; main block + kitchen wing + porches/bays sculpted inside it, but polygon jogs (porch/bay outlines) are simplified and exact wall lines inferred from text without photos. ML height 4.12m incompatible with two-story+attic text and set aside."}

def dormer(B, cx, cy, yaw_deg, w=1.5):
    # small gabled dormer: box + gable roof, window on outer face
    B.box("wall", cx - w/2, cx + w/2, cy - 0.55, cy + 0.55, 7.0, 8.15)
    B.gable(cx - w/2, cx + w/2, cy - 0.55, cy + 0.55, 8.15, 8.95,
            axis="y" if yaw_deg in (0, 180) else "x", over=0.18)
    if yaw_deg == 180:   # faces west (-x)
        B.rect([cx - w/2, cy + 0.55], [cx - w/2, cy - 0.55], 0.5, 0.75, 7.25, 8.0, mullions=0)
    elif yaw_deg == 270:  # faces south (-y)
        B.rect([cx + w/2, cy - 0.55], [cx - w/2, cy - 0.55], 0.5, 0.75, 7.25, 8.0, mullions=0)
    else:                 # faces east (+x)
        B.rect([cx + w/2, cy - 0.55], [cx + w/2, cy + 0.55], 0.5, 0.75, 7.25, 8.0, mullions=0)

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # stone foundation, main block, east kitchen wing
    B.box("trim", -6.6, 3.6, -5.1, 5.1, 0, 0.7)
    B.box("wall", -6.5, 3.5, -5.0, 5.0, 0.5, EAVE)
    B.box("trim", 3.4, 8.6, -3.6, 1.6, 0, 0.7)
    B.box("wall", 3.5, 8.5, -3.5, 1.5, 0.5, 6.2)
    # decorative shingle band between floors, all around main + wing
    for (a, b) in [([-6.5, -5], [3.5, -5]), ([3.5, 5], [-6.5, 5]),
                   ([-6.5, 5], [-6.5, -5]), ([8.5, -3.5], [8.5, 1.5]),
                   ([3.5, -3.5], [8.5, -3.5])]:
        B.strip(a, b, 3.35, 3.95, "roof", 0.08)
    # hipped roofs: main (attic) + kitchen wing
    B.hip(-6.5, 3.5, -5.0, 5.0, EAVE, TOTAL, inset=3.4, over=0.4)
    B.hip(3.5, 8.5, -3.5, 1.5, 6.2, 8.7, inset=2.2, over=0.35)
    # protruding gabled bays/dormers west, south (attic dormer), east
    dormer(B, -5.9, 0.0, 180, w=1.7)
    dormer(B, -1.5, -4.35, 270, w=1.5)
    dormer(B, 7.9, -1.0, 0, w=1.5)
    # brick chimneys north + south (two-story, through roof)
    B.chimney(1.8, 4.55, 0.5, 9.35, w=0.95, mat="roof")
    B.chimney(-0.5, -4.55, 0.5, 9.35, w=0.95, mat="roof")
    # west entry porch: deck, 4 round columns, low hip roof, 8ft door+sidelights
    B.box("trim", -8.4, -6.4, -1.7, 1.7, 0, 0.75)
    B.hip(-8.5, -6.3, -1.85, 1.85, 3.85, 4.65, inset=0.85, over=0.15)
    for (x, y) in [(-8.15, -1.45), (-8.15, 1.45), (-8.15, -0.5), (-8.15, 0.5)]:
        B.column(x, y, 0.75, 3.85, r=0.13)
    B.box("trim", -8.3, -8.0, -1.7, 1.7, 3.55, 3.85)  # porch beam/frieze
    west = ([-6.5, 5.0], [-6.5, -5.0])  # t: 0=north,1=south; entry center t=.5
    B.door(west[0], west[1], 0.5, w=1.15, h0=0.75, h1=3.2, transom=False)
    for t in (0.415, 0.585):  # small fixed sidelights ~1.5x2ft
        B.rect(west[0], west[1], t, 0.45, 1.7, 2.35, mullions=0)
    B.steps(west[0], west[1], 0.5, w=2.0, top=0.75, n=4)
    # north-of-porch bay window 9ft wide x 3ft deep, picture + flanking DH;
    # paired 2nd-story windows above
    B.box("wall", -7.45, -6.4, 1.9, 4.65, 0.5, 3.35)
    B.hip(-7.55, -6.3, 1.8, 4.75, 3.35, 3.95, inset=0.55, over=0.12)
    bay_w = ([-7.45, 4.65], [-7.45, 1.9])
    B.rect(bay_w[0], bay_w[1], 0.5, 1.1, 1.15, 2.95, mullions=1)   # picture
    for t in (0.16, 0.84):
        B.rect(bay_w[0], bay_w[1], t, 0.7, 1.15, 2.95, mullions=0)  # flanking DH
    for t in (0.195, 0.295):  # paired above (west face, north part)
        B.rect(west[0], west[1], t, 0.8, 4.35, 6.05, mullions=0)
    # curved turret-like south bay (cylinder), window pattern both floors
    B.g.cylinder("wall", [-6.15, 0.5, 3.55], 1.95, EAVE - 0.5, segments=18)
    B.g.cone("roof", [-6.15, EAVE, 3.55], 2.08, 1.65, segments=18)
    for angd in (150, 180, 210):  # west/southwest/south faces of curve
        th = math.radians(angd)
        cx, cy = -6.15 + 1.98 * math.cos(th), -3.55 + 1.98 * math.sin(th)
        f = ([cx - 0.42 * math.sin(th), cy + 0.42 * math.cos(th)],
             [cx + 0.42 * math.sin(th), cy - 0.42 * math.cos(th)])
        B.rect(f[0], f[1], 0.5, 0.85, 1.15, 2.95, mullions=0)
        B.rect(f[0], f[1], 0.5, 0.85, 4.35, 6.05, mullions=0)
    # north dining bay (4 DH) + north 2nd-story windows
    B.box("wall", -1.2, 2.4, 5.0, 5.9, 0.5, 3.35)
    B.hip(-1.3, 2.5, 4.9, 6.0, 3.35, 3.9, inset=0.5, over=0.12)
    dbay = ([-1.2, 5.9], [2.4, 5.9])
    for t in (0.14, 0.38, 0.62, 0.86):
        B.rect(dbay[0], dbay[1], t, 0.75, 1.15, 2.95, mullions=0)
    north = ([3.5, 5.0], [-6.5, 5.0])
    for t in (0.18, 0.42, 0.78):
        B.rect(north[0], north[1], t, 0.85, 4.35, 6.05, mullions=0)
    B.rect(north[0], north[1], 0.82, 0.85, 1.15, 2.95, mullions=0)
    # north/east wrap porch: along kitchen north + main east-north
    B.box("trim", 2.6, 8.6, 1.5, 3.7, 0, 0.7)
    B.hip(2.5, 8.7, 1.4, 3.85, 3.6, 4.25, inset=0.9, over=0.15)
    for x in (3.0, 4.6, 6.2, 7.8):
        B.column(x, 3.45, 0.7, 3.6, r=0.12)
    B.column(8.35, 3.45, 0.7, 3.6, r=0.14, square=True)  # one square column
    B.box("trim", 2.6, 8.6, 3.55, 3.72, 1.45, 1.58)  # spindle balustrade rail
    for i in range(28):
        x = 2.75 + i * 0.21
        B.box("trim", x, x + 0.045, 3.58, 3.69, 0.7, 1.45)
    # east rear: door, small windows, cellar entry suggestion
    east = ([8.5, -3.5], [8.5, 1.5])
    B.door(east[0], east[1], 0.72, w=0.95, h0=0.7, h1=2.85, transom=False)
    B.rect(east[0], east[1], 0.55, 0.6, 1.6, 2.5, mullions=0)
    B.rect(east[0], east[1], 0.62, 0.8, 4.2, 5.8, mullions=0)
    B.rect(east[0], east[1], 0.25, 0.85, 1.15, 2.95, mullions=0)
    B.rect(east[0], east[1], 0.25, 0.85, 4.35, 6.0, mullions=0)
    # south elevation evenly spaced DH both floors + kitchen south windows
    south = ([3.5, -5.0], [-6.5, -5.0])
    for t in (0.16, 0.38, 0.62):
        B.rect(south[0], south[1], t, 0.85, 1.15, 2.95, mullions=0)
        B.rect(south[0], south[1], t, 0.85, 4.35, 6.05, mullions=0)
    ksouth = ([8.5, -3.5], [3.5, -3.5])
    for t in (0.3, 0.65):
        B.rect(ksouth[0], ksouth[1], t, 0.85, 1.15, 2.95, mullions=0)
        B.rect(ksouth[0], ksouth[1], t, 0.85, 4.35, 6.0, mullions=0)
    rotate(B, -30)
    return B

def rotate(B, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, y = v[i], -v[i+2]
                v[i] = x*c - y*s; v[i+2] = -(x*s + y*c)
def finish(name, B, wall, roof, accent, texture):
    result = write_model(REF, name, GERS, B, wall, roof, accent, EAVE, TOTAL, NOTE, texture=texture)
    model_path = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": name, "manual": True, "method": "manual-bespoke",
     "script": f"pipeline/manual/{REF}.py", "model": f"public/models/montana/{REF}.gltf",
     "bytes": model_path.stat().st_size, "triangles": result["triangles"],
     "eaveHeightM": EAVE, "totalHeightM": TOTAL, "iterations": REVIEW["iterations"],
     "gaps": REVIEW["gaps"], "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "footprintMismatch": REVIEW["footprintMismatch"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt", "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"], "captionPagesViewed": REVIEW["captionPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0", "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"pipeline/manual/{REF}.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish("Fisk, Robert and Elizabeth, House", build(), [0.88,0.82,0.70,1], [0.36,0.32,0.30,1], [0.20,0.24,0.30,1], "clapboard")
