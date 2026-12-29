#!/usr/bin/env python3
"""Bespoke rebuild: Western Life Insurance Helena Branch (12000784),
600 N. Park Ave. Evidence: 1962 Modern, one-and-two-story T footprint,
flat roofs; one-story south wing abuts two-story north wing at centre;
entry east at junction, deep eaves/sloped soffit; curtain wall 3 bays
4-5-4, blue-tint ribbon, turquoise panels above/below; pink granite
veneer easterly third of south facade + east end; north curtain 3 bays,
ceramic-tile piers, turquoise spandrels; screen-block wall upper south.
Frame u east, v north (T footprint axis-aligned)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "12000784", "f694e3dd-9961-4e0a-b44a-28711f529ed7", "Western Life Insurance Company Helena Branch Office"
WALL, ROOF, ACCENT, TEXTURE = [0.72, 0.48, 0.32, 1], [0.64, 0.53, 0.5, 1], [0.25, 0.62, 0.62, 1], "brick"
EAVE, TOTAL = 4.3, 7.2
NOTE = "One-story eave 4.3m (Overture ML 4.49m); two-story 7.2m by photo ratio (inferred). Index total 7.35m."
ANCHOR = (-112.04095275555557, 46.59371322222222)  # verified sculpt origin, models/model-anchors.json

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
H1, H2 = 4.3, 7.2

def curtain(B, seg, modules, h0=0.55, h1=3.55):
    """Turquoise panels above/below a ribbon window, segmented modules."""
    n, L = B.outward(seg[0], seg[1])
    for i in range(modules):
        t = (i+0.5)/modules; w = L/modules*0.92
        B.poly(seg[0], seg[1], t, w, [(-.5, h0), (.5, h0), (.5, h0+0.75), (-.5, h0+0.75)], "accent", 0.08)
        B.poly(seg[0], seg[1], t, w, [(-.5, h0+0.85), (.5, h0+0.85), (.5, h1-0.75), (-.5, h1-0.75)], "accent", 0.10)
        B.poly(seg[0], seg[1], t, w, [(-.5, h1-0.65), (.5, h1-0.65), (.5, h1), (-.5, h1)], "accent", 0.08)

def build(stage):
    B = Builder(footprint_pts()); B.c = (-1, 0)
    # stage 1: T massing — two-story north bar + one-story south stem, flat roofs
    FR.walls(B, -11, 8.2, 0, 8.6, H2)
    FR.slab(B, -11.3, 8.5, -0.3, 8.9, H2-0.35, H2, "roof")
    FR.walls(B, -5.7, 4.7, -13.9, 1, H1)
    FR.slab(B, -6.4, 5.4, -14.6, 1.2, H1-0.3, H1+0.18, "trim")  # deep eave slab
    if stage >= 2:
        curtain(B, FR.seg(4.7, -13.9, 4.7, -1.5), 12)           # stem east curtain (4-5-4 rhythm approx)
        curtain(B, FR.seg(-5.7, -1.5, -5.7, -13.9), 12)         # stem west curtain
        # pink granite veneer: easterly third of north-bar south face + east end (roof mat = pink)
        s = FR.seg(1.8, 0, 8.2, 0)
        B.poly(s[0], s[1], 0.5, 6.4, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.07)
        e = FR.seg(8.2, 0, 8.2, 8.6)
        B.poly(e[0], e[1], 0.5, 8.6, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.07)
        # north curtain: 3 bays, ceramic piers, turquoise spandrels, 2 floors
        n = FR.seg(-2, 8.6, 8.2, 8.6)
        curtain(B, n, 9, 0.55, 3.3); curtain(B, n, 9, 3.9, 6.65)
        for i in range(10):
            t = i/9
            B.poly(n[0], n[1], t, 0.42, [(-.5, 0.3), (.5, 0.3), (.5, 6.9), (-.5, 6.9)], "trim", 0.12)
        # entry vestibule east at junction
        FR.slab(B, 4.7, 6.3, -1.6, 1.2, 0, 3.5, "accent")
        FR.slab(B, 4.55, 6.45, -1.75, 1.35, 3.5, 3.85, "trim")
        d = FR.seg(6.3, -1.6, 6.3, 1.2)
        B.door(d[0], d[1], 0.5, 1.8, 0.05, 2.7, double=True, transom=False)
        # south end wall: brick above fascia + logo/sign panels
        se = FR.seg(4.7, -13.9, -5.7, -13.9)
        B.poly(se[0], se[1], 0.5, 5.5, [(-.5, 1.4), (.5, 1.4), (.5, 3.3), (-.5, 3.3)], "trim", 0.08)
    if stage >= 3:
        # concrete screen-block wall, upper south of north bar (west part)
        s = FR.seg(-10.5, 0, -6.2, 0)
        B.poly(s[0], s[1], 0.5, 4.3, [(-.5, 3.9), (.5, 3.9), (.5, 6.8), (-.5, 6.8)], "trim", 0.16)
        for i in range(7):
            B.poly(s[0], s[1], (i+0.5)/7, 0.34, [(-.5, 4.15), (.5, 4.15), (.5, 6.55), (-.5, 6.55)], "accent", 0.19)
        # exterior stair hint, west/south of north bar
        for i in range(6):
            FR.box_at(B, -6.6, -0.9-i*0.42, 1.5, 0.45, 0, 3.6-i*0.55, "trim")
        if stage < 5: FR.slab(B, -6, 2, 2, 6.5, H2, H2+0.85, "wall")  # rooftop penthouse (stage5: removed, wedge read)
        g = FR.seg(1.8, -0.02, 8.2, -0.02)                      # '600 N. PARK' panel (no lettering)
        B.poly(g[0], g[1], 0.5, 4.6, [(-.5, 5.6), (.5, 5.6), (.5, 6.35), (-.5, 6.35)], "trim", 0.11)
    if stage >= 5:  # ROUND 5 sculptor: FLAT roofs + deep eaves/sloped soffits + 4-5-4 + pink-granite wrap
        for i in range(5):                                      # north bar flat deck, subdivided panels
            for j in range(3):
                FR.slab(B, -11+i*3.84, -11+(i+1)*3.84, j*2.87, (j+1)*2.87, H2-0.16, H2+0.14, "roof")
        for i in range(3):                                      # south stem flat deck panels
            for j in range(5):
                FR.slab(B, -5.7+i*3.47, -5.7+(i+1)*3.47, -13.9+j*2.98, -13.9+(j+1)*2.98, H1-0.14, H1+0.16, "trim")
        FR.band(B, -11, 8.2, 0, 8.6, H2-0.42, H2+0.30, "trim", 0.34)   # deep eave fascia N bar
        FR.band(B, -5.7, 4.7, -13.9, 1, H1-0.40, H1+0.34, "trim", 0.42)  # deep eave fascia stem
        FR.quad3(B, [(4.7, -13.9, H1-0.75), (4.7, 1, H1-0.75), (5.35, 1, H1-0.05), (5.35, -13.9, H1-0.05)], "trim")  # sloped soffit E
        FR.quad3(B, [(-5.7, 1, H1-0.75), (-5.7, -13.9, H1-0.75), (-6.35, -13.9, H1-0.05), (-6.35, 1, H1-0.05)], "trim")  # sloped soffit W
        for seg in (FR.seg(4.7, -13.9, 4.7, -1.5), FR.seg(-5.7, -1.5, -5.7, -13.9)):  # 4-5-4 curtain pattern
            curtain(B, seg, 13)
            for t in (4/13, 9/13):                              # group piers between 4|5|4
                B.poly(seg[0], seg[1], t, 0.55, [(-.5, 0.35), (.5, 0.35), (.5, 3.75), (-.5, 3.75)], "trim", 0.16)
            for h in (1.28, 2.78):                              # turquoise spandrel/ribbon separation
                B.poly(seg[0], seg[1], 0.5, 12.0, [(-.5, h), (.5, h), (.5, h+0.16), (-.5, h+0.16)], "trim", 0.14)
        s5 = FR.seg(1.8, -0.05, 8.2, -0.05)                     # pink-granite wrap (roof mat), S+east+return
        B.poly(s5[0], s5[1], 0.5, 6.4, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.12)
        e5 = FR.seg(8.25, 0, 8.25, 8.6)
        B.poly(e5[0], e5[1], 0.5, 8.6, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.12)
        n5 = FR.seg(8.2, 8.65, 4.5, 8.65)
        B.poly(n5[0], n5[1], 0.5, 3.7, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.12)
        for h in (1.8, 3.6, 5.4):                               # granite panel joints
            B.poly(s5[0], s5[1], 0.5, 6.4, [(-.5, h), (.5, h), (.5, h+0.12), (-.5, h+0.12)], "trim", 0.15)
    return B

if __name__ == '__main__':
    main()
