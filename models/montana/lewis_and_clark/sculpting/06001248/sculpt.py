#!/usr/bin/env python3
"""Bespoke rebuild: Fisk House (06001248), 319 N. Rodney St., Helena.
TEXT-ONLY: Photos PDF is the NPS not-yet-digitized placeholder; sculpted
from Section 7 evidence in the county index + old docstring. Late
Victorian: two-story + attic, wood frame, stone foundation, clapboard
with decorative shingle band between floors, hipped roof with protruding
gabled bays W/S/E, west entry porch on four round columns, 8ft carved
door + sidelights, 9x3ft bay window north of porch, curved turret-like
south bay, north wrap porch to east rear, two-story hipped kitchen wing
east, two brick chimneys. Frame: u east/rear, v north, rotated -30deg."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "06001248", "bb0ba44d-3e99-4917-aba3-054748655028", "Fisk, Robert and Elizabeth, House"
WALL, ROOF, ACCENT, TEXTURE = [0.9, 0.85, 0.72, 1], [0.3, 0.26, 0.22, 1], [0.2, 0.22, 0.26, 1], "clapboard"
EAVE, TOTAL = 6.6, 9.6
NOTE = "TEXT-ONLY (Photos PDF not digitized). Eave 6.6m/ridge 9.6m inferred from two stories + attic; Overture ML height 4.12m set aside."
ANCHOR = (-112.03294478947369, 46.58741396842105)  # verified sculpt origin, models/model-anchors.json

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

def write_candidate(B, slug):
    bm.facade_texture = plain_texture(TEXTURE); bm.OUT = HERE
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
    p.write_text(json.dumps(d, separators=(",", ":")))
    return res

def main():
    for stage in (1, 2, 3):
        B = build(stage)
        slug = "candidate" if stage == 3 else f"_stage{stage}"
        res = write_candidate(B, slug)
        tris = render(str(HERE/f"{slug}.gltf"), str(HERE/f"iteration-{stage}.png"),
                      f"{REF} {NAME} - stage {stage}")
        pos = [v for m in B.g.materials.values() for v in m["positions"]]
        xs, ys, zs = pos[0::3], pos[1::3], pos[2::3]
        print(REF, "stage", stage, "tris", tris, "bytes", (HERE/f"{slug}.gltf").stat().st_size,
              "bounds x", round(min(xs),1), round(max(xs),1),
              "h", round(min(ys),1), round(max(ys),1),
              "z", round(min(zs),1), round(max(zs),1))
        if stage < 3: (HERE/f"{slug}.gltf").unlink()

FR = F(0.5, -0.5, -30.0)
EAVE_H, RIDGE = 6.6, 9.6

def porch(B, u0, u1, v0, v1, roof_h, cols):
    FR.slab(B, u0, u1, v0, v1, 0.0, 0.45, "trim")            # porch floor
    FR.slab(B, u0-0.15, u1+0.15, v0-0.15, v1+0.15, roof_h, roof_h+0.28, "roof")
    for u, v in cols: FR.col(B, u, v, 0.45, roof_h, 0.13)

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(1.5, 0)
    # stage 1: massing — main block, kitchen wing, south turret bay, gabled bays
    FR.walls(B, -5, 5, -5, 5, EAVE_H); FR.hip(B, -5, 5, -5, 5, EAVE_H, RIDGE, 3.4)
    FR.walls(B, 5, 9.5, -3.2, 3.2, 5.7); FR.hip(B, 5, 9.5, -3.2, 3.2, 5.7, 8.1, 2.6)
    x, y = FR.T(-0.5, -5.1)                                   # curved south bay
    B.g.cylinder("wall", [x, 0, -y], 1.95, EAVE_H, segments=18)
    B.g.cone("roof", [x, EAVE_H, -y], 2.25, 2.5, segments=18)
    FR.slab(B, -6.3, -5, -0.6, 2.6, 0, EAVE_H, "wall")        # west gabled bay
    FR.gable(B, -6.3, -4.2, -0.6, 2.6, EAVE_H, 8.7, axis="u")
    FR.slab(B, 1.2, 4.2, 5, 6.1, 0, EAVE_H, "wall")           # north gabled bay
    FR.gable(B, 1.2, 4.2, 4.2, 6.1, EAVE_H, 8.5, axis="v")
    if stage >= 2:
        porch(B, -7.6, -5, -4.6, -0.8, 3.35,
              [(-7.35, -4.35), (-7.35, -2.7), (-7.35, -1.05), (-6.1, -4.35)])  # 4 round cols
        w = FR.seg(-5, -4.6, -5, -0.8)
        B.door(w[0], w[1], 0.5, 1.15, 0.45, 2.9, transom=True)   # 8ft carved door
        B.rect(w[0], w[1], 0.24, 0.42, 1.2, 2.9); B.rect(w[0], w[1], 0.76, 0.42, 1.2, 2.9)
        FR.slab(B, -6.05, -5, 2.9, 5.0, 0.45, 3.1, "wall")       # 9x3ft bay window block
        bw = FR.seg(-6.05, 2.9, -6.05, 5.0)
        B.rect(bw[0], bw[1], 0.5, 1.5, 1.05, 2.75, mullions=2)
        B.rect(bw[0], bw[1], 0.14, 0.6, 1.05, 2.75); B.rect(bw[0], bw[1], 0.86, 0.6, 1.05, 2.75)
        porch(B, -5, 9.5, 5.0, 6.9, 3.3,                          # north wrap porch
              [(-4.6, 6.65), (-1.5, 6.65), (1.6, 6.65), (4.6, 6.65), (7.6, 6.65), (9.2, 6.65)])
        n = FR.seg(-5, 5, 5, 5)
        for t in (0.16, 0.38, 0.62, 0.86):
            B.rect(n[0], n[1], t, 0.95, 1.15, 2.75); B.rect(n[0], n[1], t, 0.95, 4.15, 5.75)
        s = FR.seg(5, -5, -5, -5)
        for t in (0.18, 0.82):
            B.rect(s[0], s[1], t, 0.95, 1.15, 2.75); B.rect(s[0], s[1], t, 0.95, 4.15, 5.75)
        e = FR.seg(9.5, -3.2, 9.5, 3.2)                           # kitchen wing east
        B.door(e[0], e[1], 0.5, 1.0, 0.1, 2.4)
        B.rect(e[0], e[1], 0.2, 0.85, 1.2, 2.6); B.rect(e[0], e[1], 0.8, 0.85, 1.2, 2.6)
        B.rect(e[0], e[1], 0.35, 0.85, 3.9, 5.2); B.rect(e[0], e[1], 0.65, 0.85, 3.9, 5.2)
        FR.chimney(B, 3.4, 4.2, 6.2, 9.9, 0.85)                   # north chimney
        FR.chimney(B, 3.4, -4.2, 6.2, 9.9, 0.85)                  # south chimney
    if stage >= 3:
        FR.band(B, -5, 5, -5, 5, 3.15, 3.75, "roof", 0.07)       # decorative shingle band
        FR.band(B, 5, 9.5, -3.2, 3.2, 3.15, 3.75, "roof", 0.07)
        FR.band(B, -5, 5, -5, 5, 0.0, 0.55, "trim", 0.05)         # stone foundation
        # spindle balustrade hint: rails on west + north porches
        FR.slab(B, -7.6, -7.42, -4.6, -0.8, 0.95, 1.12, "trim")
        FR.slab(B, -5, 9.5, 6.72, 6.9, 0.95, 1.12, "trim")
        for u in (-3.2, 0.2, 3.4):                                # attic dormers, south slope
            FR.slab(B, u-0.55, u+0.55, -4.9, -3.6, 6.55, 7.75, "wall")
            FR.gable(B, u-0.65, u+0.65, -5.0, -3.5, 7.75, 8.45, axis="v", over=0.1)
            d = FR.seg(u-0.55, -4.9, u+0.55, -4.9); B.rect(d[0], d[1], 0.5, 0.65, 6.8, 7.6)
    return B

if __name__ == '__main__':
    main()
