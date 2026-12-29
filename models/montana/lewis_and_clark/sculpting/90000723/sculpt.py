#!/usr/bin/env python3
"""Bespoke rebuild: Summit Lodge (90000723), Helena National Forest.
Evidence: board-and-batten wood frame, 60x25ft with 5ft jog at north end,
log pier foundation, rolled green asphalt roof, full-width east front
porch with log supports + unpeeled log railings, letter "M" in log at
railing centre, massive stone chimney through porch roof at north end,
6-light sliding sash, large plate glass north end. Frame: u north along
east facade, v west inward; footprint rectangle read as cabin+porch."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "90000723", "bdf61312-c44d-4ecf-9fe2-ca45840e00e6", "Summit Lodge"
WALL, ROOF, ACCENT, TEXTURE = [0.45, 0.34, 0.24, 1], [0.22, 0.38, 0.28, 1], [0.34, 0.24, 0.15, 1], "clapboard"
EAVE, TOTAL = 4.21, 5.76
NOTE = "Eave 4.21m/ridge 5.76m from index (Overture height); 60x25ft cabin per nomination."
ANCHOR = (-112.4537676, 46.7972474)  # verified sculpt origin, models/model-anchors.json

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

FR = F(3.75, 5.1, 127.8)  # origin east-facade midpoint, u north
EAVE_H, RIDGE = 4.21, 5.76

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, 5.5)
    # stage 1: cabin mass + north jog + porch mass + gable roof
    FR.walls(B, -9, 9, 2.3, 9.9, EAVE_H)
    FR.walls(B, 6.2, 9, 9.9, 11.4, EAVE_H)                    # 5ft north jog
    FR.gable(B, -9, 9, 2.3, 9.9, EAVE_H, RIDGE, axis="u")
    FR.shed(B, -9.2, 9.2, -0.2, 2.5, 3.15, 3.95)              # porch roof
    if stage >= 2:
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):  # log porch posts
            FR.col(B, u, 0.25, 0, 3.2, 0.14, "accent")
        FR.slab(B, -9, 9, 0.12, 0.38, 0.95, 1.10, "accent")   # log railing top rail
        FR.slab(B, -9, 9, 0.12, 0.38, 0.30, 0.42, "accent")
        e = FR.seg(-9, 2.3, 9, 2.3)                           # cabin east wall behind porch
        for t in (0.14, 0.30, 0.62, 0.78): B.rect(e[0], e[1], t, 1.15, 1.25, 2.75, mullions=2)
        B.door(e[0], e[1], 0.46, 1.05, 0.05, 2.45, transom=False)
        n = FR.seg(9, 2.3, 9, 11.4)                           # north end plate glass
        B.rect(n[0], n[1], 0.45, 2.6, 1.0, 3.1, mullions=3)
        s = FR.seg(-9, 9.9, -9, 2.3)
        B.rect(s[0], s[1], 0.5, 1.15, 1.25, 2.75, mullions=2)
        w = FR.seg(9, 9.9, -9, 9.9)                           # west rear (inferred)
        for t in (0.2, 0.4, 0.6, 0.8): B.rect(w[0], w[1], t, 1.15, 1.25, 2.75, mullions=2)
        FR.box_at(B, 8.1, 1.15, 1.25, 1.25, 0, 5.1, "trim")     # massive stone chimney thru porch roof
        FR.box_at(B, 8.1, 1.15, 1.5, 1.5, 4.95, 5.18, "trim")
    if stage >= 5:  # ROUND 5 sculptor: rebuild east porch as attached full-length porch
        FR.slab(B, -9.2, 9.2, -0.35, 2.45, 0.0, 0.28, "accent")  # porch deck, attached full length
        for i in range(9):                                      # own shed roof, subdivided panels (reads flat/shed, not main roof)
            u0 = -9.3 + i*2.07
            FR.shed(B, u0, u0+2.02, -0.55, 2.55, 3.02, 3.88)
        FR.slab(B, -9.35, 9.35, -0.62, -0.38, 2.82, 3.08, "accent")  # porch fascia beam
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):  # log supports, thicker
            FR.col(B, u, 0.18, 0.28, 2.95, 0.21, "accent")
        FR.slab(B, -9.0, 9.0, 0.02, 0.34, 1.02, 1.20, "accent")  # unpeeled-log top rail
        FR.slab(B, -9.0, 9.0, 0.02, 0.34, 0.34, 0.50, "accent")  # bottom rail
        for u in [x*0.9-8.55 for x in range(20)]:               # log balusters
            if abs(u) > 1.15: FR.col(B, u, 0.18, 0.42, 1.08, 0.055, "accent")
        FR.slab(B, -1.18, 1.18, -0.02, 0.10, 0.30, 1.24, "trim")  # M backing panel (contrast)
        for (u0, h0, u1, h1) in [(-0.92, 0.36, -0.92, 1.14), (-0.92, 1.14, 0.0, 0.62),
                                 (0.0, 0.62, 0.92, 1.14), (0.92, 1.14, 0.92, 0.36)]:  # central log 'M', enlarged
            FR.quad3(B, [(u0-0.11, -0.04, h0), (u0+0.11, -0.04, h0),
                         (u1+0.11, -0.04, h1), (u1-0.11, -0.04, h1)], "accent")
        FR.box_at(B, 8.05, 1.05, 1.55, 1.55, 0, 5.35, "trim")   # massive stone chimney thru porch roof, N end
        FR.box_at(B, 8.05, 1.05, 1.85, 1.85, 5.18, 5.48, "accent")
        for h in (1.3, 2.6, 3.9): FR.box_at(B, 8.05, 1.05, 1.62, 1.62, h, h+0.16, "accent")  # stone courses
        e5 = FR.seg(-9, 2.3, 9, 2.3)                            # board-and-batten + 6-light sash rhythm
        for i in range(19):
            B.poly(e5[0], e5[1], i/18, 0.10, [(-.5, 0.3), (.5, 0.3), (.5, 4.05), (-.5, 4.05)], "accent", 0.06)
        for t in (0.14, 0.30, 0.62, 0.78): B.rect(e5[0], e5[1], t, 1.25, 1.20, 2.85, mullions=3)
        FR.band(B, -9, 9, 2.3, 9.9, 0.0, 0.42, "trim", 0.08)    # log-pier/stone foundation band
    if stage >= 3:
        # log letter "M" at railing centre: four slanted log pieces
        for (u0, h0, u1, h1) in [(-0.85, 0.42, -0.85, 0.95), (-0.85, 0.95, 0.0, 0.55),
                                 (0.0, 0.55, 0.85, 0.95), (0.85, 0.95, 0.85, 0.42)]:
            FR.quad3(B, [(u0-0.07, 0.25, h0), (u0+0.07, 0.25, h0),
                         (u1+0.07, 0.25, h1), (u1-0.07, 0.25, h1)], "accent")
        for u in (-8, -5, -2, 1, 4, 7):                       # log pier foundation hints
            FR.col(B, u, 2.5, -0.55, 0.05, 0.17, "accent")
            FR.col(B, u, 9.7, -0.55, 0.05, 0.17, "accent")
        FR.band(B, -9, 9, 2.3, 9.9, EAVE_H-0.22, EAVE_H, "accent", 0.05)  # eave trim board
    return B

if __name__ == '__main__':
    main()
