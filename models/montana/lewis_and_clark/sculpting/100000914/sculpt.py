#!/usr/bin/env python3
"""Bespoke rebuild: Crump--Howard House (100000914), 1003 9th Ave., Helena.
TEXT-ONLY (no Photos PDF cached). Evidence: 1.5-story wood-frame N-S
Queen Anne, stone foundation, steeply pitched hipped roof with lower
cross gables + dominant decorated front (north) gable, pent roof,
patterned shingles, widow's walk NW above enclosed front porch, clipped
NE porch corner, hexagonal window west of entry, upper paired window
breaking pent roof, south one-story hipped addition, French doors.
Footprint 8.3x15.3m axis-aligned; north front component west 4.2m only.
Frame u east, v north."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "100000914", "eb24164b-a8c8-4986-bd85-9788a297a4e4", "Crump--Howard House"
WALL, ROOF, ACCENT, TEXTURE = [0.84, 0.8, 0.68, 1], [0.32, 0.28, 0.25, 1], [0.2, 0.24, 0.28, 1], "clapboard"
EAVE, TOTAL = 4.5, 7.5
NOTE = "TEXT-ONLY. Eave 4.5m/ridge 7.5m inferred (ML height 5.49m mean-like); colour inferred, text gives materials only."
ANCHOR = (-112.02362487142857, 46.588541414285714)  # verified sculpt origin, models/model-anchors.json

def footprint_pts():
    """Overture footprint ring (m, x=east/y=north) about the anchor:
    WKB + anchor from models/model-anchors.json (in-repo, reproducible;
    the old .cache-nrhp-match cache is absent from this repo)."""
    e = json.loads((REPO/"models/model-anchors.json").read_text())["anchors"][GERS]
    raw = bytes.fromhex(e["footprintWkbHex"]); n = struct.unpack_from("<I", raw, 9)[0]
    ll = [struct.unpack_from("<dd", raw, 13+i*16) for i in range(n)][:-1]
    lon0, lat0 = e["lon"], e["lat"]
    assert abs(lon0-ANCHOR[0]) < 1e-9 and abs(lat0-ANCHOR[1]) < 1e-9
    return [[(lon-lon0)*111320*math.cos(math.radians(lat0)), (lat-lat0)*110540]
            for lon, lat in ll]

class F:
    """Bespoke local frame: u along principal facade, v inward/depth (m)."""
    def __init__(s, ox, oy, deg):
        s.o = (ox, oy); s.deg = deg; a = math.radians(deg)
        s.eu = (math.cos(a), math.sin(a)); s.ev = (-math.sin(a), math.cos(a))
    def T(s, u, v): return [s.o[0]+u*s.eu[0]+v*s.ev[0], s.o[1]+u*s.eu[1]+v*s.ev[1]]
    def seg(s, u0, v0, u1, v1): return (s.T(u0, v0), s.T(u1, v1))
    def walls(s, B, u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for a, b in [s.seg(u0, v0, u1, v0), s.seg(u1, v0, u1, v1),
                     s.seg(u1, v1, u0, v1), s.seg(u0, v1, u0, v0)]:
            B.wall(a, b, h, mat, h0, 0)
    def cap(s, B, u0, u1, v0, v1, h, mat="roof"):
        a, b, c, d = s.T(u0, v0), s.T(u1, v0), s.T(u1, v1), s.T(u0, v1)
        B.g.quad(mat, P(a, h), P(b, h), P(c, h), P(d, h), u=3, v=2, normal=[0, 1, 0])
    def slab(s, B, u0, u1, v0, v1, h0, h1, mat="wall"):
        s.walls(B, u0, u1, v0, v1, h1, mat, h0); s.cap(B, u0, u1, v0, v1, h1, mat)
    def tri(s, B, p1, p2, p3, mat="wall"):
        B.g.triangle(mat, P(s.T(p1[0], p1[1]), p1[2]), P(s.T(p2[0], p2[1]), p2[2]),
                     P(s.T(p3[0], p3[1]), p3[2]))
    def quad3(s, B, pts, mat="roof"):
        B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts], u=3, v=2)
    def gable(s, B, u0, u1, v0, v1, eave, ridge, axis="u", mat="roof", gmat="wall", over=0.3):
        if axis == "u":  # ridge along u, gable faces at u ends
            vm = (v0+v1)/2
            s.quad3(B, [(u0-over, v0-over, eave), (u1+over, v0-over, eave),
                        (u1+over, vm, ridge), (u0-over, vm, ridge)], mat)
            s.quad3(B, [(u1+over, v1+over, eave), (u0-over, v1+over, eave),
                        (u0-over, vm, ridge), (u1+over, vm, ridge)], mat)
            s.tri(B, (u0, v0, eave), (u0, v1, eave), (u0, vm, ridge), gmat)
            s.tri(B, (u1, v1, eave), (u1, v0, eave), (u1, vm, ridge), gmat)
        else:  # ridge along v, gable faces at v ends
            um = (u0+u1)/2
            s.quad3(B, [(u1+over, v0-over, eave), (u1+over, v1+over, eave),
                        (um, v1+over, ridge), (um, v0-over, ridge)], mat)
            s.quad3(B, [(u0-over, v1+over, eave), (u0-over, v0-over, eave),
                        (um, v0-over, ridge), (um, v1+over, ridge)], mat)
            s.tri(B, (u0, v0, eave), (u1, v0, eave), (um, v0, ridge), gmat)
            s.tri(B, (u1, v1, eave), (u0, v1, eave), (um, v1, ridge), gmat)
    def hip(s, B, u0, u1, v0, v1, eave, top, inset, mat="roof", over=0.25):
        u0, u1, v0, v1 = u0-over, u1+over, v0-over, v1+over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            s.quad3(B, [(u0, v0, eave), (u1, v0, eave), (b, vm, top), (a, vm, top)], mat)
            s.quad3(B, [(u1, v1, eave), (u0, v1, eave), (a, vm, top), (b, vm, top)], mat)
            s.tri(B, (u1, v0, eave), (u1, v1, eave), (b, vm, top), mat)
            s.tri(B, (u0, v1, eave), (u0, v0, eave), (a, vm, top), mat)
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            s.quad3(B, [(u1, v0, eave), (u1, v1, eave), (um, b, top), (um, a, top)], mat)
            s.quad3(B, [(u0, v1, eave), (u0, v0, eave), (um, a, top), (um, b, top)], mat)
            s.tri(B, (u0, v1, eave), (u1, v1, eave), (um, b, top), mat)
            s.tri(B, (u1, v0, eave), (u0, v0, eave), (um, a, top), mat)
    def shed(s, B, u0, u1, v0, v1, h0, h1, mat="roof", over=0.25):
        s.quad3(B, [(u0-over, v0-over, h0), (u1+over, v0-over, h0),
                    (u1+over, v1+over, h1), (u0-over, v1+over, h1)], mat)
    def box_at(s, B, u, v, w, d, h0, h1, mat="trim"):
        x, y = s.T(u, v)
        B.g.box(mat, [x, (h0+h1)/2, -y], [w, h1-h0, d], yaw=-math.radians(s.deg))
    def col(s, B, u, v, h0, h1, r=0.14, mat="trim", square=False):
        x, y = s.T(u, v); B.column(x, y, h0, h1, r, mat, square)
    def chimney(s, B, u, v, h0, h1, w=0.8, mat="accent"):
        s.box_at(B, u, v, w, w, h0, h1, mat)
        s.box_at(B, u, v, w+0.18, w+0.18, h1-0.14, h1, "trim")
    def band(s, B, u0, u1, v0, v1, h0, h1, mat="trim", off=0.06):
        for a, b in [s.seg(u0, v0, u1, v0), s.seg(u1, v0, u1, v1),
                     s.seg(u1, v1, u0, v1), s.seg(u0, v1, u0, v0)]:
            B.strip(a, b, h0, h1, mat, off)

def write_candidate(B, slug, stage=3):
    # Stage 5: wall baseColorFactor=WALL with light pattern texture, so
    # brick/stone/stucco identity reads in preview (stage<=3 rendered beige)
    # and multiplies correctly in texture viewers.
    bm.facade_texture = (lambda color: plain_texture(TEXTURE)([0.96, 0.94, 0.9, 1])) if stage >= 5 else plain_texture(TEXTURE)
    bm.OUT = HERE
    model = {"slug": slug, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination (see README.md)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": WALL,
             "roofColor": ROOF, "accentColor": ACCENT, "eaveHeightM": EAVE,
             "totalHeightM": TOTAL, "heightNote": NOTE}
    res = bm.write_gltf(model, B.g, b"")
    p = HERE/f"{slug}.gltf"; d = json.loads(p.read_text())
    d["extras"] = {"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), models/model-anchors.json",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled."}
    if stage >= 5:
        for _m in d["materials"]:
            if _m["name"] == "wall":
                _m["pbrMetallicRoughness"]["baseColorFactor"] = WALL
        d["extras"]["stage"] = 5
    p.write_text(json.dumps(d, separators=(",", ":")))
    return res

def main():
    for stage in (1, 2, 3, 5):  # stage 5 = sculptor round-5 judge-largest-fix
        B = build(stage)
        slug = "candidate" if stage == 5 else f"_stage{stage}"
        res = write_candidate(B, slug, stage)
        tris = render(str(HERE/f"{slug}.gltf"), str(HERE/f"iteration-{stage}.png"),
                      f"{REF} {NAME} - stage {stage}")
        pos = [v for m in B.g.materials.values() for v in m["positions"]]
        xs, ys, zs = pos[0::3], pos[1::3], pos[2::3]
        print(REF, "stage", stage, "tris", tris, "bytes", (HERE/f"{slug}.gltf").stat().st_size,
              "bounds x", round(min(xs),1), round(max(xs),1),
              "h", round(min(ys),1), round(max(ys),1),
              "z", round(min(zs),1), round(max(zs),1))
        if stage < 5: (HERE/f"{slug}.gltf").unlink()

FR = F(0, 0, 0.0)
EAVE_H, RIDGE = 4.5, 7.5

def build(stage):
    B = Builder(footprint_pts()); B.c = (0, -2)
    # stage 1: main hip-roof block + front porch component + south addition
    FR.walls(B, -4, 4, -6, 2.9, EAVE_H)
    FR.hip(B, -4, 4, -6, 2.9, EAVE_H, RIDGE, 3.2)
    FR.walls(B, -4.2, 0.1, 2.9, 4.9, 3.0)                      # enclosed front porch
    FR.slab(B, -4.35, 0.25, 2.75, 5.05, 3.0, 3.22, "roof")
    FR.walls(B, -4, 4, -10.3, -6, 3.1)                         # south hipped addition
    FR.hip(B, -4, 4, -10.3, -6, 3.1, 4.6, 2.4)
    # dominant front gable + cross gables
    FR.gable(B, -3.1, 0.9, 0.4, 3.05, EAVE_H, 7.15, axis="v", over=0.22)
    FR.gable(B, -4.1, -1.2, -4.6, -0.6, EAVE_H, 6.7, axis="u", over=0.2)
    FR.gable(B, 1.2, 4.1, -4.6, -0.6, EAVE_H, 6.7, axis="u", over=0.2)
    if stage >= 2:
        n = FR.seg(-4.2, 4.9, 0.1, 4.9)                        # north front
        B.door(n[0], n[1], 0.58, 1.0, 0.05, 2.4)
        B.disc(n[0], n[1], 0.30, 0.62, 1.85, "accent", 0.09, ring=True, seg=6)  # hex window
        ne = FR.seg(0.1, 2.9, 4, 2.9)                          # recessed east north wall
        B.rect(ne[0], ne[1], 0.38, 0.75, 1.1, 2.6); B.rect(ne[0], ne[1], 0.66, 0.75, 1.1, 2.6)
        g = FR.seg(-3.1, 3.05, 0.9, 3.05)                      # upper pair breaking pent roof
        B.rect(g[0], g[1], 0.40, 0.72, 4.35, 5.95); B.rect(g[0], g[1], 0.62, 0.72, 4.35, 5.95)
        w = FR.seg(-4, -6, -4, 2.9)                            # west wall
        B.rect(w[0], w[1], 0.30, 0.9, 1.1, 2.6)
        B.rect(w[0], w[1], 0.55, 0.62, 2.2, 3.3)               # four-light stair window
        B.rect(w[0], w[1], 0.78, 0.85, 3.5, 5.1)
        e = FR.seg(4, 2.9, 4, -6)                              # east wall
        B.rect(e[0], e[1], 0.35, 0.75, 1.1, 2.6); B.rect(e[0], e[1], 0.52, 0.75, 1.1, 2.6)
        B.rect(e[0], e[1], 0.45, 0.85, 3.5, 5.2)
        s = FR.seg(4, -10.3, -4, -10.3)                        # south addition
        B.door(s[0], s[1], 0.78, 1.7, 0.05, 2.45, double=True, transom=False)  # French doors
        for t in (0.16, 0.36, 0.56): B.rect(s[0], s[1], t, 0.85, 1.0, 2.55)
    if stage >= 5:  # ROUND 5 sculptor: widow's walk + decorated front gable + shingle separation
        FR.slab(B, -4.42, 0.32, 2.78, 5.08, 3.18, 3.38, "trim")  # widow's-walk deck over enclosed porch
        for u in (-4.3, -3.2, -2.2, -1.2, -0.2, 0.2): FR.col(B, u, 4.95, 3.38, 4.42, 0.06, "trim")
        for v in (3.0, 3.7, 4.4, 4.95): FR.col(B, -4.3, v, 3.38, 4.42, 0.06, "trim"); FR.col(B, 0.2, v, 3.38, 4.42, 0.06, "trim")
        FR.slab(B, -4.42, 0.32, 4.86, 5.04, 4.34, 4.50, "trim")  # walk rails, full perimeter
        FR.slab(B, -4.42, -4.24, 2.85, 5.04, 4.34, 4.50, "trim")
        FR.slab(B, 0.14, 0.32, 2.85, 5.04, 4.34, 4.50, "trim")
        FR.slab(B, -4.42, 0.32, 4.86, 5.04, 3.82, 3.96, "trim")
        g5 = FR.seg(-3.1, 3.08, 0.9, 3.08)                      # decorated front gable stickwork
        for t in (0.10, 0.30, 0.50, 0.70, 0.90):
            B.poly(g5[0], g5[1], t, 0.13, [(-.5, 4.55), (.5, 4.55), (.5, 6.75), (-.5, 6.75)], "trim", 0.11)
        for h in (5.05, 5.85, 6.55):
            B.poly(g5[0], g5[1], 0.5, 3.9, [(-.5, h), (.5, h), (.5, h+0.14), (-.5, h+0.14)], "trim", 0.11)
        B.disc(g5[0], g5[1], 0.5, 0.72, 6.28, "accent", 0.13, ring=True, seg=12)  # gable medallion
        FR.shed(B, -3.45, 1.25, 2.62, 3.42, 4.72, 4.32)         # pent-roof break, pronounced
        B.rect(g5[0], g5[1], 0.40, 0.80, 4.28, 6.02, mullions=2)  # paired window breaking pent roof
        B.rect(g5[0], g5[1], 0.62, 0.80, 4.28, 6.02, mullions=2)
        FR.band(B, -4, 4, -6, 2.9, 2.88, 3.62, "roof", 0.10)    # patterned-shingle band, wider
        for h in (3.08, 3.34): FR.band(B, -4, 4, -6, 2.9, h, h+0.09, "trim", 0.12)  # shingle courses
        FR.band(B, -4, 4, -6, 2.9, 0.0, 0.62, "trim", 0.10)     # stone foundation
        FR.band(B, -4, 4, -10.3, -6, 0.0, 0.55, "trim", 0.10)
        FR.box_at(B, 2.6, -3.5, 0.78, 0.78, 5.5, 8.12, "wall")  # chimney brick/stone, not dark blue
        FR.box_at(B, 2.6, -3.5, 0.96, 0.96, 7.92, 8.18, "trim")
    if stage >= 3:
        FR.band(B, -4, 4, -6, 2.9, 0, 0.5, "trim", 0.06)       # stone foundation
        FR.band(B, -4, 4, -6, 2.9, 2.95, 3.55, "roof", 0.07)   # patterned-shingle band
        # pent roof strip across front gable base
        FR.shed(B, -3.3, 1.1, 2.75, 3.35, 4.55, 4.25)
        # widow's walk railing above NW porch
        FR.slab(B, -4.3, 0.2, 4.85, 5.0, 3.85, 4.0, "trim")
        FR.slab(B, -4.3, -4.15, 2.85, 5.0, 3.85, 4.0, "trim")
        for u in (-4.2, -3.2, -2.2, -1.2, -0.2): FR.col(B, u, 4.92, 3.22, 3.9, 0.045)
        # stickwork hint on front gable
        g = FR.seg(-3.1, 3.06, 0.9, 3.06)
        for t in (0.18, 0.5, 0.82):
            B.poly(g[0], g[1], t, 0.09, [(-.5, 4.6), (.5, 4.6), (.5, 6.6), (-.5, 6.6)], "trim", 0.09)
        FR.chimney(B, 2.6, -3.5, 5.6, 8.05, 0.65, "accent")
    return B

if __name__ == '__main__':
    main()
