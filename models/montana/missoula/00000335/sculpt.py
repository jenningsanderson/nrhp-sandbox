#!/usr/bin/env python3
"""MANUAL bespoke model: Mrs. Lydia McCaffery's Furnished Rooms
(00000335), 501 West Alder, Missoula.

Sculpted from nomination Section 7 + continuation
(.cache-nrhp-text/00000335.txt) and Photos PDF pp.1,3,5,7,9,11 viewed
from cache, NOT the generic generator. No photo textures, no NPS fetch.
Evidence: two-and-one-half story masonry, American Foursquare form,
nearly square footprint, simple pyramid asphalt-shingle roof, wide
enclosed eaves, large metal vent at peak, brick chimney high in south
slope; full-length open front (north) porch, four painted round Ionic
columns, shed roof, tongue-and-groove floor, four-step stoop; windows
wood 1/1 double-hung, concrete lintels, decorative vertical brick
arches vs horizontal brick walls; ground front centered glazed/paneled
door + double-hung grouping flanked by large fixed sash topped with
leaded-glass windows; second-story front three staggered 1/1; north
flat-roof dormer centered, ribbon of three 1/1, shingle walls; east
structural bay full first/second floor (1/1 in side facets, horizontal
one-light fixed center), flanked 1/1 both stories, glass-block window
extreme south end east, shallow decorative gable in eave above bay;
east dormer much larger, two ribbons of three 1/1 separated by shingle
expanse; west dormer smallest, small 1/1 + atrium door to fire escape;
west main floor four symmetrical 1/1, second floor three (southernmost
replaced by atrium door), two-run steel fire escape; south original
small shed addition with atrium doors, second-story bricked-in ghost
window. Rear two-story addition c.1915: brick main level matching,
concrete lintels/brick arches, shingle second story (modern), gable
roof narrow eaves; east ground shingle section with two glazed/paneled
doors, second-story wall dormer pair of 1/1; south ground centered
pair six-light casements, second-story modern pair 1/1 in shingle,
exterior brick chimney far west end (top ~6ft lighter brick).
Photos: p.1 front (porch, 3 upper, north dormer, vent), p.3 east
(main bay + large east dormer, rear addition left), p.5 east bay
close, p.7 rear addition east doors/wall dormer, p.9 rear addition
south gable + chimney breast, p.11 south shed/atrium + fire escape.
FOOTPRINT MISMATCH FLAGGED: Overture/OSM polygon (local theta=-21deg)
is union of west rectangle x-6.9..2.6,y-12..12.3 and east rectangle
x-0.5..7.8,y-10.3..8.3, i.e. rear addition offset east of main and
proud on east, whereas photos suggest addition east face recessed
behind main east bay. Model roots main in NW square (porch in front
strip) and addition in SE rectangle inside footprint; east bay is
sculpted on main east face north of addition. Detached rear house
(501-1/2) is separate, not modeled. Overture height 7.99m ~ eave/
dormer; eave 6.9m, pyramid apex 10.0m, dormer tops ~9.4m by photo.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'e7482634-40c3-4e56-8307-d2f61698c4bb','version':2,
  'outline':[[-113.9984217,46.8766823],[-113.9985351,46.8767129],[-113.9986533,46.8765084],[-113.9985755,46.8764874],[-113.9985666,46.8765028],[-113.9984676,46.8764761],[-113.9983774,46.8766321],[-113.9984408,46.8766493],[-113.9984217,46.8766823]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "00000335", "e7482634-40c3-4e56-8307-d2f61698c4bb"
THETA = math.radians(-21)     # local +Y = front/north, +X = east
MX0, MX1, MY0, MY1 = -6.9, 2.6, 0.9, 10.4    # main square (porch to 12.3)
EAVE, APEX = 6.9, 10.0
AX0, AX1, AY0, AY1 = -0.5, 7.8, -10.3, 0.9   # rear addition (SE rect)
AEAVE, ARIDGE = 5.9, 8.3

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        pos, nor = bucket["positions"], bucket["normals"]
        for i in range(0, len(pos), 3):
            px, py = pos[i], -pos[i + 2]
            pos[i], pos[i + 2] = px * c - py * s, -(px * s + py * c)
            px, py = nor[i], -nor[i + 2]
            nor[i], nor[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def quad(mat, a, b, c, d):
        g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=4, v=2)
    def block(x0, x1, y0, y1, h, mat="wall", h0=0.0):
        ctr = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.wall(a, b, h, mat, h0, 0.0, ref=ctr)
        return ctr
    def win(a, b, t, w, h0, h1, ref, arch=True):
        """1/1 double-hung, concrete lintel + vertical-brick arch band."""
        if arch:
            B.rect(a, b, t, w + 0.3, h1 + 0.02, h1 + 0.3, "wall", 0.10, ref=ref)
            B.rect(a, b, t, w + 0.36, h1 + 0.3, h1 + 0.42, "trim", 0.08, ref=ref)
        B.window(a, b, t, w, h0, h1, ref=ref)

    # ---------- main Foursquare block ----------
    mctr = block(MX0, MX1, MY0, MY1, EAVE)
    block(MX0 - 0.07, MX1 + 0.07, MY0 - 0.07, MY1 + 0.07, 0.75, "roof")  # stone found.
    # wide enclosed eave band + pyramid roof
    for a, b in [([MX0, MY1], [MX1, MY1]), ([MX1, MY1], [MX1, MY0]),
                 ([MX1, MY0], [MX0, MY0]), ([MX0, MY0], [MX0, MY1])]:
        B.strip(a, b, EAVE - 0.35, EAVE, "trim", 0.38, ref=mctr)
    cx, cy = (MX0 + MX1) / 2, (MY0 + MY1) / 2
    ov = 0.45
    corners = [[MX0 - ov, MY1 + ov], [MX1 + ov, MY1 + ov],
               [MX1 + ov, MY0 - ov], [MX0 - ov, MY0 - ov]]
    for i in range(4):
        g.triangle("roof", P(corners[i], EAVE), P(corners[(i + 1) % 4], EAVE),
                   P([cx, cy], APEX))
    B.column([cx, cy], 0.32, APEX - 0.25, APEX + 0.45, "accent")       # metal vent
    B.box_at([cx + 0.8, MY0 + 2.2], [0.75, 2.2, 0.75], 8.6, "wall")    # S-slope chimney
    B.box_at([cx + 0.8, MY0 + 2.2], [0.92, 0.2, 0.92], 9.65, "trim")

    front = ([MX0, MY1], [MX1, MY1]); east = ([MX1, MY1], [MX1, MY0])
    west = ([MX0, MY0], [MX0, MY1]); south = ([MX1, MY0], [MX0, MY0])
    # front second story: three staggered 1/1
    for t, dh in [(0.2, 0.0), (0.5, 0.22), (0.8, 0.0)]:
        win(front[0], front[1], t, 0.95, 4.35 + dh, 6.15 + dh, mctr)
    # front ground (under porch): centered door grouping, fixed+leaded flanks
    B.door(front[0], front[1], 0.5, w=1.15, h0=0.75, h1=3.0, ref=mctr)
    win(front[0], front[1], 0.63, 0.8, 1.15, 3.0, mctr)
    for t in (0.18, 0.85):
        B.window(front[0], front[1], t, 1.55, 1.15, 2.75, mullions=1, ref=mctr)
        B.rect(front[0], front[1], t, 1.55, 2.82, 3.3, "trim", 0.07, ref=mctr)  # leaded
        B.rect(front[0], front[1], t, 1.35, 2.88, 3.24, "accent", 0.09, ref=mctr)
    # west: 4 main, 3 second (southernmost atrium door), fire escape
    for t in (0.16, 0.38, 0.62, 0.86):
        win(west[0], west[1], t, 0.9, 1.2, 3.05, mctr)
    for t in (0.62, 0.86):
        win(west[0], west[1], t, 0.9, 4.35, 6.15, mctr)
    B.door(west[0], west[1], 0.3, w=0.95, h0=3.9, h1=6.0, ref=mctr)
    for h in (3.85, 6.75):      # fire-escape landings (simplified slabs+rails)
        B.box_at([MX0 - 0.55, MY0 + 2.6], [1.1, 0.12, 2.6], h, "accent")
        B.box_at([MX0 - 1.05, MY0 + 2.6], [0.07, 0.07, 2.6], h + 0.95, "accent")
    B.box_at([MX0 - 0.55, MY0 + 4.3], [1.0, 0.12, 3.4], 5.3, "accent")  # stair run slab
    # south original: ghost window + shed addition with atrium doors
    B.rect(south[0], south[1], 0.35, 0.95, 4.35, 6.15, "wall", 0.05, ref=mctr)
    B.rect(south[0], south[1], 0.35, 1.1, 6.17, 6.45, "trim", 0.06, ref=mctr)
    sctr = block(-5.6, -2.4, MY0 - 1.5, MY0, 3.1, "accent")
    quad("roof", ([-5.85, MY0 - 1.75], 3.1), ([-2.15, MY0 - 1.75], 3.1),
         ([-2.15, MY0], 3.75), ([-5.85, MY0], 3.75))
    B.door([-5.6, MY0 - 1.5], [-2.4, MY0 - 1.5], 0.5, w=1.7, h0=0.35, h1=2.6, ref=sctr)

    # east structural bay (two-story, faceted) + flanking windows
    bay_cy = 6.6
    bctr = [MX1 + 0.4, bay_cy]
    bay_faces = [([MX1, bay_cy + 1.7], [MX1 + 0.85, bay_cy + 0.85]),
                 ([MX1 + 0.85, bay_cy + 0.85], [MX1 + 0.85, bay_cy - 0.85]),
                 ([MX1 + 0.85, bay_cy - 0.85], [MX1, bay_cy - 1.7])]
    for a, b in bay_faces:
        B.wall(a, b, EAVE - 0.35, "wall", 0.0, 0.0, ref=bctr)
    quad("roof", ([MX1 - 0.1, bay_cy + 1.9], EAVE - 0.3),
         ([MX1 + 1.05, bay_cy + 0.95], EAVE - 0.3),
         ([MX1 + 1.05, bay_cy - 0.95], EAVE - 0.3),
         ([MX1 - 0.1, bay_cy - 1.9], EAVE - 0.3))          # shallow eave gable cap
    for h0, h1 in [(1.2, 3.05), (4.35, 6.15)]:
        win(bay_faces[0][0], bay_faces[0][1], 0.5, 0.75, h0, h1, bctr)
        win(bay_faces[2][0], bay_faces[2][1], 0.5, 0.75, h0, h1, bctr)
        B.window(bay_faces[1][0], bay_faces[1][1], 0.5, 1.15,
                 h1 - 0.85, h1, ref=bctr)                  # horizontal fixed center
    for t in (0.13, 0.88):     # flanking east windows both stories
        win(east[0], east[1], t, 0.9, 1.2, 3.05, mctr)
        win(east[0], east[1], t, 0.9, 4.35, 6.15, mctr)
    B.rect(east[0], east[1], 0.97, 0.7, 1.5, 2.6, "trim", 0.07, ref=mctr)  # glass block

    # ---------- dormers (flat roof, shingle walls = trim) ----------
    def dormer(face_center, width, ribbons, ref):
        """face_center: (x,y) of dormer front plane center; axis by ref."""
        x, y = face_center
        along_x = abs(ref[1] - y) > abs(ref[0] - x)   # front/back dormer
        if along_x:
            B.box_at([x, y - math.copysign(0.75, y - ref[1])],
                     [width, 1.95, 1.5], 7.85, "trim")
            B.box_at([x, y - math.copysign(0.75, y - ref[1])],
                     [width + 0.35, 0.22, 1.85], 8.92, "roof")
            a, b = [x - width / 2, y], [x + width / 2, y]
            if y < ref[1]:
                a, b = b, a
        else:
            B.box_at([x - math.copysign(0.75, x - ref[0]), y],
                     [1.5, 1.95, width], 7.85, "trim")
            B.box_at([x - math.copysign(0.75, x - ref[0]), y],
                     [1.85, 0.22, width + 0.35], 8.92, "roof")
            a, b = [x, y + width / 2], [x, y - width / 2]
            if x < ref[0]:
                a, b = b, a
        for r in range(ribbons):
            base = (r + 0.5) / ribbons
            for k in (-1, 0, 1):
                B.window(a, b, base + k * 0.11 / ribbons * 2.2, 0.72,
                         7.3, 8.6, ref=ref)
    dormer([cx, MY1 - 0.55], 3.6, 1, mctr)              # north ribbon of 3
    dormer([MX1 - 0.55, cy + 0.6], 6.4, 2, mctr)       # east, much larger
    dormer([MX0 + 0.55, cy], 2.2, 1, mctr)             # west smallest
    # west dormer atrium door (over fire escape) replaces one light
    B.door([MX0 + 0.55, cy + 1.1], [MX0 + 0.55, cy - 1.1], 0.82,
           w=0.8, h0=6.9, h1=8.55, ref=mctr)

    # ---------- full-length front porch, 4 Ionic columns ----------
    B.box_at([cx, (MY1 + 12.3) / 2], [MX1 - MX0, 0.22, 1.9], 0.72, "roof")  # floor
    quad("roof", ([MX0 - 0.25, 12.55], 3.55), ([MX1 + 0.25, 12.55], 3.55),
         ([MX1 + 0.25, MY1 - 0.1], 4.05), ([MX0 - 0.25, MY1 - 0.1], 4.05))  # shed roof
    B.box_at([cx, 12.5], [MX1 - MX0 + 0.5, 0.3, 0.18], 3.42, "trim")        # frieze
    for i in range(4):
        x = MX0 + 0.55 + i * (MX1 - MX0 - 1.1) / 3
        B.column([x, 12.25], 0.17, 0.83, 3.3, "trim")
        B.box_at([x, 12.25], [0.55, 0.18, 0.55], 3.38, "trim")   # Ionic capital block
        B.box_at([x, 12.25], [0.5, 0.16, 0.5], 0.9, "trim")
    B.box_at([cx, 12.28], [MX1 - MX0 - 0.6, 0.09, 0.09], 1.75, "trim")      # rail
    for i in range(16):
        x = MX0 + 0.5 + i * (MX1 - MX0 - 1.0) / 15
        if abs(x - cx) > 0.85:
            B.box_at([x, 12.28], [0.06, 0.85, 0.06], 1.3, "trim")
    B.steps(front[0], [front[1][0], 12.3], 0.5, w=1.9, top=0.72, nsteps=4, ref=mctr)

    # ---------- rear addition: brick lower, shingle upper, gable ----------
    actr = block(AX0, AX1, AY0, AY1, 3.35)                       # brick main level
    block(AX0, AX1, AY0, AY1, AEAVE, "trim", h0=3.35)            # shingle 2nd story
    B.box_at([(AX0 + AX1) / 2, (AY0 + AY1) / 2],
             [AX1 - AX0 + 0.25, 0.22, AY1 - AY0 + 0.25], 3.42, "trim")  # band
    rx = (AX0 + AX1) / 2
    quad("roof", ([AX1 + 0.25, AY0 - 0.25], AEAVE), ([AX1 + 0.25, AY1 + 0.25], AEAVE),
         ([rx, AY1 + 0.25], ARIDGE), ([rx, AY0 - 0.25], ARIDGE))
    quad("roof", ([AX0 - 0.25, AY1 + 0.25], AEAVE), ([AX0 - 0.25, AY0 - 0.25], AEAVE),
         ([rx, AY0 - 0.25], ARIDGE), ([rx, AY1 + 0.25], ARIDGE))
    for y in (AY0, AY1):
        g.triangle("trim", P([AX0, y], AEAVE), P([AX1, y], AEAVE), P([rx, y], ARIDGE))
    a_east = ([AX1, AY1], [AX1, AY0]); a_south = ([AX0, AY0], [AX1, AY0])
    a_west = ([AX0, AY0], [AX0, AY1])
    # east: shingle ground section, two doors; wall dormer pair above
    B.rect(a_east[0], a_east[1], 0.62, 5.5, 0.0, 3.35, "trim", 0.05, ref=actr)
    for t in (0.5, 0.72):
        B.door(a_east[0], a_east[1], t, w=1.0, h0=0.3, h1=2.6, ref=actr)
        B.steps(a_east[0], a_east[1], t, w=1.5, top=0.3, nsteps=2, ref=actr)
    win(a_east[0], a_east[1], 0.18, 0.9, 1.2, 3.0, actr)
    for t in (0.42, 0.58):     # second-story wall dormer pair
        B.window(a_east[0], a_east[1], t, 0.85, 4.1, 5.7, ref=actr)
    B.box_at([AX1 + 0.15, -4.6], [0.5, 0.2, 3.4], 5.95, "roof")
    # south: paired six-light casements, modern pair above, chimney west
    for t in (0.42, 0.58):
        B.window(a_south[0], a_south[1], t, 0.85, 1.35, 2.85, mullions=1, ref=actr)
        B.window(a_south[0], a_south[1], t, 0.85, 4.15, 5.65, ref=actr)
    B.box_at([AX0 + 0.55, AY0 - 0.25], [0.95, 9.0, 0.7], 4.5, "wall")   # ext. chimney
    B.box_at([AX0 + 0.55, AY0 - 0.25], [0.95, 1.8, 0.7], 8.6, "trim")   # lighter top
    for t in (0.25, 0.55, 0.85):
        win(a_west[0], a_west[1], t, 0.9, 1.2, 3.0, actr)
        B.window(a_west[0], a_west[1], t, 0.85, 4.15, 5.65, ref=actr)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Mrs. Lydia McCaffery's Furnished Rooms", GERS, B,
                [0.50, 0.34, 0.27, 1],    # dark red brick
                [0.36, 0.34, 0.33, 1],    # asphalt shingle pyramid
                [0.18, 0.22, 0.27, 1],    # dark glass / doors
                EAVE, APEX + 0.7,
                "Manual model from nomination Section 7 + Photos PDF "
                "pp.1,3,5,7,9,11; eave 6.9m, pyramid apex 10.0m by photo "
                "(Overture 7.99m). FOOTPRINT MISMATCH: OSM union offsets "
                "rear addition east/proud vs photos; masses rooted inside "
                "it. No generic generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/e7482634-40c3-4e56-8307-d2f61698c4bb/model.gltf",
        _here.parent / "models-by-gers/e7482634-40c3-4e56-8307-d2f61698c4bb.gltf",
        _repo / "public/models/montana/00000335.gltf",
        _here / "model.gltf",
        _here / "00000335.gltf",
        _here / "e7482634-40c3-4e56-8307-d2f61698c4bb.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 00000335 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 00000335 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
