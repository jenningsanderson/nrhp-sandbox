#!/usr/bin/env python3
"""MANUAL bespoke: Dillon City Library (78001679).
Section 7 + Photos PDF p.1 viewed (SE facade; caption p.2).
Evidence: 1901-02 C.S. Haire, 1-story Romanesque Revival stone,
steep gable+hip roof, octagonal tower, gable-roofed projecting
vestibule, church-like; buff rough-faced granite broken ashlar,
coursed ashlar foundation to watertable ~2'9" above grade; SE front
steep gable, vestibule NE, entry raised half-flight, recessed in
semicircular arch with dressed trim on polished single columns,
paired wooden doors with semicircular heads/lights; dressed stone
coping terminating in carved stones; octagonal tower north of
vestibule, steep octagonal roof, metal capping ball, upper double-
hung semicircular-head windows with voussoirs on some sides, two
square-headed tower windows (N + NE) intermediate level, tower door
north; front 3 large double-hung with semicircular transoms,
continuous dressed sill, 3 small semicircular attic windows above
continuous sill; NE gable wing central stone furnace stack flanked
by large arched-transom windows, other rectangular with dressed heads;
NW gabled wing treated like front; long wall 6 evenly spaced
rectangular windows; wood-shingled roof.
Footprint L-shape rotated 52deg: local x=NE, y=NW; main block
x-7.9..3.1 y-8.9..10.3 (SE gable front), NE wing/vestibule/tower
x3.1..8.9. Eave 4.9/ridge 9.3/tower cap 11.8 inferred photo
(ML 6.73)."""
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
from manual_lib import Builder, footprint, write_model, ROOT
REF, GERS = "78001679", "4cca3563-b58b-4aff-9fd5-7e6c7fb6f7e5"
EAVE, RIDGE, TOWER = 4.9, 9.3, 11.8
NOTE = ("Manual model from nomination Section 7 + photo p.1; buff "
        "granite Romanesque library, steep SE gable, octagonal tower, "
        "arched vestibule; eave 4.9m/ridge 9.3m/tower 11.8m inferred.")
REVIEW = {"iterations": 3, "photoPagesViewed": [1, 2],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-sw.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render3.png"],
 "evidenceQuotes": [
  "one-story stone structure with its steep gable and hip roof, octagonal tower and gable-roofed projecting vestibule",
  "buff colored rough faced granite laid in broken ashlar walls; foundation walls are coursed ashlar to the water table above grade",
  "front of the building (southeast facade) has a steep gable roof with the projecting vestibule or entry located on the northeast",
  "entry door, raised a half-flight of steps, is recessed in a semi-circular arch framed by dressed stone trim that rests upon single columns",
  "octagonal tower having a steep octagonal roof terminating in a metal capping ball",
  "upper portion of the tower double hung windows with semi-circular heads and voussoir stones",
  "front facade has three large double hung windows with semi-circular headed transom lights; continuous dressed stone sill links the three windows",
  "above these windows in the gable area are three small semi-circular headed single light windows closely spaced",
  "slightly projecting gable wing of the northeast facade has a centrally positioned stone furnace stack, flanked by a large double hung window with semi-circular headed transom",
  "projecting northwest gabled wing is treated like the front facade; long straight wall with six evenly spaced rectangular windows"],
 "gaps": ["FOOTPRINT: OSM L-shape (rotated 52deg, simplified) followed for main block + NE wing; tower/vestibule placed inside NE step per text/photo, exact plan inferred.",
  "Heights inferred from photo proportions (ML 6.73m); NW gable fenestration mirrors front per text, unseen in photo.",
  "Voussoirs/carved coping stones/polished columns simplified; buff granite from text (B/W photo)."]}

def rotate(B, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, y = v[i], -v[i+2]
                v[i] = x*c - y*s; v[i+2] = -(x*s + y*c)

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # main block + NE wing; foundation/watertable
    B.box("trim", -8.0, 3.2, -9.0, 10.4, 0, 0.85)
    B.box("wall", -7.9, 3.1, -8.9, 10.3, 0.7, EAVE)
    B.box("trim", 3.0, 9.0, -9.0, 0.9, 0, 0.85)
    B.box("wall", 3.1, 8.9, -8.9, 0.8, 0.7, 4.6)
    # steep main gable ridge NW-SE (local y), coping strips on SE gable
    B.gable(-7.9, 3.1, -8.9, 10.3, EAVE, RIDGE, axis="y", over=0.35)
    B.gable(3.1, 8.9, -8.9, 0.8, 4.6, 7.7, axis="x", over=0.3)  # NE wing
    for sx in (-7.6, 2.8):  # carved coping terminal stones
        B.box("trim", sx-0.35, sx+0.35, -9.25, -8.85, EAVE-0.2, EAVE+0.45)
    # SE front gable: 3 large arched-transom + continuous sill + 3 attic
    front = ([-7.9, -8.9], [3.1, -8.9])
    for t in (0.3, 0.5, 0.7):
        B.arch(front[0], front[1], t, 1.15, 1.55, 4.15, keystone=True)
    B.strip(front[0], front[1], 1.32, 1.5, "trim", 0.12)
    for t in (0.38, 0.5, 0.62):
        B.arch(front[0], front[1], t, 0.62, 5.6, 6.85)
    B.strip(front[0], front[1], 5.42, 5.58, "trim", 0.12)
    # NW gable treated like front
    back = ([3.1, 10.3], [-7.9, 10.3])
    for t in (0.3, 0.5, 0.7):
        B.arch(back[0], back[1], t, 1.15, 1.55, 4.15, keystone=True)
    for t in (0.38, 0.5, 0.62):
        B.arch(back[0], back[1], t, 0.62, 5.6, 6.85)
    # SW long wall: 6 rectangular windows
    sw = ([-7.9, -8.9], [-7.9, 10.3])
    for i in range(6):
        B.rect(sw[0], sw[1], 0.12+i*0.155, 0.95, 2.0, 3.9)
    # NE wing face: stack flanked by arched-transom, rectangular others
    ne = ([8.9, -8.9], [8.9, 0.8])
    B.box("wall", 8.75, 9.45, -3.9, -2.8, 0, 8.6)  # furnace stack
    B.box("trim", 8.68, 9.52, -3.97, -2.73, 8.6, 8.85)
    for t in (0.22, 0.72):
        B.arch(ne[0], ne[1], t, 1.05, 1.55, 4.0, keystone=True)
    # SE wall of NE wing: rectangular windows
    sew = ([3.1, -8.9], [8.9, -8.9])
    for t in (0.3, 0.65):
        B.rect(sew[0], sew[1], t, 0.95, 2.0, 3.9)
    # vestibule projecting SE of NE side, gable, great arch, columns
    B.box("wall", 5.0, 8.7, -9.7, -6.0, 0.7, 3.9)
    B.gable(5.0, 8.7, -9.7, -6.0, 3.9, 6.3, axis="y", over=0.3)
    vf = ([5.0, -9.7], [8.7, -9.7])
    B.arch(vf[0], vf[1], 0.5, 2.0, 1.15, 3.85, mat="accent")
    B.poly(vf[0], vf[1], 0.5, 0.09, [(-.5,1.15),(.5,1.15),(.5,3.3),(-.5,3.3)], "trim", 0.1)
    for dx in (-1.25, 1.25):
        B.column(6.85+dx, -9.95, 1.15, 3.1, r=0.14)
    B.steps(vf[0], vf[1], 0.5, w=2.4, top=1.15, n=5)
    # octagonal tower north of vestibule, steep cone + ball
    tx, ty = 6.85, -3.6
    B.g.cylinder("wall", [tx, 0, -ty], 2.05, 7.6, segments=8)
    B.g.cylinder("trim", [tx, 7.6, -ty], 2.25, 0.35, segments=8)
    B.g.cone("roof", [tx, 7.95, -ty], 2.3, TOWER-7.95, segments=8)
    B.g.sphere("accent", [tx, TOWER+0.18, -ty], 0.2, segments=10, rings=6)
    B.box("accent", tx-0.04, tx+0.04, ty-0.04, ty+0.04, TOWER+0.3, TOWER+0.75)
    for angd in (0, 45, 90, 135, 180):  # upper arched tower windows
        th = math.radians(angd)
        cx, cy = tx+2.08*math.cos(th), ty+2.08*math.sin(th)
        f = ([cx-0.4*math.sin(th), cy+0.4*math.cos(th)],
             [cx+0.4*math.sin(th), cy-0.4*math.cos(th)])
        B.arch(f[0], f[1], 0.5, 0.72, 5.5, 7.15)
    for angd in (45, 90):  # square intermediate windows N/NE
        th = math.radians(angd)
        cx, cy = tx+2.08*math.cos(th), ty+2.08*math.sin(th)
        f = ([cx-0.35*math.sin(th), cy+0.35*math.cos(th)],
             [cx+0.35*math.sin(th), cy-0.35*math.cos(th)])
        B.rect(f[0], f[1], 0.5, 0.65, 3.4, 4.5)
    # tower door north
    f = ([tx-0.5, ty+2.08], [tx+0.5, ty+2.08])
    B.door(f[0], f[1], 0.5, w=0.9, h0=0.4, h1=2.5, transom=False)
    rotate(B, 52)
    return B

def main():
    result = write_model(REF, "Dillon City Library", GERS, build(),
        [0.85,0.78,0.64,1], [0.34,0.31,0.29,1], [0.20,0.24,0.30,1],
        EAVE, TOWER+0.75, NOTE, texture="stone")
    out = {"ref": REF, "name": "Dillon City Library", "manual": True,
     "method": "manual-bespoke", "script": f"models/montana/beaverhead/78001679/sculpt.py",
     "model": f"public/models/montana/{REF}.gltf", "bytes": result["bytes"],
     "triangles": result["triangles"], "eaveHeightM": EAVE, "totalHeightM": TOWER+0.75,
     "heightNote": NOTE, "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read)",
       "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0",
       "gersId": GERS, "footprintMismatch": REVIEW["gaps"][0],
       "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "reviewRenders": REVIEW["renders"], "script": f"models/montana/beaverhead/78001679/sculpt.py",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
