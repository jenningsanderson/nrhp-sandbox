#!/usr/bin/env python3
"""MANUAL bespoke model: Gilpatrick--Root House (05000883), Helena.

Read nomination Section 7 + elevation descriptions and viewed Photos PDF
pp.1,3,5,7,9 (east front, south, west/rear, north dormer, garage).
1875 brick, 1931 Cotswold Cottage stucco remodel: 1.5 story, rubble stone
foundation, front-gable north bay, side-gabled south bay, shed porch in
ell with half-wall, hipped west kitchen bay, diamond-light windows,
breakfast-nook extension, gabled north dormer. Separate garage excluded
(not in Overture footprint). NO generic generator, no photo textures.
Plan x=east y=north; glTF [x,height,-y]."""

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

REF, GERS = "05000883", "801b8780-26bf-4451-88e1-3887dd6d0ac0"
EAVE, TOTAL = 3.55, 7.36  # total = manifest; Overture ML height 4.93 is between eave/ridge

def build():
    pts, _src = footprint(GERS)
    b = B(pts)
    # footprint edges: 0 north,1 west-north,2 step,3 west-south,4 south,
    # 5 east-south (porch back wall),6 porch return,7 east-north front gable bay
    for i in range(len(pts)):
        a, c = pts[i], pts[(i+1) % len(pts)]
        b.wall(a, c, 0.0, 0.55, "roof", 0.03)          # rubble stone foundation
        b.strip(a, c, 0.55, 0.68, "trim", 0.06)
        b.wall(a, c, 0.55, EAVE, "wall", 0.0)          # stuccoed brick
    # intersecting steep roofs: north front-gable (ridge E-W), south side-gable
    # bay (ridge N-S, gable to Power St), west kitchen hip (lower)
    b.gable(-10.45, 8.45, -2.55, 5.3, EAVE, TOTAL, axis="x", ridge_pos=1.37)
    b.gable(-0.6, 7.3, -6.05, -0.8, EAVE, 6.7, axis="y", ridge_pos=3.35)
    b.hip(-10.45, 0.2, -6.0, 0.95, 3.35, 5.3, inset=2.2)
    b.hip(-10.65, -8.55, 0.55, 4.95, 2.95, 4.05, inset=1.0)  # hipped back-entry porch
    # wide boxed eaves (trim fascia bands on principal edges)
    for i in (0, 4, 7):
        b.strip(pts[i], pts[(i+1) % len(pts)], 3.32, 3.58, "trim", 0.2)
    # shed-roofed porch in the ell (east, south bay): half-wall, posts, shed roof
    b.box(8.0, -4.55, 0.52, 0.28, 2.3, 1.05, "wall")
    b.box(8.0, -4.55, 1.1, 0.36, 2.4, 0.12, "trim")
    for y in (-3.35, -2.5):
        b.box(8.02, y, 1.95, 0.15, 0.15, 1.8, "trim")
    b.quad_pts("roof", [((6.75, -6.0), 3.38), ((6.75, -2.1), 3.38),
                        ((8.5, -2.1), 2.88), ((8.5, -6.0), 2.88)], ref=(0, 1, 0))
    b.box(8.48, -4.05, 2.82, 0.1, 3.95, 0.16, "trim")
    # entry door + diamond-light sidelights on porch back wall (edge 5)
    a, c = pts[5], pts[6]
    b.door(a, c, 0.78, 1.0, 0.12, 2.35)
    for t in (0.545, 1.0):
        if t < 1: b.win(a, c, t, 0.36, 0.55, 2.2, rows=2)
    b.win(a, c, 0.22, 0.8, 1.05, 2.6, rows=2)
    # east front-gable bay (edge 7): ribbon of three + single gable window
    a, c = pts[7], pts[0]
    for t in (0.28, 0.5, 0.72):
        b.win(a, c, t, 0.95, 1.05, 2.75, rows=2)
    b.win(a, c, 0.5, 0.8, 4.35, 5.75, rows=2)
    # south elevation (edge 4): two windows in east bay + gable window
    a, c = pts[4], pts[5]
    for t in (0.79, 0.93):
        b.win(a, c, t, 0.95, 1.05, 2.75, rows=2)
    b.win(a, c, 0.77, 0.8, 4.25, 5.55, rows=2)
    b.win(a, c, 0.45, 0.85, 1.05, 2.6, rows=2)
    # breakfast-nook shed extension, south centre-west, six-light windows
    b.box(-2.6, -6.3, 1.25, 2.6, 1.05, 2.5, "wall")
    b.quad_pts("roof", [((-4.05, -5.75), 2.95), ((-1.15, -5.75), 2.95),
                        ((-1.15, -7.0), 2.55), ((-4.05, -7.0), 2.55)], ref=(0, 1, 0))
    b.win([-3.9, -6.83], [-1.3, -6.83], 0.5, 1.7, 1.0, 2.25, cols=3, rows=2, normal=[0, -1])
    b.win([-3.9, -6.8], [-3.9, -5.8], 0.5, 0.7, 1.0, 2.25, cols=2, rows=2, normal=[-1, 0])
    # north elevation (edge 0): two small east, pair west, gabled dormer
    a, c = pts[0], pts[1]
    for t in (0.16, 0.3):
        b.win(a, c, t, 0.7, 1.5, 2.5, rows=2)
    for t in (0.7, 0.79):
        b.win(a, c, t, 0.8, 1.1, 2.6, rows=2)
    b.box(-5.5, 4.45, 4.95, 2.3, 1.35, 2.1, "trim")   # siding dormer (photo p.7)
    b.gable(-6.85, -4.15, 3.65, 5.35, 6.0, 6.75, axis="y", ridge_pos=-5.5, gable_mat="trim")
    b.win([-6.6, 5.14], [-4.4, 5.14], 0.5, 0.75, 4.65, 5.65, cols=2, normal=[0, 1])
    # west/rear: back door in hipped porch, centre + smaller south window
    b.door(pts[1], pts[2], 0.5, 0.95, 0.12, 2.25)
    a, c = pts[3], pts[4]
    b.win(a, c, 0.42, 0.85, 1.05, 2.6, rows=2)
    b.win(a, c, 0.74, 0.65, 1.3, 2.4, cols=3, rows=2)
    b.box(-7.6, 2.6, 6.6, 0.55, 0.55, 2.6, "roof")    # chimney (photo p.7)
    return b

if __name__ == "__main__":
    finish(REF, "Gilpatrick--Root House", GERS, build(),
           [0.91, 0.87, 0.78, 1], [0.29, 0.25, 0.22, 1], [0.16, 0.19, 0.19, 1],
           EAVE, 7.9,  # total incl. chimney; ridge TOTAL=7.36
           "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7,9 viewed; "
           "total 7.36m manifest, eave 3.55m photo proportion, Overture ML height 4.93m "
           "between eave and ridge; stucco, steep intersecting gables, porch in ell. "
           "No generic generator, no photo textures.", "stucco")
