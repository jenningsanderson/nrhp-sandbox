#!/usr/bin/env python3
"""Bespoke rebuild: Montana Veterans and Pioneers Memorial Building
(04001357), 225 North Roberts, Helena. Evidence: large flat-roofed
L-shaped asymmetrical reinforced concrete, Indiana limestone; north wing
three stories + daylight basement, south museum single story; 1970
one-story infill between wings, 1986 east addition; west entrance with
mahogany Minnesota granite surround, bronze doors, full-height recessed
curtain wall, golden insulating glass; flat canopy on square pillars;
blank museum limestone vs ribbon-window research wing. Frame u east,
v north (footprint near axis-aligned)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "04001357", "cf64e3ac-61df-42cb-9741-3480563edaff", "Montana Veterans and Pioneers Memorial Building"
WALL, ROOF, ACCENT, TEXTURE = [0.82, 0.78, 0.7, 1], [0.45, 0.44, 0.42, 1], [0.55, 0.38, 0.18, 1], "ashlar"
EAVE, TOTAL = 11.4, 13.15
NOTE = "North wing 11.4m (3 stories + daylight basement, photo proportion); museum 6.4m; Overture 6.93m is museum/main-block only. Total 13.15m incl. penthouse (index)."
ANCHOR = (-112.01590336086956, 46.586402856521744)  # verified sculpt origin, models/model-anchors.json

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
NORTH_H, MUSEUM_H, INFILL_H = 11.4, 6.4, 5.6

def zone(B, x0, x1, y0, y1, h):
    FR.walls(B, x0, x1, y0, y1, h)
    FR.slab(B, x0-0.25, x1+0.25, y0-0.25, y1+0.25, h-0.35, h, "roof")  # parapet cap

def build(stage):
    B = Builder(footprint_pts()); B.c = (4, -4)
    # stage 1: zoned flat-roof massing
    zone(B, -21, 32, 0, 27, NORTH_H)          # north research wing (+1986 east)
    zone(B, -21, 31, -12, 0, INFILL_H)        # 1970 infill
    zone(B, -18, 31, -32, -12, MUSEUM_H)      # museum wing
    zone(B, -18, -5, -38, -32, MUSEUM_H)      # SW museum projection
    if stage >= 2:
        # west entrance: granite surround, bronze doors, full-height curtain
        w = FR.seg(-21, 9, -21, -3)
        B.poly(w[0], w[1], 0.5, 7.5, [(-.5, 0), (.5, 0), (.5, 11.0), (-.5, 11.0)], "accent", 0.10)
        B.door(w[0], w[1], 0.5, 2.6, 0.05, 3.4, double=True, transom=False)
        for i in range(5):  # curtain mullions
            B.poly(w[0], w[1], 0.5+(i-2)*0.11, 0.14,
                   [(-.5, 0), (.5, 0), (.5, 11.0), (-.5, 11.0)], "trim", 0.14)
        FR.slab(B, -25.2, -21, -15, 3, 4.55, 4.95, "trim")       # canopy slab
        for y in (-14, -8, -2, 2): FR.col(B, -24.7, y, 0, 4.55, 0.30, "trim", square=True)
        # ribbon windows: north wing west + north, 3 floors
        for seg in (FR.seg(-21, 27, -21, 10), FR.seg(-21, 27, 32, 27)):
            for h0 in (1.7, 5.3, 8.9):
                B.poly(seg[0], seg[1], 0.5, 0.92*math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]),
                       [(-.5, h0), (.5, h0), (.5, h0+1.7), (-.5, h0+1.7)], "accent", 0.08)
        e = FR.seg(32, 27, 32, 0)                                  # east small square windows
        for t in (0.2, 0.4, 0.6, 0.8):
            for h0 in (2.0, 5.6, 9.2): B.rect(e[0], e[1], t, 1.1, h0, h0+1.1, trim=False)
        s = FR.seg(31, -32, -18, -32)                              # museum south: near-blank, slits only
        for t in (0.25, 0.75): B.rect(s[0], s[1], t, 0.7, 3.4, 5.2, trim=False)
    if stage >= 5:  # ROUND 5 sculptor: rebuild entry elevation + ribbon bands + flat parapets
        w5 = FR.seg(-21, 10.5, -21, -4.5)                       # granite surround frame (accent=bronze/granite)
        B.poly(w5[0], w5[1], 0.5, 9.6, [(-.5, 0), (.5, 0), (.5, 11.25), (-.5, 11.25)], "accent", 0.07)
        B.poly(w5[0], w5[1], 0.5, 7.6, [(-.5, 0.25), (.5, 0.25), (.5, 10.95), (-.5, 10.95)], "accent", 0.13)  # recessed bronze/gold curtain, 3 stories
        for i in range(7):                                      # curtain mullion grid
            B.poly(w5[0], w5[1], 0.5+(i-3)*0.085, 0.16, [(-.5, 0.25), (.5, 0.25), (.5, 10.95), (-.5, 10.95)], "trim", 0.17)
        for h in (3.75, 7.35):
            B.poly(w5[0], w5[1], 0.5, 7.6, [(-.5, h), (.5, h), (.5, h+0.28), (-.5, h+0.28)], "trim", 0.17)
        B.door(w5[0], w5[1], 0.5, 3.1, 0.05, 3.55, double=True, transom=False)  # bronze double doors
        for i in range(4):                                      # flat canopy, subdivided slab + bronze fascia
            FR.slab(B, -25.6, -20.8, -15+i*4.6, -15+(i+1)*4.6, 4.62, 5.02, "trim")
        FR.slab(B, -25.75, -25.45, -15.2, 3.4, 4.42, 5.08, "accent")
        for y in (-14, -8, -2, 2.6): FR.col(B, -24.9, y, 0, 4.62, 0.46, "trim", square=True)  # square pillars
        for seg in (FR.seg(-21, 27, -21, 11), FR.seg(-20, 27, 31, 27)):  # regular ribbon bands, N wing
            for h0 in (1.7, 5.3, 8.9):
                B.poly(seg[0], seg[1], 0.5, 0.94*math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]),
                       [(-.5, h0), (.5, h0), (.5, h0+1.75), (-.5, h0+1.75)], "accent", 0.11)
            for i in range(13):                                 # ribbon mullion piers
                B.poly(seg[0], seg[1], i/12, 0.30, [(-.5, 1.55), (.5, 1.55), (.5, 10.8), (-.5, 10.8)], "trim", 0.14)
        for i in range(6):                                      # flat parapet roof panels, N wing (kill wedge read)
            for j in range(3):
                FR.slab(B, -21+i*8.83, -21+(i+1)*8.83, j*9, (j+1)*9, NORTH_H-0.18, NORTH_H+0.14, "roof")
        FR.band(B, -21, 32, 0, 27, NORTH_H-0.1, NORTH_H+0.55, "trim", 0.20)
        FR.band(B, -18, 31, -32, -12, MUSEUM_H-0.1, MUSEUM_H+0.5, "trim", 0.20)  # museum parapet
    if stage >= 3:
        FR.slab(B, 2, 14, 8, 19, NORTH_H, 13.15, "wall")           # rooftop penthouse
        FR.slab(B, -14, -4, -28, -18, MUSEUM_H, 7.5, "wall")       # museum roof plant
        FR.band(B, -21, 32, 0, 27, 0, 0.8, "trim", 0.06)           # plinth
        FR.band(B, -18, 31, -32, -12, MUSEUM_H-0.5, MUSEUM_H-0.1, "trim", 0.07)
        e = FR.seg(31, -12, 31, -32)                               # east loading recess hint
        B.poly(e[0], e[1], 0.5, 5.0, [(-.5, 0), (.5, 0), (.5, 3.6), (-.5, 3.6)], "accent", 0.06)
        w = FR.seg(-21, 3, -21, -15)                               # entrance lettering panel (no text)
        B.poly(w[0], w[1], 0.5, 6.0, [(-.5, 9.9), (.5, 9.9), (.5, 10.7), (-.5, 10.7)], "trim", 0.12)
    return B

if __name__ == '__main__':
    main()
