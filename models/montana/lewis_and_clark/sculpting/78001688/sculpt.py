#!/usr/bin/env python3
"""Bespoke rebuild: Wassweiler Hotel (78001688), W of Helena on U.S. 12.
Evidence: one-story red brick hotel on fieldstone foundation, steep gable
roof, L-shaped older part + lower gabled east addition + shed-roof west
addition, wood porch across south front, segmental-arched double-hung
windows with carved caps, four brick chimneys, no north windows except
basement door. Separate rubble-stone bathhouse (contributing #2) is NOT
in this footprint — excluded, flagged. Frame u NE along SE front."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "78001688", "d481ed87-bdd0-4141-a96f-bf9ebb712785", "Wassweiler Hotel and Bath Houses"
WALL, ROOF, ACCENT, TEXTURE = [0.58, 0.28, 0.2, 1], [0.3, 0.26, 0.24, 1], [0.2, 0.22, 0.26, 1], "brick"
EAVE, TOTAL = 3.4, 6.75
NOTE = "Eave 3.4m/ridge 6.75m from index; one-story brick hotel proportions from 1978 photos."
ANCHOR = (-112.10602388888888, 46.597463777777776)  # verified sculpt origin, models/model-anchors.json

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

FR = F(1.4, -8.8, 41.8)
EAVE_H, RIDGE = 3.4, 6.75

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, 5)
    # stage 1: main block + east gabled wing + west shed addition
    FR.walls(B, -4.5, 5.5, 0, 11, EAVE_H)
    FR.gable(B, -4.5, 5.5, 0, 11, EAVE_H, RIDGE, axis="u")
    FR.walls(B, 5.5, 9.5, 0, 8, 3.0)
    FR.gable(B, 5.5, 9.5, 0, 8, 3.0, 5.5, axis="v")
    FR.walls(B, -8.5, -4.5, 0, 9, 2.9)
    FR.shed(B, -8.5, -4.5, -0.2, 9.2, 3.6, 2.9)
    if stage >= 2:
        FR.slab(B, -6.5, 8.5, -2.0, 0, 0, 0.4, "trim")         # porch floor
        FR.shed(B, -6.7, 8.7, -2.2, 0.15, 2.75, 3.35)          # porch roof
        for u in (-6.2, -3.4, -0.6, 2.2, 5.0, 8.2):
            FR.col(B, u, -1.8, 0.4, 2.8, 0.11)
        s = FR.seg(-8.5, 0, 9.5, 0)                            # south front
        B.door(s[0], s[1], 0.52, 1.05, 0.4, 2.55)
        for t in (0.10, 0.26, 0.38, 0.66, 0.80, 0.93):
            B.arch(s[0], s[1], t, 0.9, 1.05, 2.65)
        e = FR.seg(9.5, 0, 9.5, 8)
        B.arch(e[0], e[1], 0.4, 0.9, 1.05, 2.6); B.rect(e[0], e[1], 0.5, 0.7, 3.6, 4.7)
        w = FR.seg(-8.5, 9, -8.5, 0)
        B.arch(w[0], w[1], 0.5, 0.9, 1.0, 2.5)
        n = FR.seg(5.5, 11, -4.5, 11)                          # north: basement door only
        B.door(n[0], n[1], 0.5, 0.95, 0.05, 2.1, transom=False)
        for u, v in ((-3.2, 5.5), (0.6, 5.5), (4.2, 5.5), (7.5, 4.0)):  # four chimneys
            FR.chimney(B, u, v, RIDGE-1.6, RIDGE+0.75, 0.7, "wall")
    if stage >= 5:  # ROUND 5 sculptor: red-brick identity (wall baseColorFactor in write_candidate)
        # + native fieldstone foundation band + brick chimneys
        for (u0, u1, v0, v1) in ((-4.5, 5.5, 0, 11), (5.5, 9.5, 0, 8), (-8.5, -4.5, 0, 9)):
            FR.band(B, u0, u1, v0, v1, 0.0, 0.68, "trim", 0.11)   # fieldstone foundation, all parts
            FR.band(B, u0, u1, v0, v1, 0.30, 0.44, "accent", 0.13)  # fieldstone course line
            FR.band(B, u0, u1, v0, v1, 0.68, 0.86, "accent", 0.09)  # brick water table
        for u, v in ((-3.2, 5.5), (0.6, 5.5), (4.2, 5.5), (7.5, 4.0)):  # four BRICK chimneys (wall=red brick)
            FR.box_at(B, u, v, 0.82, 0.82, RIDGE-1.7, RIDGE+0.82, "wall")
            FR.box_at(B, u, v, 1.02, 1.02, RIDGE+0.62, RIDGE+0.88, "trim")
        s5 = FR.seg(-8.5, 0, 9.5, 0)                            # segmental-arch caps read on brick
        for t in (0.10, 0.26, 0.38, 0.66, 0.80, 0.93):
            B.arch(s5[0], s5[1], t, 1.02, 1.02, 2.72)
        for h in (1.45, 2.35):                                  # brick belt courses S
            B.strip(s5[0], s5[1], h, h+0.13, "trim", 0.07)
    if stage >= 3:
        FR.band(B, -4.5, 5.5, 0, 11, 0, 0.5, "trim", 0.06)     # fieldstone foundation
        FR.slab(B, -6.5, 8.5, -2.0, -1.82, 0.9, 1.05, "trim")  # porch rail
        s = FR.seg(-8.5, 0, 9.5, 0)
        for t in (0.10, 0.26, 0.38, 0.66, 0.80, 0.93):         # carved window caps
            B.poly(s[0], s[1], t, 1.15, [(-.5, 2.78), (.5, 2.78), (.5, 2.95), (-.5, 2.95)], "trim", 0.10)
    return B

if __name__ == '__main__':
    main()
