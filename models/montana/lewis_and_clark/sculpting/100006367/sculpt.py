#!/usr/bin/env python3
"""Bespoke rebuild: F.M. Mack General Store (100006367), 210 Main St.,
Augusta. NPS PDFs are not-digitized placeholders — evidence is Historic
Montana text ('frame building with paired bracketed cornice') + modern/
historic photographs (per index). White clapboard false-front store,
paired-bracket cornice, tall sign band (lettering not modelled),
clerestory band, storefront 4+4 panes flanking recessed double door,
panelled bulkheads, side walls stepping down to lower rear wing.
FOOTPRINT: merged ML blob; rooted on SE front edge. Frame u NE, v NW."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "100006367", "d8fb204a-ac16-43aa-a02f-2e78441ed19c", "F.M. Mack General Store"
WALL, ROOF, ACCENT, TEXTURE = [0.93, 0.91, 0.86, 1], [0.4, 0.38, 0.36, 1], [0.18, 0.22, 0.26, 1], "clapboard"
EAVE, TOTAL = 5.36, 6.4
NOTE = "Parapet 6.4m by photo proportion; Overture 5.36m treated as side eave, manifest total 8.56m rejected."
ANCHOR = (-112.39260122222223, 47.49233246666667)  # verified sculpt origin, models/model-anchors.json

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

FR = F(11.74, -5.04, 57.0)  # eu=(0.545,0.838) NE along front, ev NW inward
PARAPET = 6.4

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, 7)
    # stage 1: false-front main block, stepped sides, shed roof, rear wing
    f = FR.seg(-5.5, 0, 5.5, 0); B.wall(f[0], f[1], PARAPET, "wall", 0, 0)
    for sgn in (1, -1):
        for v0, v1, h in [(0, 5, 6.15), (5, 10, 5.55), (10, 14, 4.95)]:
            a, b = FR.seg(sgn*5.5, v0, sgn*5.5, v1)
            if sgn < 0: a, b = b, a
            B.wall(a, b, h, "wall", 0, 0)
    r = FR.seg(5.5, 14, -5.5, 14); B.wall(r[0], r[1], 4.95, "wall", 0, 0)
    FR.shed(B, -5.5, 5.5, 0.3, 14, 6.15, 4.95)
    FR.walls(B, -3.5, 3.5, 14, 20, 3.6)                        # rear wing
    FR.shed(B, -3.5, 3.5, 14, 20.2, 4.3, 3.6)
    if stage >= 2:
        s = FR.seg(-5.5, 0, 5.5, 0)
        B.poly(s[0], s[1], 0.5, 9.6, [(-.5, 4.55), (.5, 4.55), (.5, 5.75), (-.5, 5.75)], "trim", 0.07)  # sign band (blank)
        for t in (0.14, 0.27, 0.40, 0.60, 0.73, 0.86):         # clerestory panes
            B.rect(s[0], s[1], t, 0.95, 3.75, 4.35, trim=False)
        for t in (0.11, 0.24, 0.37, 0.63, 0.76, 0.89):         # storefront panes 4+4 (outer pair merged visually)
            B.rect(s[0], s[1], t, 1.15, 0.85, 3.45, trim=False)
        B.door(s[0], s[1], 0.5, 1.7, 0.05, 3.1, double=True)   # recessed double door + transom
        for t in (0.24, 0.76):                                 # panelled bulkheads
            B.poly(s[0], s[1], t, 3.6, [(-.5, 0.05), (.5, 0.05), (.5, 0.8), (-.5, 0.8)], "trim", 0.06)
        ne = FR.seg(5.5, 0, 5.5, 14)
        B.rect(ne[0], ne[1], 0.45, 0.9, 1.4, 2.9); B.rect(ne[0], ne[1], 0.75, 0.9, 1.4, 2.9)
        sw = FR.seg(-5.5, 14, -5.5, 0)
        B.door(sw[0], sw[1], 0.82, 0.95, 0.05, 2.35, transom=False)
        B.rect(sw[0], sw[1], 0.55, 0.9, 1.4, 2.9)
        FR.chimney(B, 1.8, 17.5, 3.4, 5.3, 0.65, "accent")     # rear-wing brick chimney
    if stage >= 3:
        FR.slab(B, -5.85, 5.85, -0.35, 0.15, PARAPET-0.18, PARAPET+0.05, "trim")  # cornice cap
        for i in range(9):                                     # paired brackets
            u = -4.8 + i*1.2
            FR.box_at(B, u-0.16, -0.12, 0.16, 0.34, PARAPET-0.72, PARAPET-0.18, "trim")
            FR.box_at(B, u+0.16, -0.12, 0.16, 0.34, PARAPET-0.72, PARAPET-0.18, "trim")
        FR.box_at(B, 5.55, -0.45, 0.12, 1.1, 3.9, 5.1, "trim")   # hanging blade sign (blank)
    return B

if __name__ == '__main__':
    main()
