#!/usr/bin/env python3
"""MANUAL bespoke model: William Harmon House (86002747), Miles City.

Read nomination Section 7 and viewed Photos PDF pp.1,3,5,7,9 (south,
southwest, west, northwest, southeast). 1887 2.5-story brick Queen Anne,
sandstone foundation, hip roof, front cross-gable with scalloped shingles,
1903-10 wraparound Neo-Classical veranda on brick columns with pedimented
entry, cottage window, west angular bay + low 5-window dormer, east
hipped dormers, corbeled eaves, 3 brick chimneys. Barn/garage excluded.
Local frame rotated 23 deg (street grid). NO generic generator."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))

import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
from PIL import Image, ImageDraw
ROOT = _REPO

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

REF, GERS = "86002747", "24106a59-efa8-4091-8935-49df67520916"
EAVE, TOTAL = 7.33, 10.55  # eave Overture; total manifest 10.06 + hip ridge/photo
ROT = 23.0  # local frame: x=u toward rear (NE), y=v toward west (NW); front faces SW

def build():
    wpts, _src = footprint(GERS)
    c, s = math.cos(math.radians(ROT)), math.sin(math.radians(ROT))
    pts = [[p[0]*c+p[1]*s, -p[0]*s+p[1]*c] for p in wpts]  # world -> local (u,v)
    b = B(pts, rot_deg=ROT)
    # local footprint u -4.8..7.2, v -12.9..7.6 incl. wraparound veranda;
    # main brick block inset behind veranda on front + both sides (front half)
    b.rect_walls(-2.6, 7.2, -10.7, 1.3, 0.0, 0.7, "trim")      # sandstone foundation
    b.rect_walls(-2.6, 7.2, -10.7, 1.3, 0.7, EAVE, "wall")     # brick
    b.rect_walls(-0.6, 7.2, 1.3, 5.6, 0.0, 0.7, "trim")        # west bay/bays block
    b.rect_walls(-0.6, 7.2, 1.3, 5.6, 0.7, EAVE, "wall")
    # corbeled brick eaves band + string course
    for (x0, x1, y0, y1) in [(-2.6, 7.2, -10.7, 1.3), (-0.6, 7.2, 1.3, 5.6)]:
        b.wall([x0, y0], [x1, y0], 6.8, EAVE, "trim", 0.14, normal=[0, -1])
        b.wall([x0, y1], [x1, y1], 6.8, EAVE, "trim", 0.14, normal=[0, 1])
    b.wall([-2.6, -10.7], [-2.6, 1.3], 6.8, EAVE, "trim", 0.14, normal=[-1, 0])
    b.hip(-2.95, 7.55, -11.05, 5.95, EAVE, TOTAL, inset=3.4)   # hip roof
    # front (south) cross-gable, scalloped-shingle gable, paired windows below
    b.gable(-3.7, 0.9, -9.7, -4.7, 7.45, 10.35, axis="x", ridge_pos=-7.2, gable_mat="trim")
    b.win([-3.32, -9.7], [-3.32, -4.7], 0.5, 0.7, 8.15, 9.25, rows=2, normal=[-1, 0])
    a, cc = [-2.6, -10.7], [-2.6, 1.3]  # front wall, v east(-) to west(+)
    b.win(a, cc, 0.27, 2.3, 1.0, 3.05, cols=3, rows=2)         # cottage window
    b.rect(a, cc, 0.27, 2.6, 3.08, 3.32, "trim", 0.09)          # segmental header
    for t in (0.225, 0.32):
        b.win(a, cc, t, 0.85, 4.55, 6.65, rows=2)              # pair, 2nd story bay
    b.win(a, cc, 0.62, 0.9, 4.55, 6.65, rows=2)
    b.win(a, cc, 0.85, 0.9, 4.55, 6.65, rows=2)
    b.win(a, cc, 0.58, 0.9, 1.15, 3.0, rows=2)
    # arched entry near SW corner (west end of front)
    b.door(a, cc, 0.92, 1.05, 0.35, 2.7)
    b.disc(a, cc, 0.92, 1.05, 2.7, "accent", 0.08, half=True)
    b.disc(a, cc, 0.92, 1.35, 2.7, "trim", 0.06, half=True)
    # wraparound Neo-Classical veranda: brick columns, entablature, lattice base
    cols_front = [(-4.8, v) for v in (-12.4, -9.7, -7.0, -4.3, -1.6, 1.1, 3.2)]
    cols_west = [(u, 3.5) for u in (-2.2, 0.4)]
    cols_east = [(u, -12.88) for u in (-2.2, 0.4)]
    for (u, v) in cols_front + cols_west + cols_east:
        b.cyl(u, v, 0.35, 0.3, 3.2, "wall", seg=12)
        b.box(u, v, 0.18, 0.78, 0.78, 0.36, "trim")
        b.box(u, v, 3.62, 0.72, 0.72, 0.18, "trim")
    b.box(-3.75, -4.69, 3.92, 2.6, 16.9, 0.22, "roof")         # front veranda roof
    b.box(-2.2, 2.45, 3.92, 5.6, 2.6, 0.17, "roof")           # west return
    b.box(-2.2, -11.85, 3.92, 5.6, 2.6, 0.17, "roof")         # east return
    b.box(-5.02, -4.69, 3.68, 0.18, 16.9, 0.34, "trim")        # entablature
    b.box(-1.95, 3.72, 3.68, 6.1, 0.18, 0.34, "trim")
    b.box(-1.95, -13.12, 3.68, 6.1, 0.18, 0.34, "trim")
    b.box(-4.8, -4.69, 0.5, 0.08, 16.2, 0.55, "trim")          # lattice base
    b.box(-1.95, 3.5, 0.5, 5.6, 0.08, 0.55, "trim")
    b.box(-1.95, -12.88, 0.5, 5.6, 0.08, 0.55, "trim")
    # pedimented entry projection on veranda front, west of centre
    b.gable(-5.5, -3.9, -0.4, 3.4, 4.0, 5.05, axis="x", ridge_pos=1.5, gable_mat="trim")
    # west elevation: angular bay + conical-ish roof, windows; rear 3-sided bay
    b.box(0.9, 5.95, 1.85, 3.0, 0.85, 3.7, "wall")
    b.cone(0.9, 5.55, 3.75, 2.15, 1.85, "roof", seg=16)
    for u in (-0.1, 0.9, 1.9):
        b.win([u-0.45, 6.39], [u+0.45, 6.39], 0.5, 0.72, 1.15, 3.0, rows=2, normal=[0, 1])
    for u in (3.6, 5.2, 6.6):
        b.win([u-0.5, 5.6], [u+0.5, 5.6], 0.5, 0.85, 1.15, 3.0, rows=2, normal=[0, 1])
        b.win([u-0.5, 5.6], [u+0.5, 5.6], 0.5, 0.85, 4.55, 6.65, rows=2, normal=[0, 1])
    # low wide gabled dormer, west roof slope, five small fixed windows
    b.box(4.4, 4.55, 8.15, 3.6, 1.5, 1.35, "trim")
    b.gable(2.45, 6.35, 3.65, 5.65, 8.85, 9.55, axis="y", ridge_pos=4.4, gable_mat="trim")
    for i in range(5):
        u = 3.05 + i*0.68
        b.win([u-0.26, 5.32], [u+0.26, 5.32], 0.5, 0.44, 7.85, 8.55, normal=[0, 1])
    # east elevation windows + two hipped dormers
    for u in (-1.2, 1.8, 4.6):
        b.win([u-0.5, -10.7], [u+0.5, -10.7], 0.5, 0.88, 1.15, 3.0, rows=2, normal=[0, -1])
        b.win([u-0.5, -10.7], [u+0.5, -10.7], 0.5, 0.88, 4.55, 6.65, rows=2, normal=[0, -1])
    for u in (1.6, 4.9):
        b.box(u, -9.35, 8.2, 1.25, 1.35, 1.5, "wall")
        b.hip(u-0.8, u+0.8, -10.25, -8.45, 8.95, 9.75, inset=0.55, mat="roof")
        b.win([u-0.4, -10.04], [u+0.4, -10.04], 0.5, 0.62, 7.8, 8.75, rows=2, normal=[0, -1])
    # rear lean-to + windows
    b.box(7.55, -4.0, 1.6, 0.9, 5.5, 3.2, "wall")
    b.quad_pts("roof", [((7.05, -6.9), 3.55), ((7.05, -1.1), 3.55),
                        ((8.15, -1.1), 3.15), ((8.15, -6.9), 3.15)], ref=(0, 1, 0))
    for v in (-8.5, -4.0, 0.0, 3.6):
        b.win([7.2, v-0.5], [7.2, v+0.5], 0.5, 0.88, 4.55, 6.65, rows=2, normal=[1, 0])
    # three tall brick chimneys
    for (u, v, top) in [(-1.7, 2.1, 12.3), (3.4, -2.2, 12.5), (6.4, 3.2, 11.7)]:
        b.box(u, v, (top+6.5)/2, 0.85, 0.85, top-6.5, "wall")
        b.box(u, v, top+0.08, 1.02, 1.02, 0.18, "trim")
    return b

if __name__ == "__main__":
    finish(REF, "Harmon, William, House", GERS, build(),
           [0.54, 0.29, 0.22, 1], [0.35, 0.29, 0.26, 1], [0.17, 0.20, 0.22, 1],
           EAVE, 12.67,  # total incl. chimneys; ridge TOTAL=10.55
           "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7,9 viewed; "
           "2.5-story brick Queen Anne, hip roof, front cross-gable, wraparound veranda "
           "on brick columns, west angular bay + 5-window dormer, east hipped dormers, "
           "3 chimneys. Eave 7.33m Overture, ridge 10.55m. No generic generator, "
           "no photo textures.", "brick")
