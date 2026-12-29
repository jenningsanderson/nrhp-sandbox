#!/usr/bin/env python3
"""Bespoke rebuild: Childs Carriage House (95001263), 318 E. Sixth Ave., Helena.
Evidence (county index + old manual docstring, evidence only): 1.5-story
coursed native-stone barn, rectangular mass, clipped-gable (jerkinhead)
wood-shingle roof, cut-stone quoins SE corner, segmental brick arches +
heavy wooden sills; south facade to Sixth Ave: central carriage entrance
under heavy wooden lintel, gabled dormer centred above, east-offset former
panelled door infilled; east gable end door+window, pair in gable; west
three small first-floor windows, larger centred upper unit. Frame: u NE
along SE long facade (61.8deg, footprint long edge), v NW inward."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "95001263", "b51f0a49-6558-4dbf-9bbe-78dd14246cd1", "Childs Carriage House"
WALL, ROOF, ACCENT, TEXTURE = [0.62, 0.55, 0.45, 1], [0.38, 0.3, 0.22, 1], [0.16, 0.14, 0.12, 1], "stone"
EAVE, TOTAL = 4.3, 7.05
NOTE = "Eave 4.3m/ridge 7.05m: index total 7.05m (Overture height); 1.5-story stone barn proportions from nomination photos."
ANCHOR = (-112.0339291125, 46.587280625)  # verified sculpt origin, models/model-anchors.json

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

FR = F(5.9, 1.8, 61.8)   # origin on SE (south) facade midpoint
U0, U1, V1, EAVE_H, RIDGE = -7.5, 7.5, 10.5, 4.3, 7.05

def clipped_gable(B):
    """Jerkinhead: main slopes + clipped (hipped) gable tops at both ends."""
    vm, clip = V1/2, 1.6
    FR.quad3(B, [(U0, 0, EAVE_H), (U1, 0, EAVE_H), (U1-clip, vm, RIDGE), (U0+clip, vm, RIDGE)])
    FR.quad3(B, [(U1, V1, EAVE_H), (U0, V1, EAVE_H), (U0+clip, vm, RIDGE), (U1-clip, vm, RIDGE)])
    for ue, ur in ((U0, U0+clip), (U1, U1-clip)):  # clipped end slopes + gable walls below
        FR.quad3(B, [(ue, 0, EAVE_H), (ue, V1, EAVE_H), (ur, vm, RIDGE), (ur, vm, RIDGE)])
        FR.tri(B, (ue, 0, EAVE_H), (ue, V1, EAVE_H), (ue, vm, RIDGE-1.15))

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, V1/2)
    # stage 1: massing
    FR.walls(B, U0, U1, 0, V1, EAVE_H)
    clipped_gable(B)
    if stage >= 2:  # openings/features
        s = FR.seg(U0, 0, U1, 0)                       # south facade
        B.arch(s[0], s[1], 0.50, 3.1, 0.05, 3.15)      # central carriage entrance
        B.strip(s[0], s[1], 3.15, 3.45, "trim", 0.10)  # heavy wooden lintel band (centre reads via arch trim)
        B.arch(s[0], s[1], 0.78, 1.0, 0.75, 2.7)       # east-offset infilled door -> window
        B.arch(s[0], s[1], 0.20, 0.95, 1.15, 2.75)     # west south window
        # gabled dormer centred above entrance, on south slope
        FR.slab(B, -0.75, 0.75, 0.55, 2.3, 3.55, 5.15, "wall")
        FR.gable(B, -0.85, 0.85, 0.45, 2.4, 5.15, 5.95, axis="v", over=0.12)
        d = FR.seg(-0.75, 0.55, 0.75, 0.55); B.rect(d[0], d[1], 0.5, 0.85, 3.85, 4.95)
        e = FR.seg(U1, 0, U1, V1)                      # east gable end
        B.door(e[0], e[1], 0.30, 1.0, 0.05, 2.35, transom=False)
        B.arch(e[0], e[1], 0.68, 0.95, 1.15, 2.75)
        B.rect(e[0], e[1], 0.42, 0.7, 4.45, 5.55); B.rect(e[0], e[1], 0.58, 0.7, 4.45, 5.55)
        w = FR.seg(U0, V1, U0, 0)                      # west gable end
        for t in (0.22, 0.5, 0.78): B.arch(w[0], w[1], t, 0.7, 1.35, 2.55)
        B.rect(w[0], w[1], 0.5, 1.25, 4.35, 5.75)      # larger centred upper unit
        n = FR.seg(U1, V1, U0, V1)                     # rear (inferred fenestration)
        for t in (0.25, 0.5, 0.75): B.arch(n[0], n[1], t, 0.9, 1.15, 2.75)
    if stage >= 5:  # ROUND 5 sculptor: recompose south facade + sharpen clipped gable
        s5 = FR.seg(U0, 0, U1, 0)
        B.strip(s5[0], s5[1], 3.12, 3.48, "wall", 0.13)        # kill full-width lintel band
        B.arch(s5[0], s5[1], 0.50, 3.35, 0.05, 3.20)           # carriage entrance CENTRED under dormer
        B.poly(s5[0], s5[1], 0.50, 3.9, [(-.5, 3.18), (.5, 3.18), (.5, 3.52), (-.5, 3.52)], "trim", 0.16)  # heavy lintel, entrance only
        for t in (0.42, 0.50, 0.58):                           # carriage door leaves
            B.poly(s5[0], s5[1], t, 0.09, [(-.5, 0.08), (.5, 0.08), (.5, 2.95), (-.5, 2.95)], "trim", 0.12)
        B.poly(s5[0], s5[1], 0.78, 1.25, [(-.5, 0.35), (.5, 0.35), (.5, 2.85), (-.5, 2.85)], "wall", 0.10)  # east infilled door panel
        B.arch(s5[0], s5[1], 0.78, 0.85, 1.35, 2.75)           # window in infilled door
        B.arch(s5[0], s5[1], 0.20, 1.0, 1.10, 2.80)            # west window, brick-arch read
        d5 = FR.seg(-0.75, 0.55, 0.75, 0.55)                   # dormer centred on entrance axis
        B.rect(d5[0], d5[1], 0.5, 0.95, 3.80, 5.0, mullions=2)
        FR.slab(B, -0.95, 0.95, 0.40, 0.62, 5.02, 5.28, "trim")  # dormer cap frame
        FR.slab(B, U0+1.35, U1-1.35, V1/2-0.16, V1/2+0.16, RIDGE-0.06, RIDGE+0.14, "trim")  # ridge cap
        for ue, ur in ((U0, U0+1.6), (U1, U1-1.6)):            # clipped-gable end edges, sharpened
            FR.quad3(B, [(ue, 0, EAVE_H), (ue+ (0.28 if ue==U0 else -0.28), 0, EAVE_H),
                         (ur, V1/2, RIDGE), (ur, V1/2, RIDGE)], "trim")
            FR.quad3(B, [(ue, V1, EAVE_H), (ue+ (0.28 if ue==U0 else -0.28), V1, EAVE_H),
                         (ur, V1/2, RIDGE), (ur, V1/2, RIDGE)], "trim")
            FR.tri(B, (ue, 1.2, EAVE_H), (ue, V1-1.2, EAVE_H), (ue, V1/2, RIDGE-1.05), "wall")
        FR.band(B, U0, U1, 0, V1, 0.0, 0.45, "trim", 0.07)     # stone plinth / material separation
    if stage >= 3:  # refinement
        for i in range(6):  # cut-stone quoins, SE corner (u=U1,v=0), alternating
            FR.box_at(B, U1-0.05, 0.05, 0.62 if i % 2 else 0.42, 0.42 if i % 2 else 0.62,
                      i*0.72, i*0.72+0.66, "trim")
        FR.band(B, U0, U1, 0, V1, EAVE_H-0.28, EAVE_H-0.05, "trim", 0.05)  # eave course
        s = FR.seg(U0, 0, U1, 0)
        for t in (0.20, 0.78):  # heavy wooden sills
            B.poly(s[0], s[1], t, 1.25, [(-.5, 0.98), (.5, 0.98), (.5, 1.14), (-.5, 1.14)], "trim", 0.11)
        FR.chimney(B, -4.6, V1/2, RIDGE-0.7, RIDGE+0.55, 0.65, "wall")
    return B

if __name__ == '__main__':
    main()
