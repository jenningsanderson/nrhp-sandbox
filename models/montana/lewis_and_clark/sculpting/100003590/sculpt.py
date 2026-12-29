#!/usr/bin/env python3
"""Bespoke rebuild: Lyman-Neel Residence (100003590), 309 N. Rodney St.
Evidence: faces west, stucco over clapboard, two-story rectangular +
one-story rear addition, steeply pitched intersecting gables, pyramidal
roof caps attic on west, open porch spans facade on six Ionic columns,
glass bay-vestibule centre, bay windows both stories south, leaded-glass
transom, south exterior brick chimney, saltbox rear addition ridge E-W.
Frame: u north->south along west facade, v east inward (rotated grid)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "100003590", "cb88f821-2d7f-403a-9548-6daec941b387", "Lyman-Neel Residence"
WALL, ROOF, ACCENT, TEXTURE = [0.92, 0.88, 0.78, 1], [0.24, 0.22, 0.22, 1], [0.2, 0.24, 0.28, 1], "ashlar"
EAVE, TOTAL = 6.1, 9.5
NOTE = "Eave 6.1m/ridge 9.5m by photo proportion (two stories + attic); Overture ML 4.94m set aside as one-story."
ANCHOR = (-112.03310048125, 46.58725265)  # verified sculpt origin, models/model-anchors.json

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

FR = F(-9.0, 1.6, -119.0)  # eu = (-0.485,-0.875) N->S, ev east inward
EAVE_H, RIDGE = 6.1, 9.5

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(5.5, 6)
    # stage 1: main block + rear saltbox addition + intersecting roofs
    FR.walls(B, 0, 11, 0, 9, EAVE_H)
    FR.gable(B, 0, 11, 0, 9, EAVE_H, RIDGE, axis="v")          # main E-W ridge
    FR.gable(B, 0, 5.2, -0.2, 6.5, EAVE_H, 9.1, axis="v", over=0.25)  # north front gable mass
    FR.hip(B, 3.4, 7.6, -0.4, 3.8, EAVE_H+0.55, 9.35, 2.0)    # pyramidal attic cap, west
    if stage >= 5:  # ROUND 5: rear addition = documented ONE-story saltbox (was near-2-story blank)
        FR.walls(B, 2, 9, 9, 17, 3.0)
        FR.shed(B, 2, 9, 8.8, 17.2, 4.05, 3.05)
        FR.tri(B, (2, 9, 3.0), (2, 17, 3.0), (2, 9, 4.05)); FR.tri(B, (9, 17, 3.0), (9, 9, 3.0), (9, 9, 4.05))
    else:
        FR.walls(B, 2, 9, 9, 17, 3.3)                          # rear addition
        FR.shed(B, 2, 9, 8.8, 17.2, 5.6, 3.35)                 # saltbox slope
        FR.tri(B, (2, 9, 3.3), (2, 17, 3.3), (2, 9, 5.6)); FR.tri(B, (9, 17, 3.3), (9, 9, 3.3), (9, 9, 5.6))
    if stage >= 2:
        FR.slab(B, -0.2, 11.2, -2.1, 0, 0, 0.5, "trim")        # porch floor (stone)
        FR.slab(B, -0.35, 11.35, -2.25, 0.1, 3.55, 3.85, "roof")  # near-flat porch roof
        for u in (0.25, 1.05, 4.35, 6.65, 9.95, 10.75):        # six Ionic columns (pairs at corners/entry)
            FR.col(B, u, -1.85, 0.5, 3.55, 0.15)
        if stage < 5: FR.slab(B, 4.45, 6.55, -1.15, 0, 0.5, 3.55, "accent")  # glass bay-vestibule (stage5: glazed frame below)
        w = FR.seg(0, 0, 11, 0)
        B.door(w[0], w[1], 0.5, 1.05, 0.5, 2.85)
        for t in (0.16, 0.84):
            B.rect(w[0], w[1], t, 1.0, 1.25, 2.85); B.rect(w[0], w[1], t, 1.0, 4.25, 5.75)
        B.rect(w[0], w[1], 0.5, 1.1, 4.25, 5.75)
        # south two-story bay
        FR.slab(B, 11, 12.15, 2.6, 6.4, 0, 6.0, "wall")
        FR.hip(B, 10.9, 12.3, 2.45, 6.55, 6.0, 7.15, 1.5)
        sb = FR.seg(12.15, 2.6, 12.15, 6.4)
        B.rect(sb[0], sb[1], 0.5, 1.7, 1.05, 2.95, mullions=2)  # picture + leaded transom
        B.rect(sb[0], sb[1], 0.5, 1.7, 3.15, 3.55)
        B.rect(sb[0], sb[1], 0.5, 1.7, 4.15, 5.65, mullions=2)
        FR.chimney(B, 11.35, 8.2, 0, 8.3, 0.85)                 # south exterior chimney
        n = FR.seg(0, 9, 0, 0)
        B.rect(n[0], n[1], 0.35, 0.85, 4.25, 5.75); B.rect(n[0], n[1], 0.55, 0.85, 4.25, 5.75)
        B.rect(n[0], n[1], 0.45, 0.9, 1.25, 2.85)
        for t in (0.25, 0.5, 0.75):                             # rear addition north windows
            r = FR.seg(2, 9, 2, 17); B.rect(r[0], r[1], t, 0.9, 1.15, 2.6)
    if stage >= 5:  # ROUND 5 sculptor: centred glass bay-vestibule, 2-story bay behind Ionic porch
        FR.slab(B, 4.35, 6.65, -1.28, -1.08, 0.5, 3.55, "accent")  # glazed front
        FR.slab(B, 4.35, 4.55, -1.28, 0, 0.5, 3.55, "accent"); FR.slab(B, 6.45, 6.65, -1.28, 0, 0.5, 3.55, "accent")  # glazed cheeks
        for u in (4.45, 5.02, 5.5, 5.98, 6.55): FR.col(B, u, -1.22, 0.5, 3.55, 0.07, "trim")  # vestibule mullions
        FR.slab(B, 4.30, 6.70, -1.35, 0.05, 3.02, 3.30, "trim")  # leaded-glass transom band
        FR.slab(B, 4.30, 6.70, -1.38, 0.08, 3.48, 3.72, "trim")  # vestibule cap
        w5 = FR.seg(0, 0, 11, 0)                                # upper bay window, centred, behind porch
        B.rect(w5[0], w5[1], 0.5, 1.9, 4.05, 5.95, mullions=3)
        B.poly(w5[0], w5[1], 0.5, 2.15, [(-.5, 5.95), (.5, 5.95), (.5, 6.22), (-.5, 6.22)], "trim", 0.10)
        for u in (0.25, 1.05, 4.35, 6.65, 9.95, 10.75):         # Ionic columns read
            FR.col(B, u, -1.85, 0.5, 3.55, 0.20, "trim")
            FR.box_at(B, u, -1.85, 0.52, 0.52, 3.32, 3.58, "trim")  # capitals
        r5 = FR.seg(2, 17, 9, 17)                               # rear addition windows (one-story)
        for t in (0.25, 0.5, 0.75): B.rect(r5[0], r5[1], t, 0.95, 1.05, 2.55)
        FR.band(B, 2, 9, 9, 17, 2.78, 3.02, "trim", 0.07)       # rear eave course
    if stage >= 3:
        FR.band(B, 0, 11, 0, 9, 0, 0.55, "trim", 0.05)          # stone foundation
        FR.band(B, 0, 11, 0, 9, EAVE_H-0.3, EAVE_H, "trim", 0.06)  # cornice
        for u in (2.2, 8.8):                                    # shed dormers
            FR.slab(B, u-0.6, u+0.6, 0.4, 2.2, 6.5, 7.6, "wall")
            FR.shed(B, u-0.7, u+0.7, 0.3, 2.3, 7.85, 7.6)
            d = FR.seg(u-0.6, 0.4, u+0.6, 0.4); B.rect(d[0], d[1], 0.5, 0.7, 6.75, 7.45)
        FR.chimney(B, 5.5, 10.5, 4.6, 7.4, 0.7)                 # interior-slope chimney
    return B

if __name__ == '__main__':
    main()
