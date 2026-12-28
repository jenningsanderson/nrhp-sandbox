"""Local-frame primitives for Tier B tranche 4 manual models.
Geometry decisions (form, heights, openings, features) live in each
<ref>.py; this only provides footprint-oriented rect/roof/panel/porch
primitives so rotated town grids stay rooted in the Overture footprint.
Local frame: u = house long/front axis (deg, EN), v = u+90deg.
Offsets (du,dv) metres from footprint centroid; sizes (su,sv) along u/v."""
import json, math
from pathlib import Path
from _batch2_builder import ROOT
from _batch2_finish import finish as _finish

class F:
    def __init__(self, b, u_deg):
        self.b = b; self.yaw = math.radians(u_deg)
        self.u = [math.cos(self.yaw), math.sin(self.yaw)]
        self.v = [-self.u[1], self.u[0]]
    def pt(self, du, dv):
        return [self.b.cx + self.u[0]*du + self.v[0]*dv,
                self.b.cy + self.u[1]*du + self.v[1]*dv]
    def rect(self, du, dv, su, sv):
        return [self.pt(du+x*su/2, dv+y*sv/2) for x, y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    def walls(self, du, dv, su, sv, h, h0=0.0, mat="wall"):
        self.b.walls(h, h0, mat, self.rect(du, dv, su, sv))
    def box(self, mat, du, dv, h0, h, su, sv):
        c = self.pt(du, dv); self.b.box(mat, c[0], c[1], h0, h, su, sv, yaw=self.yaw)
    def prism(self, mat, du, dv, r, h0, h, n=12):
        c = self.pt(du, dv)
        pts = [[c[0]+r*math.cos(2*math.pi*i/n), c[1]+r*math.sin(2*math.pi*i/n)] for i in range(n)]
        for i in range(n):  # indep: direct quads (B.walls skips <0.2m segments, collapsing slim columns)
            a, bb = pts[i], pts[(i+1) % n]
            self.b.quad(mat, self.b.P(a, h0), self.b.P(bb, h0), self.b.P(bb, h), self.b.P(a, h))
        cen = [c[0], h, -c[1]]
        for i in range(n): self.b.tri(mat, cen, self.b.P(pts[(i+1)%n], h), self.b.P(pts[i], h))
    def gable(self, du, dv, su, sv, eave, ridge, axis="u", over=0.4, gable_mat="wall", ends=("both",)):
        b = self.b
        def P(a, c, h):
            p = self.pt(a, c); return [p[0], h, -p[1]]
        if axis == "u":  # ridge along u, slopes +/-v, gable ends +/-u
            b.quad("roof", P(du-su/2-over, dv-sv/2-over, eave), P(du+su/2+over, dv-sv/2-over, eave),
                   P(du+su/2+over, dv, ridge), P(du-su/2-over, dv, ridge))
            b.quad("roof", P(du+su/2+over, dv+sv/2+over, eave), P(du-su/2-over, dv+sv/2+over, eave),
                   P(du-su/2-over, dv, ridge), P(du+su/2+over, dv, ridge))
            for sgn, name in [(-1, "neg"), (1, "pos")]:
                if "both" in ends or name in ends:
                    a = du + sgn*su/2
                    b.tri(gable_mat, P(a, dv-sv/2, eave), P(a, dv+sv/2, eave), P(a, dv, ridge))
        else:  # ridge along v
            b.quad("roof", P(du+su/2+over, dv-sv/2-over, eave), P(du+su/2+over, dv+sv/2+over, eave),
                   P(du, dv+sv/2+over, ridge), P(du, dv-sv/2-over, ridge))
            b.quad("roof", P(du-su/2-over, dv+sv/2+over, eave), P(du-su/2-over, dv-sv/2-over, eave),
                   P(du, dv-sv/2-over, ridge), P(du, dv+sv/2+over, ridge))
            for sgn, name in [(-1, "neg"), (1, "pos")]:
                if "both" in ends or name in ends:
                    c = dv + sgn*sv/2
                    b.tri(gable_mat, P(du-su/2, c, eave), P(du+su/2, c, eave), P(du, c, ridge))
    def hip(self, du, dv, su, sv, eave, ridge, over=0.45, ridge_frac=0.45):
        b = self.b
        def P(a, c, h):
            p = self.pt(a, c); return [p[0], h, -p[1]]
        corners = [(du-su/2-over, dv-sv/2-over), (du+su/2+over, dv-sv/2-over),
                   (du+su/2+over, dv+sv/2+over), (du-su/2-over, dv+sv/2+over)]
        if su >= sv:
            r = [(du-su*ridge_frac/2, dv), (du+su*ridge_frac/2, dv)]
        else:
            r = [(du, dv-sv*ridge_frac/2), (du, dv+sv*ridge_frac/2)]
        for i in range(4):
            a, c = corners[i], corners[(i+1) % 4]
            ra = min(r, key=lambda q: (a[0]-q[0])**2 + (a[1]-q[1])**2)
            rc = min(r, key=lambda q: (c[0]-q[0])**2 + (c[1]-q[1])**2)
            if ra is rc:
                b.tri("roof", P(a[0], a[1], eave), P(c[0], c[1], eave), P(ra[0], ra[1], ridge))
            else:
                b.quad("roof", P(a[0], a[1], eave), P(c[0], c[1], eave),
                       P(rc[0], rc[1], ridge), P(ra[0], ra[1], ridge))
    def panels(self, du, dv, su, sv, side, count, h0, h1, w=0.95, mat="glass",
               arch=False, door_at=None, ts=None):
        """Opening panels on one side of a local rect. side in +u,-u,+v,-v."""
        b = self.b
        ts = ts or [(k+1)/(count+1) for k in range(count)]
        for k, t in enumerate(ts):
            m = "door" if door_at is not None and k == door_at else mat
            hh0 = 0.05 if m == "door" else h0
            if side in ("+v", "-v"):
                a = du - su/2 + su*t; c = dv + (sv/2 if side == "+v" else -sv/2)
                out = 1 if side == "+v" else -1
                self.box("trim", a, c + out*0.04, hh0-0.09, h1+0.09, w+0.22, 0.15)
                self.box(m, a, c + out*0.10, hh0, h1, w, 0.15)
                if arch: self.box("trim", a, c + out*0.09, h1, h1+0.17, w*0.94, 0.16)  # indep: segmental arch, not floating cap
            else:
                c = dv - sv/2 + sv*t; a = du + (su/2 if side == "+u" else -su/2)
                out = 1 if side == "+u" else -1
                self.box("trim", a + out*0.04, c, hh0-0.09, h1+0.09, 0.15, w+0.22)
                self.box(m, a + out*0.10, c, hh0, h1, 0.15, w)
                if arch: self.box("trim", a + out*0.09, c, h1, h1+0.17, 0.16, w*0.94)
    def porch(self, du, dv, su, sv, side, h=2.9, depth=1.9, posts=4, frac=0.92, rail=True, hip_top=False):
        """Porch slab+posts+rail outside one side of a local rect."""
        b = self.b
        def P(a, c, hh):
            p = self.pt(a, c); return [p[0], hh, -p[1]]
        if side in ("+v", "-v"):
            out = 1 if side == "+v" else -1
            a0, a1 = du - su*frac/2, du + su*frac/2
            c0 = dv + out*sv/2; c1 = c0 + out*depth
            b.quad("roof", P(a0, c0, h+0.25), P(a1, c0, h+0.25), P(a1, c1, h), P(a0, c1, h))
            b.quad("stone", P(a0, c0, 0.14), P(a1, c0, 0.14), P(a1, c1, 0.14), P(a0, c1, 0.14))
            for k in range(posts):
                a = a0 + (a1-a0)*(k/(posts-1) if posts > 1 else 0.5)
                self.box("trim", a, c1 - out*0.12, 0, h, 0.22, 0.22)
            if rail:
                for k in range(int(su*frac/0.85)+1):  # indep: balusters
                    self.box("trim", a0+(a1-a0)*k/max(1,int(su*frac/0.85)), c1-out*0.12, 0.30, 0.78, 0.07, 0.07)
                self.box("trim", du, c1 - out*0.12, 0.78, 0.88, su*frac, 0.09)
                self.box("trim", du, c1 - out*0.12, 0.14, 0.30, su*frac, 0.07)
        else:
            out = 1 if side == "+u" else -1
            c0v, c1v = dv - sv*frac/2, dv + sv*frac/2
            a0 = du + out*su/2; a1 = a0 + out*depth
            b.quad("roof", P(a0, c0v, h+0.25), P(a0, c1v, h+0.25), P(a1, c1v, h), P(a1, c0v, h))
            b.quad("stone", P(a0, c0v, 0.14), P(a0, c1v, 0.14), P(a1, c1v, 0.14), P(a1, c0v, 0.14))
            for k in range(posts):
                c = c0v + (c1v-c0v)*(k/(posts-1) if posts > 1 else 0.5)
                self.box("trim", a1 - out*0.12, c, 0, h, 0.22, 0.22)
            if rail:
                for k in range(int(sv*frac/0.85)+1):
                    self.box("trim", a1-out*0.12, c0v+(c1v-c0v)*k/max(1,int(sv*frac/0.85)), 0.30, 0.78, 0.07, 0.07)
                self.box("trim", a1 - out*0.12, dv, 0.78, 0.88, 0.09, sv*frac)
                self.box("trim", a1 - out*0.12, dv, 0.14, 0.30, 0.07, sv*frac)
    def dormer(self, du, dv, side, base_h, w=1.3, hgt=1.25, shed=False):
        """Dormer box on a roof slope facing side (+v/-v/+u/-u)."""
        if side in ("+v", "-v"):
            out = 1 if side == "+v" else -1
            self.box("wall", du, dv, base_h, base_h+hgt, w, 1.25)
            self.box("glass", du, dv + out*0.66, base_h+0.22, base_h+hgt-0.18, w*0.58, 0.10)
            if shed:
                self.box("roof", du, dv, base_h+hgt, base_h+hgt+0.22, w+0.3, 1.55)
            else:
                self.gable(du, dv, w+0.25, 1.5, base_h+hgt, base_h+hgt+0.55, axis="v", over=0.08)
        else:
            out = 1 if side == "+u" else -1
            self.box("wall", du, dv, base_h, base_h+hgt, 1.25, w)
            self.box("glass", du + out*0.66, dv, base_h+0.22, base_h+hgt-0.18, 0.10, w*0.58)
            if shed:
                self.box("roof", du, dv, base_h+hgt, base_h+hgt+0.22, 1.55, w+0.3)
            else:
                self.gable(du, dv, 1.5, w+0.25, base_h+hgt, base_h+hgt+0.55, axis="u", over=0.08)
    def chimney(self, du, dv, top, mat="brick", s=0.52):  # indep: slimmer stacks
        self.box(mat, du, dv, top-1.9, top, s, s)

def finish(b, held=None, held_reason=None, independent_review=None, **kw):
    kw.setdefault("iterations", 2)
    stats = _finish(b, **kw)
    import sys as _sys
    if len(_sys.argv)>1 and "render3" in _sys.argv[1]:  # indep: true z-buffer render3
        from _independent_review_helpers import render_z
        from _batch2_builder import record as _rec, ROOT as _ROOT
        _az=float(_sys.argv[2]) if len(_sys.argv)>2 else 35
        render_z(_ROOT/"models/montana/by-gers"/_rec(b.ref)["match"]["gers"]/"model.gltf",
                 _ROOT/"pipeline/manual-review"/_sys.argv[1], az=_az)
    from _batch2_builder import record
    gers = record(b.ref)["match"]["gers"]
    p = ROOT / "models/montana/by-gers" / gers / "metadata.json"
    meta = json.loads(p.read_text())
    mat = meta["bestModel"]["materials"]
    mat["textCache"] = f"conflation/batch2/cache/{b.ref}-Text.pdf"
    mat["photosCache"] = f"conflation/batch2/cache/{b.ref}-Photos.pdf"
    meta["provenance"]["materials"] = mat
    meta["evidence"] = kw.get("quotes", [])
    meta["gaps"] = list(kw.get("gaps", [])) + [g for g in (independent_review or {}).get("gaps", []) if g not in kw.get("gaps", [])]
    meta["footprintMismatch"] = kw.get("mismatch")
    meta["iterations"] = kw["iterations"]
    if independent_review:
        meta["independentReview"] = independent_review
        meta["bestModel"]["independentReview"] = independent_review
    if held:
        meta["held"] = True; meta["heldReason"] = held_reason
    elif held is False:
        meta.pop("held", None); meta.pop("heldReason", None)
    p.write_text(json.dumps(meta, indent=1))
    return stats
