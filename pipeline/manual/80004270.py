#!/usr/bin/env python3
"""MANUAL bespoke model: Cathedral of Saint Helena (80004270).

Read nomination Section 7 (.cache-nrhp-text/80004270.txt) and viewed
Photos PDF pp.1 (SW: west towers + south nave/transept), 3 (east
apse + side chapel), 5 (north nave/transept), 7 (north tower/nave),
9 (south transept + apse), 11 (west front rose/portals). No generic
generator, no photo textures.
Evidence: 1908-24, tawny Bedford Indiana limestone, steeply pitched
red-tile roof, Geometric Gothic after Cologne/Votive Church Vienna;
cruciform plan, west entrance, long nave flanked by single-story
aisles, twin transepts (north/south entrances), central crossing,
semi-circular apse, twin side-chapels flanking apse; two tiers of
tall wide windows (aisle + clerestory) with geometric tracery art
glass; matched spires 250 ft (Section 7), north tower 15 bells;
life-size statuary on west front and tower north/south sides.
Photos add: square buttressed towers, paired lancet belfry openings,
corner pinnacles, octagonal spires with crosses, west gable with
rose window over three pointed portals, flying/aisle buttresses
between bays, transept gables with large multi-light windows and
small rose, polygonal apse with tall lancets and conical roof,
lower polygonal chapels/sacristy blocks.
Footprint/GERS from Overture cache (axis NW-SE: local u = west->east
along nave, v = south->north across; footprint u -33.7..24.9,
v -16.8..19.8 about centroid, centreline v~1.4). Manifest eave
20.45 m kept as clerestory eave; manifest total 37.15 m is a generic
placeholder and cannot be the spires -- total 76.2 m = 250 ft per
Section 7 (flagged: earlier project note says 230 ft/70.1 m).
Nave ridge 27.5 m by photo ratio to spires. Statuary simplified to
niche figures; tracery simplified to mullions/spokes.
"""
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]

def footprint(gers):
    """Overture footprint from cache, WKB decoded directly (no shapely).
    Returns plan points (x=east, y=north, metres, centroid origin)."""
    cache = json.loads((ROOT / ".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == gers][0]
    data = bytes.fromhex(b["geometry_wkb_hex"])
    endian = "<" if data[0] == 1 else ">"
    pos = 5
    nrings = struct.unpack_from(endian + "I", data, pos)[0]; pos += 4
    rings = []
    for _ in range(nrings):
        n = struct.unpack_from(endian + "I", data, pos)[0]; pos += 4
        ring = []
        for _ in range(n):
            lon, lat = struct.unpack_from(endian + "dd", data, pos); pos += 16
            ring.append((lon, lat))
        rings.append(ring)
    ext = rings[0][:-1]
    lon0 = sum(p[0] for p in ext) / len(ext)
    lat0 = sum(p[1] for p in ext) / len(ext)
    return [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)),
             (lat - lat0) * 110540] for lon, lat in ext]

def masonry_texture(kind):
    def tex(color):
        base = tuple(int(c * 255) for c in color[:3])
        img = Image.new("RGB", (160, 160), base)
        d = ImageDraw.Draw(img)
        dark = tuple(max(0, int(c * 0.72)) for c in base)
        light = tuple(min(255, int(c * 1.13)) for c in base)
        if kind == "brick":
            for y in range(0, 160, 9):
                d.line([(0, y), (160, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 160, 9)):
                for x in range((row % 2) * 14, 160, 28):
                    d.line([(x, y), (x, y + 9)], fill=dark, width=1)
        elif kind == "ashlar":  # broken-face stone, deterministic pseudo-random joints
            seed = 7
            y = 0
            while y < 160:
                h = 18 + (seed * 13) % 14; seed = seed * 31 + 7
                d.line([(0, y), (160, y)], fill=dark, width=2)
                x = (seed * 17) % 40
                while x < 160:
                    d.line([(x, y), (x + ((seed >> 3) % 9) - 4, y + h)], fill=dark, width=2)
                    d.line([(x + 3, y + 3), (x + 16, y + 3)], fill=light, width=1)
                    seed = seed * 31 + 11; x += 26 + seed % 30
                y += h
        else:  # coursed limestone blocks
            for y in range(0, 160, 20):
                d.line([(0, y), (160, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 160, 20)):
                for x in range((row % 2) * 32, 160, 64):
                    d.line([(x, y), (x, y + 20)], fill=dark, width=1)
        buf = io.BytesIO(); img.save(buf, "JPEG", quality=74); return buf.getvalue()
    return tex

def P(p, h):
    return [p[0], h, -p[1]]

class Builder:
    """Face-based builder: segments are plan (x east, y north) pairs;
    openings are flat geometry proud of the wall plane (no photo textures)."""
    def __init__(self, pts):
        self.g = bm.Geometry(); self.pts = pts
        self.c = (sum(p[0] for p in pts) / len(pts),
                  sum(p[1] for p in pts) / len(pts))
    def outward(self, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        n = [dy / L, -dx / L]; mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        if (mid[0] - self.c[0]) * n[0] + (mid[1] - self.c[1]) * n[1] < 0:
            n = [-n[0], -n[1]]
        return n, L
    def wall(self, a, b, h, mat="wall", h0=0.0, off=0.0):
        n, L = self.outward(a, b)
        a2 = [a[0] + n[0] * off, a[1] + n[1] * off]
        b2 = [b[0] + n[0] * off, b[1] + n[1] * off]
        self.g.quad(mat, P(a2, h0), P(b2, h0), P(b2, h), P(a2, h),
                    u=max(0.5, L / 2.4), v=max(0.4, (h - h0) / 2.4),
                    normal=[n[0], 0, -n[1]])
    def strip(self, a, b, h0, h1, mat, off):
        self.wall(a, b, h1, mat, h0, off)
    def poly_on_face(self, a, b, t_center, width_m, outline, mat, off=0.07):
        n, L = self.outward(a, b)
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx = a[0] + (b[0] - a[0]) * t_center + n[0] * off
        cy = a[1] + (b[1] - a[1]) * t_center + n[1] * off
        pts3 = [[cx + d[0] * u * width_m, h, -(cy + d[1] * u * width_m)]
                for u, h in outline]
        cen = [sum(p[i] for p in pts3) / len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i + 1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
    def arch(self, a, b, t, w, h0, h1, mat="accent", trim=True, paired=False,
             pointed=False):
        def outline(wid, hh0, hh1):
            if pointed:
                spring = hh1 - wid * 0.85
                o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
                for i in range(1, 7):
                    s = i / 6
                    o.append((0.5 * (1 - s) ** 0.8, spring + (hh1 - spring) * s))
                for i in range(5, -1, -1):
                    s = i / 6
                    o.append((-0.5 * (1 - s) ** 0.8, spring + (hh1 - spring) * s))
                return o
            r = wid / 2; spring = hh1 - r
            o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
            for i in range(1, 9):
                ang = math.pi * i / 8
                o.append((0.5 * math.cos(ang), spring + r * math.sin(ang)))
            o.append((-0.5, spring)); return o
        if trim:
            self.poly_on_face(a, b, t, w + 0.30, outline(w + 0.30, h0 - 0.05, h1 + 0.15), "trim", 0.055)
        self.poly_on_face(a, b, t, w, outline(w, h0, h1), mat, 0.075)
        if paired:
            self.poly_on_face(a, b, t, 0.10, [(-0.5, h0), (0.5, h0), (0.5, h1 - w * 0.3), (-0.5, h1 - w * 0.3)], "trim", 0.09)
            self.poly_on_face(a, b, t, w, [(-0.5, (h0 + h1) / 2), (0.5, (h0 + h1) / 2),
                                           (0.5, (h0 + h1) / 2 + 0.08), (-0.5, (h0 + h1) / 2 + 0.08)], "trim", 0.09)
        self.poly_on_face(a, b, t, w + 0.28, [(-0.5, h0 - 0.15), (0.5, h0 - 0.15),
                                               (0.5, h0 - 0.02), (-0.5, h0 - 0.02)], "trim", 0.09)
    def disc(self, a, b, t, diam, h_center, mat="accent", off=0.08, ring=False,
             seg=18, spokes=0):
        if ring:
            self.disc(a, b, t, diam + 0.34, h_center, "trim", off - 0.02, seg=seg)
        o = [(0.5 * math.cos(2 * math.pi * i / seg),
              h_center + diam / 2 * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        self.poly_on_face(a, b, t, diam, o, mat, off)
        for k in range(spokes):
            ang = k * math.pi / spokes
            self.poly_on_face(a, b, t, diam * 0.94,
                [(-0.5 * math.cos(ang), h_center - diam * 0.47 * math.sin(ang)),
                 (0.5 * math.cos(ang), h_center + diam * 0.47 * math.sin(ang)),
                 (0.5 * math.cos(ang), h_center + diam * 0.47 * math.sin(ang) + 0.09),
                 (-0.5 * math.cos(ang), h_center - diam * 0.47 * math.sin(ang) + 0.09)],
                "trim", off + 0.02)
    def rect_win(self, a, b, t, w, h0, h1, mat="accent", mullion=True):
        self.poly_on_face(a, b, t, w + 0.18, [(-0.5, h0 - 0.05), (0.5, h0 - 0.05),
                                               (0.5, h1 + 0.05), (-0.5, h1 + 0.05)], "trim", 0.055)
        self.poly_on_face(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], mat, 0.075)
        if mullion:
            self.poly_on_face(a, b, t, 0.08, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "trim", 0.09)
            hm = (h0 + h1) / 2
            self.poly_on_face(a, b, t, w, [(-0.5, hm), (0.5, hm), (0.5, hm + 0.07), (-0.5, hm + 0.07)], "trim", 0.09)
        self.poly_on_face(a, b, t, w + 0.24, [(-0.5, h0 - 0.14), (0.5, h0 - 0.14),
                                               (0.5, h0 - 0.02), (-0.5, h0 - 0.02)], "trim", 0.09)
    def door(self, a, b, t, w=1.05, h0=0.5, h1=2.75, sidelights=False):
        if sidelights:
            self.rect_win(a, b, t, w + 0.85, h0, h1 + 0.35, "accent", mullion=False)
        self.poly_on_face(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "accent", 0.085)
        self.poly_on_face(a, b, t, w * 0.62, [(-0.5, h0 + 0.85), (0.5, h0 + 0.85),
                                                (0.5, h1 - 0.18), (-0.5, h1 - 0.18)], "trim", 0.095)
        self.poly_on_face(a, b, t, w * 0.5, [(-0.5, h0 + 0.95), (0.5, h0 + 0.95),
                                               (0.5, h1 - 0.28), (-0.5, h1 - 0.28)], "accent", 0.105)
    def steps(self, a, b, t, w=2.0, top=0.55, nsteps=3):
        n, L = self.outward(a, b)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        for i in range(nsteps):
            hh = top * (nsteps - i) / nsteps; off = 0.30 + i * 0.32
            self.g.box("trim", [cx + n[0] * off, hh / 2, -(cy + n[1] * off)],
                       [w, hh, 0.34], yaw=yaw)
    def quad3(self, mat, p1, p2, p3, p4):
        """p = (x, y, h) plan+height; winding gives the outward normal."""
        self.g.quad(mat, P(p1[:2], p1[2]), P(p2[:2], p2[2]),
                    P(p3[:2], p3[2]), P(p4[:2], p4[2]), u=2.5, v=1.6)
    def tri3(self, mat, p1, p2, p3):
        self.g.triangle(mat, P(p1[:2], p1[2]), P(p2[:2], p2[2]), P(p3[:2], p3[2]),
                        (0, 0), (1, 0), (0.5, 1))
    def box_at(self, center, size, h_center, yaw=0.0, mat="wall"):
        self.g.box(mat, [center[0], h_center, -center[1]], size, yaw=yaw)
    def column(self, center, radius, h0, h1, mat="trim", seg=10):
        self.g.cylinder(mat, [center[0], h0, -center[1]], radius, h1 - h0,
                        segments=seg)
    def hip_roof(self, corners, eave_h, ridge_a, ridge_b, ridge_h, mat="roof"):
        """corners CCW in plan; ridge_a/ridge_b plan points."""
        c = corners
        # slopes: each eave edge to nearest ridge end / ridge segment
        self.quad3(mat, (c[0][0], c[0][1], eave_h), (c[1][0], c[1][1], eave_h),
                   (ridge_b[0], ridge_b[1], ridge_h), (ridge_a[0], ridge_a[1], ridge_h))
        self.quad3(mat, (c[2][0], c[2][1], eave_h), (c[3][0], c[3][1], eave_h),
                   (ridge_a[0], ridge_a[1], ridge_h), (ridge_b[0], ridge_b[1], ridge_h))
        self.tri3(mat, (c[1][0], c[1][1], eave_h), (c[2][0], c[2][1], eave_h),
                  (ridge_b[0], ridge_b[1], ridge_h))
        self.tri3(mat, (c[3][0], c[3][1], eave_h), (c[0][0], c[0][1], eave_h),
                  (ridge_a[0], ridge_a[1], ridge_h))
    def gable_roof(self, corners, eave_h, ridge_a, ridge_b, ridge_h, mat="roof"):
        """corners: [eaveA1, eaveA2, eaveB2, eaveB1]; ridge_a above A side."""
        c = corners
        self.quad3(mat, (c[0][0], c[0][1], eave_h), (c[1][0], c[1][1], eave_h),
                   (ridge_b[0], ridge_b[1], ridge_h), (ridge_a[0], ridge_a[1], ridge_h))
        self.quad3(mat, (c[2][0], c[2][1], eave_h), (c[3][0], c[3][1], eave_h),
                   (ridge_a[0], ridge_a[1], ridge_h), (ridge_b[0], ridge_b[1], ridge_h))
    def gable_wall(self, a, b, eave_h, peak_h, mat="wall", peak_t=0.5):
        n, L = self.outward(a, b)
        peak = [a[0] + (b[0] - a[0]) * peak_t, a[1] + (b[1] - a[1]) * peak_t]
        self.g.triangle(mat, P(a, eave_h), P(b, eave_h), P(peak, peak_h),
                        (0, 0), (L / 2.4, 0), (L / 4.8, (peak_h - eave_h) / 2.4),
                        normal=[n[0], 0, -n[1]])

def write_model(model, builder, colors, extras):
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, builder.g, b"")
    path = ROOT / "public/models/montana" / f"{model['slug']}.gltf"
    gltf = json.loads(path.read_text())
    gltf["extras"]["manualColors"] = colors
    gltf["extras"]["manualModeling"] = extras
    gltf["extras"]["inference"] = ("MANUAL bespoke model from NRHP nomination "
        "Section 7 + Photos PDF viewed; render-vs-photo review loop. "
        "No generic generator, no photo textures.")
    path.write_text(json.dumps(gltf, separators=(",", ":")))
    result["bytes"] = path.stat().st_size
    print(model["slug"], result)
    return result



REF, GERS = "80004270", "81c86880-c260-408f-b350-f28b7233e6cc"
EAVE, RIDGE, SPIRE = 20.45, 27.5, 76.2
AISLE_EAVE = 9.5
bm.facade_texture = masonry_texture("limestone")  # tawny Bedford limestone

# local frame: u along nave west->east (SE), v across south->north (NE)
U = (0.866, -0.5); V = (0.5, 0.866)
def T(u, v):
    vv = v + 1.4  # centreline offset in footprint coords
    return [u * U[0] + vv * V[0], u * U[1] + vv * V[1]]
YAW_U = math.atan2(-U[1], U[0])
YAW_V = math.atan2(-V[1], V[0])

def build():
    pts = footprint(GERS)
    B = Builder(pts); g = B.g

    def box_uv(u, v, su, sv, h0, h1, mat="wall"):
        cc = T(u, v)
        B.box_at(cc, (su, h1 - h0, sv), (h0 + h1) / 2, YAW_U, mat)

    # ---------- nave: aisle walls + clerestory + steep roof ----------
    # aisle block u -25.5..2, v -10.8..10.8
    for v, sgn in [(-10.8, -1), (10.8, 1)]:
        face = (T(-25.5, v), T(2, v)) if sgn < 0 else (T(2, v), T(-25.5, v))
        B.wall(face[0], face[1], AISLE_EAVE)
        B.strip(face[0], face[1], AISLE_EAVE - 0.7, AISLE_EAVE, "trim", 0.28)
        # 6 aisle bays: tall lancets + buttresses between
        for i in range(6):
            u = -22.5 + i * 4.35
            t = abs(u - (-25.5 if sgn < 0 else 2)) / 27.5
            B.arch(face[0], face[1], t, 1.9, 1.6, 8.3, paired=True, pointed=True)
        for i in range(7):
            u = -24.7 + i * 4.35
            box_uv(u, v + sgn * 0.55, 1.1, 1.1, 0, AISLE_EAVE + 1.6)
            box_uv(u, v + sgn * 0.55, 0.62, 0.62, AISLE_EAVE + 1.6, AISLE_EAVE + 2.7, "wall")
    # aisle shed roofs
    for sgn in (-1, 1):
        B.quad3("roof", (*T(-25.5, sgn * 11.1), AISLE_EAVE),
                (*T(2, sgn * 11.1), AISLE_EAVE),
                (*T(2, sgn * 6.4), 12.6), (*T(-25.5, sgn * 6.4), 12.6))
    # clerestory walls v +-6.5, u -33..16 (nave+crossing+choir)
    for v, sgn in [(-6.5, -1), (6.5, 1)]:
        face = (T(-33, v), T(16, v)) if sgn < 0 else (T(16, v), T(-33, v))
        B.wall(face[0], face[1], EAVE, "wall", 9.0, 0.0)
        B.strip(face[0], face[1], EAVE - 0.8, EAVE, "trim", 0.3)
        for i in range(6):   # nave clerestory lancets
            u = -22.5 + i * 4.35
            t = abs(u - (-33 if sgn < 0 else 16)) / 49
            B.arch(face[0], face[1], t, 2.1, 13.2, 19.6, paired=True, pointed=True)
        for u in (11.5, 14.5):  # choir clerestory (east of transept)
            t = abs(u - (-33 if sgn < 0 else 16)) / 49
            B.arch(face[0], face[1], t, 1.8, 13.2, 19.6, paired=True, pointed=True)
    # nave/choir steep roof u -33.6..17, ridge along u
    B.gable_roof([T(-33.6, -7.1), T(17, -7.1), T(17, 7.1), T(-33.6, 7.1)],
                 EAVE, T(-33.6, 0), T(17, 0), RIDGE)
    # west gable wall + rose + portals (between towers)
    WG = (T(-33.6, -6.5), T(-33.6, 6.5))
    B.wall(WG[0], WG[1], EAVE)
    B.gable_wall(WG[0], WG[1], EAVE, RIDGE)
    B.disc(WG[0], WG[1], 0.5, 5.8, 17.3, "accent", 0.1, ring=True, seg=24, spokes=6)
    for t, w, h1 in [(0.5, 3.0, 8.6), (0.18, 2.0, 6.8), (0.82, 2.0, 6.8)]:
        B.arch(WG[0], WG[1], t, w, 0.4, h1, paired=False, pointed=True)
    B.steps(WG[0], WG[1], 0.5, w=7.5, top=0.45, nsteps=3)
    # statuary niches flanking portals (simplified figures)
    for t in (0.06, 0.32, 0.68, 0.94):
        B.arch(WG[0], WG[1], t, 0.95, 2.2, 6.4, mat="trim", paired=False, pointed=True)
        n, L = B.outward(WG[0], WG[1])
        cx = WG[0][0] + (WG[1][0] - WG[0][0]) * t + n[0] * 0.32
        cy = WG[0][1] + (WG[1][1] - WG[0][1]) * t + n[1] * 0.32
        B.column((cx, cy), 0.26, 2.5, 5.6, "trim", seg=8)
        B.g.sphere("trim", [cx, 5.95, -cy], 0.3, y_scale=1.0, segments=10, rings=6)

    # ---------- twin west towers + octagonal spires ----------
    for sgn in (-1, 1):
        vc = sgn * 9.6; uc = -29.6
        box_uv(uc, vc, 7.4, 7.4, 0, 44)                    # shaft
        # corner buttresses, stepped
        for du in (-3.9, 3.9):
            for dv in (-3.9, 3.9):
                box_uv(uc + du, vc + dv, 1.5, 1.5, 0, 26)
                box_uv(uc + du, vc + dv, 1.15, 1.15, 26, 40)
                # corner pinnacle
                cc = T(uc + du, vc + dv)
                B.g.cylinder("trim", [cc[0], 44, -cc[1]], 0.55, 3.2, segments=8)
                B.g.cone("roof", [cc[0], 47.2, -cc[1]], 0.85, 4.6, segments=8)
        box_uv(uc, vc, 8.3, 8.3, 43.2, 44.6, "trim")        # belfry cornice
        # tower windows: west + outer side, tiers
        WF = (T(uc - 3.75, vc - 3.7), T(uc - 3.75, vc + 3.7))
        B.arch(WF[0], WF[1], 0.5, 2.4, 30, 41.5, paired=True, pointed=True)  # belfry
        B.arch(WF[0], WF[1], 0.5, 2.0, 17, 26, paired=True, pointed=True)
        B.arch(WF[0], WF[1], 0.5, 2.2, 1.2, 9.5, paired=True, pointed=True)
        SF = (T(uc - 3.7, vc + sgn * 3.75), T(uc + 3.7, vc + sgn * 3.75)) \
            if sgn > 0 else (T(uc + 3.7, vc + sgn * 3.75), T(uc - 3.7, vc + sgn * 3.75))
        B.arch(SF[0], SF[1], 0.5, 2.4, 30, 41.5, paired=True, pointed=True)
        B.arch(SF[0], SF[1], 0.5, 2.0, 17, 26, paired=True, pointed=True)
        B.arch(SF[0], SF[1], 0.5, 2.2, 1.2, 9.5, paired=True, pointed=True)
        # octagonal spire + cross (tip = 250 ft)
        cc = T(uc, vc)
        B.g.cylinder("roof", [cc[0], 44.6, -cc[1]], 4.55, SPIRE - 48.6,
                     segments=8, radius_top=0.12)
        box_uv(uc, vc, 0.32, 0.32, SPIRE - 4.2, SPIRE, "trim")
        box_uv(uc, vc, 2.0, 0.3, SPIRE - 3.1, SPIRE - 2.75, "trim")
        box_uv(uc, vc, 0.3, 2.0, SPIRE - 3.1, SPIRE - 2.75, "trim")

    # ---------- transepts ----------
    for sgn in (-1, 1):
        # transept arm u 2..15, v sgn*6.5..sgn*18
        v_out = sgn * 18.0
        # gable end wall
        GF = (T(2, v_out), T(15, v_out)) if sgn < 0 else (T(15, v_out), T(2, v_out))
        B.wall(GF[0], GF[1], EAVE)
        B.gable_wall(GF[0], GF[1], EAVE, RIDGE)
        B.arch(GF[0], GF[1], 0.5, 5.6, 5.5, 18.6, paired=True, pointed=True)
        B.disc(GF[0], GF[1], 0.5, 2.6, 22.6, "accent", 0.1, ring=True, seg=20, spokes=4)
        B.arch(GF[0], GF[1], 0.5, 2.4, 0.4, 4.6, paired=False, pointed=True)  # transept door
        B.steps(GF[0], GF[1], 0.5, w=4.2, top=0.45, nsteps=3)
        for t in (0.14, 0.86):  # corner buttresses + pinnacles
            u = 2 + 13 * (t if sgn < 0 else 1 - t)
            box_uv(u, v_out + sgn * 0.5, 1.5, 1.5, 0, 24)
            cc = T(u, v_out + sgn * 0.5)
            B.g.cone("roof", [cc[0], 24, -cc[1]], 0.95, 5.2, segments=8)
        # transept side walls (west u=2, east u=15) from aisle to gable
        for u in (2, 15):
            face = (T(u, sgn * 10.8), T(u, v_out))
            B.wall(face[0], face[1], EAVE)
            B.arch(face[0], face[1], 0.55, 2.0, 3.0, 12.5, paired=True, pointed=True)
            B.arch(face[0], face[1], 0.55, 1.7, 14.5, 19.4, paired=True, pointed=True)
        # transept roof, ridge along v
        B.gable_roof([T(1.4, sgn * 18.6), T(15.6, sgn * 18.6),
                      T(15.6, sgn * 5.5), T(1.4, sgn * 5.5)],
                     EAVE, T(8.5, sgn * 18.6), T(8.5, sgn * 5.5), RIDGE)

    # ---------- apse + side chapels ----------
    # polygonal apse centre u=17, radius 7, facets east half
    apse_pts = []
    for k in range(7):
        ang = math.radians(-90 + k * 30)
        apse_pts.append((17 + 7.2 * math.cos(ang), 7.2 * math.sin(ang)))
    for i in range(len(apse_pts) - 1):
        a1, a2 = apse_pts[i], apse_pts[i + 1]
        B.wall(T(*a1), T(*a2), EAVE)
        B.strip(T(*a1), T(*a2), EAVE - 0.8, EAVE, "trim", 0.3)
        if 1 <= i <= 4:
            B.arch(T(*a1), T(*a2), 0.5, 1.9, 6.0, 18.8, paired=True, pointed=True)
            B.arch(T(*a1), T(*a2), 0.5, 1.5, 1.4, 4.6, paired=True, pointed=True)
        # conical half roof
        B.tri3("roof", (*T(*a1), EAVE), (*T(*a2), EAVE), (*T(17, 0), RIDGE - 0.6))
    # side chapels: lower polygonal blocks flanking apse
    for sgn in (-1, 1):
        box_uv(19.5, sgn * 11.6, 9.5, 7.6, 0, 10.5)
        # steep chapel roof (hip to ridge along u)
        B.hip_roof([T(14.6, sgn * 15.7), T(24.4, sgn * 15.7),
                    T(24.4, sgn * 7.5), T(14.6, sgn * 7.5)],
                   10.5, T(17.2, sgn * 11.6), T(21.8, sgn * 11.6), 16.2)
        face = (T(15, sgn * 15.45), T(24, sgn * 15.45)) if sgn < 0 \
            else (T(24, sgn * 15.45), T(15, sgn * 15.45))
        for u in (17.2, 19.5, 21.8):
            t = abs(u - (15 if sgn < 0 else 24)) / 9
            B.arch(face[0], face[1], t, 1.6, 2.0, 8.6, paired=True, pointed=True)
        # lower sacristy block east of chapel (photo p.3)
        box_uv(25.2, sgn * 9.5, 4.6, 6.4, 0, 7.2)
        B.hip_roof([T(22.8, sgn * 12.9), T(27.6, sgn * 12.9),
                    T(27.6, sgn * 6.1), T(22.8, sgn * 6.1)],
                   7.2, T(24.4, sgn * 9.5), T(26.0, sgn * 9.5), 10.4)
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "Cathedral of Saint Helena", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.78, 0.70, 0.56, 1],    # tawny limestone
             "roofColor": [0.47, 0.21, 0.16, 1],    # red tile
             "accentColor": [0.30, 0.38, 0.55, 1],  # stained art glass
             "eaveHeightM": EAVE, "totalHeightM": SPIRE,
             "heightNote": "Manual model from nomination text+photos; clerestory eave 20.45m = manifest/Overture, spires 76.2m = 250ft per Section 7 (manifest total 37.15m is generic placeholder; earlier note 230ft/70.1m conflicts, flagged)."}
    colors = {"wall": [0.78, 0.70, 0.56], "roof": [0.47, 0.21, 0.16],
              "trim": [0.88, 0.82, 0.70], "accent": [0.30, 0.38, 0.55]}
    write_model(model, B, colors,
                {"manual": True, "script": "pipeline/manual/80004270.py",
                 "review": "public/data/nrhp-enrich/manual-review/80004270-REVIEW.md"})

if __name__ == "__main__":
    main()
