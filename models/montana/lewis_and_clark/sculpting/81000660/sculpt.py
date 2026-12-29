#!/usr/bin/env python3
"""Bespoke rebuild: Montana State Capitol (81000660) — landmark, extra care.
Evidence (index + old docstring): Neoclassical sandstone, 1909 granite
wings, five blocks, wings 90ft, copper dome 160ft, north Ionic portico +
35ft stair, semicircular radiating window, oeils-de-boeuf, rusticated
ground floor, pavilion colonnades on 1909 wings, platform pediments,
half-domes, Liberty statue, rear pediment + glass foyer. Text says five
portico columns, photos show four freestanding — modelled four, flagged.
Frame: u east, v north (footprint is near axis-aligned, x -64..64)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "81000660", "cebd2e6b-4ecf-428c-ad83-4131d3daec4a", "Montana State Capitol Building"
WALL, ROOF, ACCENT, TEXTURE = [0.78, 0.7, 0.58, 1], [0.34, 0.32, 0.3, 1], [0.3, 0.55, 0.5, 1], "ashlar"
EAVE, TOTAL = 20.5, 48.77
NOTE = "NRHP heights: wings 90ft=27.43m, copper dome 160ft=48.77m. Eave 20.5m wing cornice by proportion."
ANCHOR = (-112.01842927222222, 46.585727311111114)  # verified sculpt origin, models/model-anchors.json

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
WING_EAVE, WING_TOP = 20.5, 27.43

def windows(B, seg, ts, floors):
    for t in ts:
        for (h0, h1, arch) in floors:
            if arch: B.arch(seg[0], seg[1], t, 1.5, h0, h1, keystone=True)
            else: B.rect(seg[0], seg[1], t, 1.5, h0, h1, mullions=2)

FLOORS = [(1.6, 4.6, True), (7.2, 11.2, False), (13.4, 17.4, False)]

def wing(B, stage, x0, x1):
    FR.walls(B, x0, x1, -22, 13, WING_EAVE)
    if stage >= 5:  # ROUND 5: FLAT parapet roof (was pitched/hipped)
        for i in range(4):  # subdivided flat deck panels
            for j in range(5):
                FR.slab(B, x0+i*(x1-x0)/4, x0+(i+1)*(x1-x0)/4, -22+j*7, -22+(j+1)*7,
                        WING_EAVE-0.25, WING_EAVE+0.12, "roof")
        FR.band(B, x0, x1, -22, 13, WING_EAVE-0.15, WING_EAVE+0.95, "trim", 0.22)  # parapet/entablature
    else:
        FR.hip(B, x0, x1, -22, 13, WING_EAVE, WING_TOP, 9.0)
    if stage >= 2:
        ts = [i/6 for i in range(1, 6)]
        windows(B, FR.seg(x0, 13, x1, 13), ts, FLOORS)          # north
        windows(B, FR.seg(x1, -22, x0, -22), ts, FLOORS)        # south
        xe = x1 if x1 > 0 else x0
        windows(B, FR.seg(xe, -22, xe, 13), [i/7 for i in range(1, 7)], FLOORS)
    if stage >= 3:
        FR.band(B, x0, x1, -22, 13, 0, 5.6, "trim", 0.10)       # rusticated ground floor
        FR.band(B, x0, x1, -22, 13, 5.6, 6.15, "trim", 0.16)    # string course
        FR.band(B, x0, x1, -22, 13, 19.3, 20.5, "trim", 0.18)   # entablature/cornice
        # pavilion colonnade + platform pediment on north face
        cx = (x0+x1)/2
        for dx in (-6.6, -3.3, 0, 3.3, 6.6):
            FR.col(B, cx+dx, 14.1, 5.6, 18.6, 0.42)
        FR.slab(B, cx-8.6, cx+8.6, 13, 14.9, 18.6, 19.5, "trim")
        FR.tri(B, (cx-8.6, 14.9, 19.5), (cx+8.6, 14.9, 19.5), (cx, 14.9, 22.3), "wall")
        FR.quad3(B, [(cx-8.6, 14.9, 19.5), (cx, 14.9, 22.3), (cx, 13, 21.2), (cx-8.6, 13, 19.5)])
        FR.quad3(B, [(cx, 14.9, 22.3), (cx+8.6, 14.9, 19.5), (cx+8.6, 13, 19.5), (cx, 13, 21.2)])

def build(stage):
    B = Builder(footprint_pts()); B.c = (0, 0)
    # stage 1: five-block massing + dome silhouette
    wing(B, stage, -64, -36); wing(B, stage, 36, 64)
    FR.walls(B, -36, 36, -8, 16, 22.0)                          # central block
    if stage >= 5:  # ROUND 5: central FLAT parapet roof around dome drum
        for i in range(8):
            for j in range(3):
                FR.slab(B, -36+i*9, -36+(i+1)*9, -8+j*8, -8+(j+1)*8, 21.75, 22.12, "roof")
        FR.band(B, -36, 36, -8, 16, 21.85, 22.95, "trim", 0.22)
    else:
        FR.hip(B, -36, 36, -8, 16, 22.0, 26.0, 10.0)
    FR.walls(B, -36, -24, -10, 15, 20.5); FR.walls(B, 24, 36, -10, 15, 20.5)  # links
    B.g.cylinder("wall", [0, 24.5, -4], 9.2, 7.5, segments=28)  # dome drum
    B.g.sphere("accent", [0, 32.0, -4], 8.6, y_scale=0.92, segments=28, rings=14)  # copper dome
    B.g.cylinder("trim", [0, 39.2, -4], 2.3, 3.4, segments=16)  # lantern
    B.g.sphere("accent", [0, 42.4, -4], 2.5, y_scale=0.8, segments=16, rings=8)
    if stage >= 2:
        # north portico: four freestanding Ionic columns (photos) + pediment
        for dx in (-7.5, -2.5, 2.5, 7.5):
            FR.col(B, dx, 20.6, 4.2, 19.4, 0.55)
        FR.slab(B, -11, 11, 15.5, 22.0, 19.4, 20.6, "trim")     # entablature
        FR.tri(B, (-11, 22.0, 20.6), (11, 22.0, 20.6), (0, 22.0, 24.6), "wall")  # pediment
        FR.quad3(B, [(-11, 22.0, 20.6), (0, 22.0, 24.6), (0, 15.5, 23.4), (-11, 15.5, 20.6)])
        FR.quad3(B, [(0, 22.0, 24.6), (11, 22.0, 20.6), (11, 15.5, 20.6), (0, 15.5, 23.4)])
        s = FR.seg(-11, 22.0, 11, 22.0)
        B.disc(s[0], s[1], 0.5, 4.6, 21.9, "accent", 0.10, ring=True, seg=20)  # radiating window
        FR.slab(B, -11, 11, 15.5, 22.0, 0, 4.2, "trim")         # portico podium
        B.steps(*FR.seg(-11, 22.0, 11, 22.0), 0.5, w=17.0, top=4.2, n=7)  # 35ft stair (approx)
        ent = FR.seg(-11, 16, 11, 16)
        B.door(ent[0], ent[1], 0.5, 3.4, 4.2, 9.6, double=True, transom=False)
        windows(B, FR.seg(-36, 16, -12, 16), [0.2, 0.5, 0.8], FLOORS)
        windows(B, FR.seg(12, 16, 36, 16), [0.2, 0.5, 0.8], FLOORS)
        windows(B, FR.seg(36, -8, -36, -8), [i/9 for i in range(1, 9)], FLOORS[:2])
        # rear glass foyer + pediment
        if stage < 5: FR.slab(B, -5, 5, -16.5, -8, 0, 7.0, "accent")  # ROUND5: detached teal solid DELETED
        FR.tri(B, (-8, -10.5, 18.5), (8, -10.5, 18.5), (0, -10.5, 21.8), "wall")
        FR.slab(B, -8, 8, -11, -8, 17.6, 18.5, "trim")
    if stage >= 3:
        FR.band(B, -36, 36, -8, 16, 0, 5.6, "trim", 0.10)
        FR.band(B, -36, 36, -8, 16, 20.8, 22.0, "trim", 0.18)
        n = FR.seg(-36, 16, 36, 16)
        for t in (0.14, 0.30, 0.70, 0.86):                      # oeils-de-boeuf
            B.disc(n[0], n[1], t, 1.7, 19.0, "accent", 0.10, ring=True, seg=14)
        if stage < 5:  # ROUND5: spurious small/half domes DELETED
            for dx in (-30, 30):
                B.g.sphere("accent", [dx, 20.6, -2], 4.6, y_scale=0.62, segments=20, rings=10)
        for i in range(12):                                     # drum colonnade
            a = 2*math.pi*i/12
            B.column(9.55*math.cos(a), 4+9.55*math.sin(a), 25.2, 31.6, 0.30)
        B.g.cylinder("trim", [0, 31.6, -4], 9.9, 0.9, segments=28)  # drum entablature ring
        # Liberty statue to 48.77m
        B.g.cylinder("accent", [0, 44.2, -4], 0.55, 2.6, segments=10)
        B.g.cone("accent", [0, 46.6, -4], 0.85, 2.17, segments=10)
    if stage >= 5:  # ROUND 5 sculptor (Capitol priority): continuous colonnades + portico + rusticated base
        for (x0, x1) in ((-64, -36), (36, 64)):                 # wing colonnades, N + S, continuous
            for v, sgn in ((13.9, 1), (-22.9, -1)):
                for i in range(9):
                    x = x0 + 2.2 + i*(x1-x0-4.4)/8
                    FR.col(B, x, v, 5.6, 19.3, 0.46, "trim")
                FR.slab(B, x0+0.6, x1-0.6, min(v, v+sgn*1.1), max(v, v+sgn*1.1), 19.3, 20.55, "trim")  # entablature
                FR.slab(B, x0+0.6, x1-0.6, min(v, v+sgn*1.1), max(v, v+sgn*1.1), 5.15, 5.75, "trim")    # podium/string
            for h in (1.4, 2.8, 4.2):                           # rusticated ground floor courses
                FR.band(B, x0, x1, -22, 13, h, h+0.34, "accent", 0.13)
            windows(B, FR.seg(x0, 13, x1, 13), [i/9 for i in range(1, 9)], [(7.0, 11.4, False), (13.2, 17.8, False)])
            windows(B, FR.seg(x1, -22, x0, -22), [i/9 for i in range(1, 9)], [(7.0, 11.4, False), (13.2, 17.8, False)])
        for dx in (-7.5, -2.5, 2.5, 7.5):                       # central portico columns, strengthened
            FR.col(B, dx, 20.6, 4.2, 19.4, 0.68, "trim")
        FR.slab(B, -11.6, 11.6, 15.2, 22.3, 19.4, 20.9, "trim")  # portico entablature
        for h in (1.4, 2.8, 4.2): FR.band(B, -36, 36, -8, 16, h, h+0.34, "accent", 0.13)  # rusticated base, central
        for x in range(-33, 34, 6):                             # central south bay rhythm (was teal slits)
            if abs(x) > 8: windows(B, FR.seg(x-2.4, -8, x+2.4, -8), [0.5], [(7.0, 11.4, False), (13.2, 17.8, False)])
    return B

if __name__ == '__main__':
    main()
