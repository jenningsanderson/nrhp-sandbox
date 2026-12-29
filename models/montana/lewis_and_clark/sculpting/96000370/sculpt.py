#!/usr/bin/env python3
"""Bespoke rebuild: Stedman Foundry (96000370), 2650 Euclid Ave., Helena.
Evidence: three parallel rough-limestone buildings; tall central gable
masses with full-length lower shed appendages; 11 large openings
alternating stone piers (machine shop south); projecting entrance gable
on knee braces; boarded clerestory; star-shaped tie-rod fittings;
3-story pattern house. FOOTPRINT MISMATCH: 42x19m polygon cannot contain
all three — machine shop (south) + foundry (north) + link modelled,
pattern house flagged outside footprint. Frame u along complex (21.6deg)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "96000370", "d0c074b4-41f7-437e-a5ed-36a3afe3ef90", "Stedman Foundry and Machine Company"
WALL, ROOF, ACCENT, TEXTURE = [0.66, 0.6, 0.5, 1], [0.42, 0.44, 0.46, 1], [0.2, 0.22, 0.24, 1], "stone"
EAVE, TOTAL = 5.2, 7.0
NOTE = "Central eave 5.2m/ridge 7.0m, shed eave 3.4m by photo proportion; Overture ML 6.18m is not a ridge measurement."
ANCHOR = (-112.0761182142857, 46.60879714285714)  # verified sculpt origin, models/model-anchors.json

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

FR = F(2, -1.5, 21.6)
U0, U1, EAVE_H, RIDGE, SHED = -19, 23, 5.2, 7.0, 3.4

def mill(B, stage, v_shed0, v_main0, v_main1, v_shed1, south_openings=False):
    FR.walls(B, U0, U1, v_main0, v_main1, EAVE_H)              # tall central bay
    FR.gable(B, U0, U1, v_main0, v_main1, EAVE_H, RIDGE, axis="u", over=0.35)
    FR.walls(B, U0, U1, v_shed0, v_main0, SHED)                # shed appendage(s)
    FR.shed(B, U0, U1, v_shed0, v_main0, SHED, EAVE_H-0.55)
    if v_shed1 > v_main1:
        FR.walls(B, U0, U1, v_main1, v_shed1, SHED)
        FR.shed(B, U0, U1, v_main1, v_shed1, EAVE_H-0.55, SHED)
    if stage >= 2:
        s = FR.seg(U0, v_shed0, U1, v_shed0)
        n = 11 if south_openings else 9
        for i in range(n):                                     # large openings between piers
            B.rect(s[0], s[1], (i+0.5)/n, 2.15, 0.35, 2.95, mullions=2)
        c = FR.seg(U0, v_main0, U1, v_main0)                   # boarded clerestory above shed
        B.strip(c[0], c[1], EAVE_H-0.85, EAVE_H-0.15, "accent", 0.07)
        for ue, vv in ((U0, (v_shed0+v_shed1)/2), (U1, (v_shed0+v_shed1)/2)):
            e = FR.seg(ue, v_shed0, ue, v_shed1)               # end loading doors
            B.rect(e[0], e[1], 0.5, 3.0, 0.05, 3.3, mullions=2)
            B.rect(e[0], e[1], 0.5, 1.4, 4.0, 5.9)             # gable window

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(2, -1.5)
    # stage 1+2: two mill buildings + concrete link (pattern house excluded, flagged)
    mill(B, stage, -11, -6, -2, -2, south_openings=True)       # machine shop (south shed only)
    mill(B, stage, -1, 1.5, 5.5, 8)                            # foundry (sheds both sides)
    FR.walls(B, -6, 10, -2, -1, 3.1); FR.cap(B, -6, 10, -2, -1, 3.1)  # concrete link
    if stage >= 2:
        # projecting entrance gable on knee braces, machine shop centre-south
        FR.slab(B, 0.6, 3.4, -12.3, -11, 2.95, 3.15, "roof")
        FR.gable(B, 0.6, 3.4, -12.3, -10.8, 3.15, 4.05, axis="v", over=0.12)
        for u in (0.85, 3.15):
            FR.quad3(B, [(u-0.09, -11.0, 2.0), (u+0.09, -11.0, 2.0),
                         (u+0.09, -12.15, 3.05), (u-0.09, -12.15, 3.05)], "accent")  # knee brace
        FR.chimney(B, 20.5, 3.5, 5.6, 8.0, 0.9)                # brick chimney remnant, foundry east
    if stage >= 5:  # ROUND 5 sculptor: 11-opening stone-pier rhythm + clerestory + knee-braced entrance
        s5 = FR.seg(U0, -11, U1, -11)                           # machine-shop primary (south) elevation
        for i in range(11):                                     # 11 large openings
            B.rect(s5[0], s5[1], (i+0.5)/11, 2.55, 0.30, 3.02, mullions=3)
        for i in range(12):                                     # stone piers alternating
            u = U0 + i*(U1-U0)/11
            FR.box_at(B, u, -11.12, 0.95, 0.42, 0.0, 3.38, "trim")
            B.disc(s5[0], s5[1], i/11, 0.5, 3.62, "accent", 0.16, seg=8)  # star tie-rod anchors
        c5 = FR.seg(U0, -6, U1, -6)                             # boarded clerestory above shed roof
        B.strip(c5[0], c5[1], 4.28, 5.08, "accent", 0.12)
        for i in range(23):
            B.poly(c5[0], c5[1], i/22, 0.14, [(-.5, 4.28), (.5, 4.28), (.5, 5.08), (-.5, 5.08)], "trim", 0.15)
        FR.slab(B, 0.25, 3.75, -12.85, -10.9, 3.02, 3.28, "roof")  # projecting entrance gable, enlarged
        FR.gable(B, 0.25, 3.75, -12.85, -10.75, 3.28, 4.35, axis="v", over=0.14)
        e5 = FR.seg(0.25, -12.85, 3.75, -12.85)
        B.door(e5[0], e5[1], 0.5, 1.7, 0.05, 2.85, double=True, transom=False)
        for u in (0.55, 3.45):                                  # knee braces, thick
            FR.quad3(B, [(u-0.20, -11.0, 1.75), (u+0.20, -11.0, 1.75),
                         (u+0.20, -12.65, 3.18), (u-0.20, -12.65, 3.18)], "accent")
            FR.col(B, u, -12.55, 0, 3.05, 0.13, "accent")
        FR.band(B, U0, U1, -11, -6, 3.30, 3.52, "trim", 0.10)   # shed eave course, separation
        FR.band(B, -6, 10, -2, -1, 0.0, 3.1, "accent", 0.06)    # concrete link recess (3-building separation)
    if stage >= 3:
        w = FR.seg(U0, -11, U0, -2)
        for t in (0.25, 0.5, 0.75):                            # star tie-rod fittings (discs)
            B.disc(w[0], w[1], t, 0.55, 4.3, "accent", 0.10, seg=8)
        FR.band(B, U0, U1, -6, -2, EAVE_H-0.25, EAVE_H, "trim", 0.06)   # open box cornice hint
        FR.band(B, U0, U1, 1.5, 5.5, EAVE_H-0.25, EAVE_H, "trim", 0.06)
    return B

if __name__ == '__main__':
    main()
