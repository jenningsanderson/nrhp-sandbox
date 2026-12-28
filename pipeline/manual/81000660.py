#!/usr/bin/env python3
"""MANUAL bespoke model: Montana State Capitol Building (81000660).

Read nomination Section 7 and viewed Photos PDF pp.1,3,5,7 (front
oblique c.1935, front entrance, rear entrance, 1909 wing). Neoclassical
sandstone (1909 granite wings), five blocks, wings 90 ft, copper dome
160 ft, north Ionic portico + 35 ft stair, semicircular radiating window,
oeils-de-boeuf, rusticated ground floor, pavilion colonnades on 1909
wings, platform pediments, half-domes, Liberty statue, rear pediment +
glass foyer. Grounds/statuary/auxiliary buildings excluded.
NO generic generator, no photo textures."""

import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[2]

def plain_texture(kind):
    def tex(color):
        base = tuple(int(c*255) for c in color[:3])
        img = Image.new("RGB", (128, 128), base); d = ImageDraw.Draw(img)
        dark = tuple(max(0, c-38) for c in base); light = tuple(min(255, c+22) for c in base)
        if kind in ("brick", "ashlar", "shingle-wall"):
            step = 10 if kind == "brick" else 16
            for y in range(0, 128, step): d.line([(0, y), (128, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 128, step)):
                for x in range((row % 2) * 16, 128, 32): d.line([(x, y), (x, y+step)], fill=dark, width=1)
        elif kind == "stucco":
            for i in range(0, 128, 7): d.line([(0, i), (128, i+3)], fill=light, width=1)
        buf = io.BytesIO(); img.save(buf, "JPEG", quality=72); return buf.getvalue()
    return tex

def footprint(gers):
    cache = json.loads((ROOT/".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == gers][0]
    raw = bytes.fromhex(b["geometry_wkb_hex"]); off = 1
    typ = struct.unpack_from("<I", raw, off)[0]; off += 4
    assert typ == 3, typ
    nr = struct.unpack_from("<I", raw, off)[0]; off += 4
    n = struct.unpack_from("<I", raw, off)[0]; off += 4
    ll = [struct.unpack_from("<dd", raw, off+16*i) for i in range(n)]
    # shoelace centroid in lon/lat
    ox, oy = ll[0]
    A = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(ll[:-1], ll[1:]):
        x0, y0, x1, y1 = x0-ox, y0-oy, x1-ox, y1-oy
        cr = x0*y1-x1*y0; A += cr; cx += (x0+x1)*cr; cy += (y0+y1)*cr
    lon0, lat0 = ox+cx/(3*A), oy+cy/(3*A)
    pts = [[(lon-lon0)*111320*math.cos(math.radians(lat0)), (lat-lat0)*110540]
           for lon, lat in ll[:-1]]
    return pts, b

class B:
    """Plan coords (x east, y north) or local frame rotated rot_deg CCW to world.
    glTF = [world_x, height, -world_y]."""
    def __init__(self, pts, rot_deg=0.0):
        self.g = bm.Geometry(); self.pts = pts; self.rot = math.radians(rot_deg)
        self.c = (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
    def T(self, p):
        c, s = math.cos(self.rot), math.sin(self.rot)
        return [p[0]*c-p[1]*s, p[0]*s+p[1]*c]
    def P(self, p, h):
        w = self.T(p); return [w[0], h, -w[1]]
    def outward(self, a, b):
        dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1
        n = [dy/L, -dx/L]; mid = [(a[0]+b[0])/2, (a[1]+b[1])/2]
        if (mid[0]-self.c[0])*n[0] + (mid[1]-self.c[1])*n[1] < 0: n = [-n[0], -n[1]]
        return n, L
    def wall(self, a, b, h0, h1, mat="wall", off=0.0, normal=None):
        n, L = self.outward(a, b) if normal is None else (normal, math.hypot(b[0]-a[0], b[1]-a[1]))
        a2 = [a[0]+n[0]*off, a[1]+n[1]*off]; b2 = [b[0]+n[0]*off, b[1]+n[1]*off]
        nw = self.T(n)
        self.g.quad(mat, self.P(a2, h0), self.P(b2, h0), self.P(b2, h1), self.P(a2, h1),
                    u=max(0.5, L/2.2), v=max(0.4, (h1-h0)/2.2), normal=[nw[0], 0, -nw[1]])
    def strip(self, a, b, h0, h1, mat, off): self.wall(a, b, h0, h1, mat, off)
    def poly(self, a, b, t, width, outline, mat, off=0.07, normal=None):
        n, L = self.outward(a, b) if normal is None else (normal, math.hypot(b[0]-a[0], b[1]-a[1]))
        d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
        cx = a[0]+(b[0]-a[0])*t + n[0]*off; cy = a[1]+(b[1]-a[1])*t + n[1]*off
        pts3 = [self.P([cx+d[0]*u*width, cy+d[1]*u*width], h) for u, h in outline]
        cen = [sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
        nw = self.T(n)
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i+1) % len(pts3)], normal=[nw[0], 0, -nw[1]])
    def rect(self, a, b, t, w, h0, h1, mat="accent", off=0.075, normal=None):
        self.poly(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], mat, off, normal)
    def win(self, a, b, t, w, h0, h1, cols=1, rows=1, normal=None):
        self.rect(a, b, t, w+0.18, h0-0.06, h1+0.06, "trim", 0.055, normal)
        self.rect(a, b, t, w, h0, h1, "accent", 0.075, normal)
        n, L = self.outward(a, b) if normal is None else (normal, math.hypot(b[0]-a[0], b[1]-a[1]))
        for i in range(1, cols):
            self.rect(a, b, t+(i/cols-0.5)*w/L, 0.07, h0, h1, "trim", 0.09, normal)
        for j in range(1, rows):
            hh = h0+(h1-h0)*j/rows
            self.rect(a, b, t, w, hh-0.035, hh+0.035, "trim", 0.09, normal)
    def door(self, a, b, t, w=1.0, h0=0.1, h1=2.25, normal=None):
        self.rect(a, b, t, w+0.2, h0, h1+0.08, "trim", 0.055, normal)
        self.rect(a, b, t, w, h0, h1, "accent", 0.075, normal)
        self.rect(a, b, t, 0.07, h0, h1, "trim", 0.09, normal)
    def disc(self, a, b, t, diam, hc, mat="accent", off=0.08, seg=18, normal=None, half=False):
        rng = range(seg//2+1) if half else range(seg)
        o = [(0.5*math.cos(math.pi*i/(seg//2) if half else 2*math.pi*i/seg),
              hc + diam/2*math.sin(math.pi*i/(seg//2) if half else 2*math.pi*i/seg)) for i in rng]
        if half: o = [(-0.5, hc)] + o + [(0.5, hc)]
        self.poly(a, b, t, diam, o, mat, off, normal)
    def quad_pts(self, mat, ph, ref=(0, 0, 1)):
        """ph: list of (plan_pt, height); flip winding so normal faces ref (glTF)."""
        pts = [self.P(p, h) for p, h in ph]
        ab = [pts[1][i]-pts[0][i] for i in range(3)]; ac = [pts[2][i]-pts[0][i] for i in range(3)]
        n = [ab[1]*ac[2]-ab[2]*ac[1], ab[2]*ac[0]-ab[0]*ac[2], ab[0]*ac[1]-ab[1]*ac[0]]
        if sum(n[i]*ref[i] for i in range(3)) < 0: pts = pts[::-1]
        if len(pts) == 3: self.g.triangle(mat, *pts)
        else: self.g.quad(mat, *pts)
    def box(self, cx, cy, hc, sx, sy, sh, mat="wall"):
        w = self.T([cx, cy]); self.g.box(mat, [w[0], hc, -w[1]], [sx, sh, sy], yaw=-self.rot)
    def cyl(self, cx, cy, h0, r, h, mat="trim", seg=14, r_top=None):
        w = self.T([cx, cy]); self.g.cylinder(mat, [w[0], h0, -w[1]], r, h, segments=seg, radius_top=r_top)
    def sphere(self, cx, cy, hc, r, mat="accent", y_scale=0.78, seg=24, rings=12):
        w = self.T([cx, cy]); self.g.sphere(mat, [w[0], hc, -w[1]], r, y_scale=y_scale, segments=seg, rings=rings)
    def cone(self, cx, cy, h0, r, h, mat="roof", seg=18):
        w = self.T([cx, cy]); self.g.cone(mat, [w[0], h0, -w[1]], r, h, segments=seg)
    def taper_box(self, cx, cy, h0, h1, w0, w1, mat="trim"):
        for sgn, ref in [((0, -1), None), ((0, 1), None), ((-1, 0), None), ((1, 0), None)]:
            pass
        c = [(cx-w0/2, cy-w0/2), (cx+w0/2, cy-w0/2), (cx+w0/2, cy+w0/2), (cx-w0/2, cy+w0/2)]
        t = [(cx-w1/2, cy-w1/2), (cx+w1/2, cy-w1/2), (cx+w1/2, cy+w1/2), (cx-w1/2, cy+w1/2)]
        for i in range(4):
            j = (i+1) % 4
            mid = [(c[i][0]+c[j][0])/2-cx, (c[i][1]+c[j][1])/2-cy]
            mw = self.T(mid)
            self.quad_pts(mat, [(c[i], h0), (c[j], h0), (t[j], h1), (t[i], h1)], ref=(mw[0], 0, -mw[1]))
        self.quad_pts(mat, [(t[i], h1) for i in range(4)], ref=(0, 1, 0))
    def gable(self, x0, x1, y0, y1, eave, ridge, axis="x", ridge_pos=None, mat="roof", gable_mat="wall", over=0.38):
        if axis == "x":  # ridge along x at y=ridge_pos, gable ends at x0/x1
            rp = (y0+y1)/2 if ridge_pos is None else ridge_pos
            self.quad_pts(mat, [((x0, y0), eave), ((x1, y0), eave), ((x1, rp), ridge), ((x0, rp), ridge)], ref=(0, 1, 1))
            self.quad_pts(mat, [((x1, y1), eave), ((x0, y1), eave), ((x0, rp), ridge), ((x1, rp), ridge)], ref=(0, 1, -1))
            for x, s in [(x0+over, -1), (x1-over, 1)]:
                self.quad_pts(gable_mat, [((x, y0+over), eave-0.05), ((x, y1-over), eave-0.05), ((x, rp), ridge-0.03)], ref=(s, 0, 0))
        else:  # ridge along y at x=ridge_pos, gable ends at y0/y1
            rp = (x0+x1)/2 if ridge_pos is None else ridge_pos
            self.quad_pts(mat, [((x0, y1), eave), ((x0, y0), eave), ((rp, y0), ridge), ((rp, y1), ridge)], ref=(-1, 1, 0))
            self.quad_pts(mat, [((x1, y0), eave), ((x1, y1), eave), ((rp, y1), ridge), ((rp, y0), ridge)], ref=(1, 1, 0))
            for y, s in [(y0+over, 1), (y1-over, -1)]:  # glTF z=-y
                self.quad_pts(gable_mat, [((x0+over, y), eave-0.05), ((x1-over, y), eave-0.05), ((rp, y), ridge-0.03)], ref=(0, 0, s))
    def hip(self, x0, x1, y0, y1, eave, ridge_h, inset=2.5, mat="roof"):
        if (x1-x0) >= (y1-y0):
            rp = (y0+y1)/2; r0, r1 = x0+inset, x1-inset
            self.quad_pts(mat, [((x0, y0), eave), ((x1, y0), eave), ((r1, rp), ridge_h), ((r0, rp), ridge_h)], ref=(0, 1, 1))
            self.quad_pts(mat, [((x1, y1), eave), ((x0, y1), eave), ((r0, rp), ridge_h), ((r1, rp), ridge_h)], ref=(0, 1, -1))
            self.quad_pts(mat, [((x0, y1), eave), ((x0, y0), eave), ((r0, rp), ridge_h)], ref=(-1, 1, 0))
            self.quad_pts(mat, [((x1, y0), eave), ((x1, y1), eave), ((r1, rp), ridge_h)], ref=(1, 1, 0))
        else:
            rp = (x0+x1)/2; r0, r1 = y0+inset, y1-inset
            self.quad_pts(mat, [((x0, y1), eave), ((x0, y0), eave), ((rp, r0), ridge_h), ((rp, r1), ridge_h)], ref=(-1, 1, 0))
            self.quad_pts(mat, [((x1, y0), eave), ((x1, y1), eave), ((rp, r1), ridge_h), ((rp, r0), ridge_h)], ref=(1, 1, 0))
            self.quad_pts(mat, [((x1, y0), eave), ((x0, y0), eave), ((rp, r0), ridge_h)], ref=(0, 1, 1))
            self.quad_pts(mat, [((x0, y1), eave), ((x1, y1), eave), ((rp, r1), ridge_h)], ref=(0, 1, -1))
    def rect_walls(self, x0, x1, y0, y1, h0, h1, mat="wall"):
        # CCW in plan; outward via centroid may fail for offset rects -> explicit normals
        self.wall([x0, y0], [x1, y0], h0, h1, mat, normal=[0, -1])
        self.wall([x1, y0], [x1, y1], h0, h1, mat, normal=[1, 0])
        self.wall([x1, y1], [x0, y1], h0, h1, mat, normal=[0, 1])
        self.wall([x0, y1], [x0, y0], h0, h1, mat, normal=[-1, 0])

def finish(ref, name, gers, builder, wall, roof, accent, eave, total, note, texture_kind):
    bm.facade_texture = plain_texture(texture_kind)
    model = {"slug": ref, "name": name, "nrhpRef": ref, "buildingId": gers,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF (viewed, not textured)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": wall, "roofColor": roof,
             "accentColor": accent, "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    bm.OUT = ROOT/"public/models/montana"
    result = bm.write_gltf(model, builder.g, b"")
    print(ref, result)
    return result

REF, GERS = "81000660", "cebd2e6b-4ecf-428c-ad83-4131d3daec4a"
EAVE, TOTAL = 27.43, 48.77  # NRHP: wings 90 ft, dome top 160 ft (overrides placeholder 9/14.65)

def build():
    pts, _src = footprint(GERS)  # 128 x 45 m, principal facade north (+y)
    b = B(pts)
    for i in range(len(pts)):
        a, c = pts[i], pts[(i+1) % len(pts)]
        b.wall(a, c, 0.0, 24.0, "wall", 0.0)                    # sandstone/granite ashlar
        b.strip(a, c, 0.0, 6.0, "trim", 0.07)                   # rusticated ground floor
        b.strip(a, c, 6.0, 6.55, "trim", 0.16)                  # string course
        b.strip(a, c, 20.4, 20.9, "trim", 0.14)
        b.strip(a, c, 23.7, 24.55, "trim", 0.3)                 # cornice
        b.wall(a, c, 24.55, EAVE, "wall", 0.02)                 # high parapet
        b.strip(a, c, EAVE-0.25, EAVE, "trim", 0.14)
    # roofs set back behind parapets: copper truncated hips on connectors,
    # low gable/hip roofs on 1909 end wings
    b.hip(-41.5, -11.5, -8.6, 16.8, 24.6, 26.6, inset=6.0, mat="accent")
    b.hip(11.8, 42.5, -8.2, 17.4, 24.6, 26.6, inset=6.0, mat="accent")
    b.hip(-63.0, -42.8, -21.8, 11.6, 24.6, 26.9, inset=7.0)
    b.hip(43.9, 63.4, -20.6, 12.5, 24.6, 26.9, inset=7.0)
    # central block (5 stories) rising above parapet
    b.rect_walls(-11.0, 11.6, -18.0, 20.2, 24.0, 31.0, "wall")
    b.box(0.3, 1.1, 31.25, 24.2, 39.8, 0.5, "trim")
    # square platform, balustrade, second platform framed by pediments
    b.box(0, 1.0, 31.9, 19.5, 19.5, 1.3, "wall")
    for (cx, cy, sx, sy) in [(0, 9.55, 17.5, 0.35), (0, -7.55, 17.5, 0.35),
                             (-8.55, 1.0, 0.35, 17.5), (8.55, 1.0, 0.35, 17.5)]:
        b.box(cx, cy, 32.95, sx, sy, 0.85, "trim")              # balustraded parapet
    b.rect_walls(-8.0, 8.0, -7.0, 9.0, 32.5, 36.6, "wall")
    # pediments + triple arched windows on all four platform facades
    faces = [([-8, 9.0], [8, 9.0], [0, 1]), ([8, -7.0], [-8, -7.0], [0, -1]),
             ([8.0, 9.0], [8.0, -7.0], [1, 0]), ([-8.0, -7.0], [-8.0, 9.0], [-1, 0])]
    for a, c, n in faces:
        b.poly(a, c, 0.5, 15.4, [(-0.5, 36.6), (0.5, 36.6), (0.0, 39.0)], "trim", 0.22, normal=n)
        for t in (0.32, 0.5, 0.68):
            b.win(a, c, t, 1.15, 33.4, 35.9, rows=2, normal=n)
            b.disc(a, c, t, 1.15, 35.9, "accent", 0.09, half=True, normal=n)
        for t in (0.2, 0.41, 0.59, 0.8):                        # Corinthian pilasters
            b.rect(a, c, t, 0.55, 32.7, 36.5, "trim", 0.12, normal=n)
    # copper dome: drum with 16 oeils-de-boeuf, dome, lantern, Liberty statue
    b.cyl(0, 1.0, 36.6, 8.8, 1.7, "accent", seg=24)
    for k in range(16):
        ang = 2*math.pi*k/16
        cx, cy = 8.88*math.cos(ang), 1.0+8.88*math.sin(ang)
        tx, ty = -math.sin(ang), math.cos(ang)
        b.disc([cx-tx, cy-ty], [cx+tx, cy+ty], 0.5, 0.95, 37.45, "trim", 0.03,
               seg=12, normal=[math.cos(ang), math.sin(ang)])
    b.sphere(0, 1.0, 39.1, 9.05, "accent", y_scale=0.66, seg=24, rings=11)
    for (cx, cy) in [(-6.6, -5.6), (6.6, -5.6), (-6.6, 7.6), (6.6, 7.6)]:
        b.sphere(cx, cy, 32.6, 2.25, "accent", y_scale=0.72, seg=16, rings=8)  # half-domes
    b.cyl(0, 1.0, 44.35, 1.25, 1.7, "accent", seg=14)
    b.cone(0, 1.0, 46.05, 1.05, 1.15, "accent", seg=14)
    b.box(0, 1.0, 47.85, 0.42, 0.42, 1.85, "accent")            # statue (to 48.77)
    b.box(0.45, 1.0, 48.35, 0.85, 0.2, 0.2, "accent")
    for x in (-8, -4, 0, 4, 8):  # central-block fifth-story windows
        b.win([x-0.8, 20.2], [x+0.8, 20.2], 0.5, 1.2, 25.2, 29.2, rows=2, normal=[0, 1])
        b.win([x-0.8, -18.0], [x+0.8, -18.0], 0.5, 1.2, 25.2, 29.2, rows=2, normal=[0, -1])
    # north portico: granite stair, Ionic columns, entablature, consoles
    for i in range(9):
        hh = 6.0*(9-i)/9
        b.box(0, 20.6+i*0.82, hh/2, 11.0, 0.85, hh, "trim")
    for sx in (-6.1, 6.1):
        b.box(sx, 23.6, 3.4, 1.1, 6.4, 6.8, "wall")             # stair cheeks
        b.cyl(sx, 26.6, 6.8, 0.32, 1.1, "accent", seg=10)      # light standards
        b.sphere(sx, 26.6, 8.25, 0.48, "trim", y_scale=0.9, seg=12, rings=8)
    for x in (-4.5, -1.5, 1.5, 4.5):                            # 4 columns in photos; text says five
        b.cyl(x, 22.35, 6.0, 0.56, 7.62, "trim", seg=16)
        b.box(x, 22.35, 13.85, 1.35, 1.35, 0.45, "trim")
    b.box(0, 22.0, 14.65, 13.4, 2.3, 1.25, "trim")              # entablature / MONTANA frieze
    for x in (-4.8, -1.6, 1.6, 4.8):
        b.box(x, 21.55, 17.3, 1.15, 1.1, 4.1, "wall")           # consoles
    b.box(0, 21.3, 19.85, 9.5, 1.5, 1.1, "trim")                # pedestal
    for sx in (-6.3, 6.3):
        b.cyl(sx, 21.2, 19.4, 0.55, 1.5, "trim", seg=12)        # urns
    a, c = [-11.0, 20.2], [11.6, 20.2]                          # central north face
    for t in (0.455, 0.545):
        b.door(a, c, t, 1.7, 6.0, 10.6, normal=[0, 1])          # twin doors
    b.disc(a, c, 0.5, 4.3, 11.15, "trim", 0.07, half=True, normal=[0, 1])
    b.disc(a, c, 0.5, 3.9, 11.15, "accent", 0.1, half=True, normal=[0, 1])
    for k in range(-2, 3):                                      # radiating mullions
        ang = math.radians(90+k*32)
        b.poly(a, c, 0.5, 3.9, [(0, 11.15), (0.5*math.cos(ang), 11.15+1.95*math.sin(ang)),
                                 (0.5*math.cos(ang)+0.03, 11.15+1.95*math.sin(ang))],
               "trim", 0.13, normal=[0, 1])
    for t in (0.24, 0.76):
        b.disc(a, c, t, 1.35, 12.3, "accent", 0.1, normal=[0, 1])  # oeils-de-boeuf
    # window rows, north + south facades by zone (ground/2nd/3rd/attic)
    rows = [(1.3, 4.3, 1.15), (8.0, 12.6, 1.35), (15.4, 19.6, 1.35), (21.6, 23.5, 1.0)]
    zones_n = [(-62, -44, 12.25), (-40, -13, 17.35), (14, 40, 18.2), (45, 62, 13.25)]
    zones_s = [(-62, -44, -22.95), (-40, -13, -9.55), (14, 40, -8.85), (45, 62, -21.55)]
    for zones, ny in [(zones_n, 1), (zones_s, -1)]:
        for x0, x1, y in zones:
            n = max(3, int((x1-x0)/3.9))
            for i in range(n):
                x = x0 + (x1-x0)*(i+0.5)/n
                for (h0, h1, w) in rows:
                    b.win([x-1, y], [x+1, y], 0.5, w, h0, h1, rows=2, normal=[0, ny])
                b.poly([x-1, y], [x+1, y], 0.5, 2.0,
                       [(-0.5, 12.75), (0.5, 12.75), (0.0, 13.55)], "trim", 0.1, normal=[0, ny])
    # central block side windows + flanking portico windows
    for sx, n in [(-11.0, [-1, 0]), (11.6, [1, 0])]:
        for y in (-12, -4, 4, 12):
            for (h0, h1, w) in rows[1:3]:
                b.win([sx, y-1], [sx, y+1], 0.5, w, h0, h1, rows=2, normal=n)
    for x in (-9.2, -7.2, 7.6, 9.6):
        b.win([x-0.8, 20.2], [x+0.8, 20.2], 0.5, 1.25, 8.0, 12.6, rows=2, normal=[0, 1])
        b.win([x-0.8, 20.2], [x+0.8, 20.2], 0.5, 1.25, 15.4, 19.6, rows=2, normal=[0, 1])
        b.win([x-0.8, 20.2], [x+0.8, 20.2], 0.5, 1.1, 1.3, 4.3, normal=[0, 1])
    # 1909 wing pavilions: inset two-story colonnades, north + south of end wings
    for (x0, x1, y, ny) in [(-61, -46, 13.1, 1), (46, 61, 14.1, 1),
                            (-61, -46, -23.8, -1), (46, 61, -22.4, -1)]:
        for i in range(5):
            x = x0 + (x1-x0)*i/4
            b.cyl(x, y, 6.6, 0.48, 13.4, "trim", seg=14)
        b.box((x0+x1)/2, y, 20.45, abs(x1-x0)+1.6, 1.0, 0.9, "trim")
        b.box((x0+x1)/2, y, 6.35, abs(x1-x0)+1.6, 1.0, 0.55, "trim")
    # end elevations windows
    for sx, n, y0, y1 in [(-63.9, [-1, 0], -20, 10), (64.3, [1, 0], -19, 11)]:
        for i in range(6):
            y = y0 + (y1-y0)*(i+0.5)/6
            for (h0, h1, w) in rows:
                b.win([sx, y-1], [sx, y+1], 0.5, w, h0, h1, rows=2, normal=n)
    # rear (south) entrance: pediment, semicircular window, glass foyer
    a, c = [11.6, -18.0], [-11.0, -18.0]
    b.poly(a, c, 0.5, 15.0, [(-0.5, 24.6), (0.5, 24.6), (0.0, 27.6)], "trim", 0.3, normal=[0, -1])
    b.disc(a, c, 0.5, 5.2, 16.8, "trim", 0.07, half=True, normal=[0, -1])
    b.disc(a, c, 0.5, 4.8, 16.8, "accent", 0.1, half=True, normal=[0, -1])
    for t in (0.38, 0.62):
        b.rect(a, c, t, 0.8, 8.0, 21.0, "trim", 0.14, normal=[0, -1])  # engaged pilasters
    b.box(0, -19.7, 2.3, 7.2, 3.4, 4.6, "accent")               # glass foyer
    b.box(0, -19.7, 4.85, 7.8, 3.9, 0.5, "trim")
    for x in (-9.2, 9.6):
        b.win([x-0.8, -18.0], [x+0.8, -18.0], 0.5, 1.25, 8.0, 12.6, rows=2, normal=[0, -1])
        b.win([x-0.8, -18.0], [x+0.8, -18.0], 0.5, 1.25, 15.4, 19.6, rows=2, normal=[0, -1])
    return b

if __name__ == "__main__":
    finish(REF, "Montana State Capitol Building", GERS, build(),
           [0.79, 0.71, 0.59, 1], [0.42, 0.40, 0.38, 1], [0.24, 0.42, 0.38, 1],
           EAVE, TOTAL,
           "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7 viewed; "
           "NRHP heights override placeholder: wings 90ft=27.43m, dome 160ft=48.77m; "
           "sandstone/granite, copper dome, north Ionic portico (4 columns in photos, "
           "text says five), pavilion colonnades, rear pediment + glass foyer. "
           "No generic generator, no photo textures.", "ashlar")
