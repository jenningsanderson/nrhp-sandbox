#!/usr/bin/env python3
"""MANUAL bespoke: Paxson, Edgar, House, Missoula (86002935), 1890/1912-19.
Read Section 7 + Photos PDF pp.1,3,5,7 (captions 2,4,6,8: E,N,W,S elevs).
Evidence: 1-1/2 story wood-frame vernacular, beveled lapped siding + corner
boards, rubblestone foundation; main (southeast) facade central door flanked
by 1/1 windows w/ colored-glass upper sash + large cottage window; 1-story
pedimented hipped porch on six square posts w/ frieze brackets (front);
southwest elevation small fixed sash + three-sided square bay window w/
transoms; 1-story lean-to at west corner (2 small windows flanking entry);
1-story hip-roofed addition wraps north/northwest rear; northeast main block
two 1/1 w/ diamond leaded upper sash; single shouldered brick chimney at
east corner; three pedimented gable dormers w/ square-butted shingles -
SW+NE paired 1/1, larger SE (front) tripled 1/1; rear 2nd-story gable atop
hip addition. Photos: steep hip main roof, big front dormer, porch across
front, bay at SW under its own hip, rear gable dormer large (p.3).
Footprint (Overture/OSM): 9.3 (SE front) x 12.9 m rotated rectangle.
ML height 6.78/total 10.35 too tall for 1-1/2 story in photos; eave 3.55,
ridge 7.3, front dormer peak 7.9 by proportion. Siding color unknown
(B/W photos) - muted grey-green, flagged.
Local: u NE(+) along SE front, v NW(+) toward rear. Front face v=-6.47.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'bfa76b05-5d2f-4f7e-b67e-cbb4a218df14','version':2,
  'outline':[[-114.007529,46.860869],[-114.007615,46.86081],[-114.007494,46.860727],[-114.007408,46.860786],[-114.007529,46.860869]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002935", "bfa76b05-5d2f-4f7e-b67e-cbb4a218df14"
EU = (0.711, 0.703)    # NE along front
EV = (-0.703, 0.711)   # NW to rear
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
W, D = 4.65, 6.47      # half front width / half depth
EAVE, RIDGE = 3.55, 7.3
MV1 = 2.2              # main block rear wall (addition behind)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def quad_uv(mat, ph):
        p = [P(T(u, v), h) for u, v, h in ph]
        g.quad(mat, p[0], p[1], p[2], p[3], u=3, v=2)
    def dormer(face_seg, center_t, width, base, top, peak, nwin, back):
        """Gable dormer on a vertical face segment; back=(u,v) roof merge point."""
        a, bb = face_seg
        B.wall(a, bb, top, "wall", base, 0)
        for i in range(nwin):
            t = center_t + (i-(nwin-1)/2)*(width/max(nwin,1))/math.dist(a, bb)
            B.rect(a, bb, t, width/max(nwin,1)-0.22, base+0.55, top-0.25, mullions=0)
        # pediment triangle over face
        mid = [(a[0]+bb[0])/2, (a[1]+bb[1])/2]
        g.triangle("wall", P(a, top), P(bb, top), P(mid, peak))
        back_pt = T(*back)
        for end in (a, bb):  # roof plane quad: face edge -> back ridge point
            g.quad("roof", P(end, top), P(mid, peak), P(back_pt, peak-0.55),
                   P(back_pt, top-0.35), u=2, v=1)
        for end in (a, bb):  # cheeks down to roof
            seg = (end, back_pt)
            B.wall(seg[0], seg[1], top-0.35, "wall", base-0.5, 0)
    # --- main block (front portion) walls ---
    faces = {"front": S(-W, -D, W, -D), "ne": S(W, -D, W, MV1),
             "sw": S(-W, MV1, -W, -D)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.07)        # rubblestone foundation
        B.strip(seg[0], seg[1], EAVE-0.3, EAVE, "trim", 0.10)  # frieze + brackets band
    for u in (-W, W):  # corner boards front
        B.rect(faces["front"][0], faces["front"][1], (u+W)/(2*W), 0.22, 0.55, EAVE-0.3,
               mat="trim", trim=False, mullions=0)
    # --- steep hip roof over main block, ridge along v ---
    ov = 0.42
    lo = [(-W-ov, -D-ov), (W+ov, -D-ov), (W+ov, MV1+0.3), (-W-ov, MV1+0.3)]
    r0, r1 = (0, -D+2.6), (0, MV1-1.2)
    quad_uv("roof", [(lo[0][0], lo[0][1], EAVE), (lo[1][0], lo[1][1], EAVE),
                     (r0[0], r0[1], RIDGE), (r0[0], r0[1], RIDGE)])  # front hip (degenerate top edge ok via tri below)
    g.triangle("roof", P(T(*lo[0]), EAVE), P(T(*lo[1]), EAVE), P(T(*r0), RIDGE))
    quad_uv("roof", [(lo[1][0], lo[1][1], EAVE), (lo[2][0], lo[2][1], EAVE),
                     (r1[0], r1[1], RIDGE), (r0[0], r0[1], RIDGE)])
    quad_uv("roof", [(lo[3][0], lo[3][1], EAVE), (lo[0][0], lo[0][1], EAVE),
                     (r0[0], r0[1], RIDGE), (r1[0], r1[1], RIDGE)])
    g.triangle("roof", P(T(*lo[2]), EAVE), P(T(*lo[3]), EAVE), P(T(*r1), RIDGE))
    box("roof", 0, (r0[1]+r1[1])/2, 0.3, r1[1]-r0[1], RIDGE-0.1, RIDGE+0.06)
    # --- rear 1-story hip addition wrapping north/northwest + rear gable ---
    au, av1, ah = W-0.35, D, 3.1
    for seg in [S(au, MV1, au, av1), S(au, av1, -au, av1), S(-au, av1, -au, MV1)]:
        B.wall(seg[0], seg[1], ah, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    lo2 = [(-au-0.35, MV1-0.2), (au+0.35, MV1-0.2), (au+0.35, av1+0.35), (-au-0.35, av1+0.35)]
    rr = [(-1.7, (MV1+av1)/2), (1.7, (MV1+av1)/2)]
    quad_uv("roof", [(lo2[3][0], lo2[3][1], ah), (lo2[2][0], lo2[2][1], ah),
                     (rr[1][0], rr[1][1], 5.0), (rr[0][0], rr[0][1], 5.0)])
    g.triangle("roof", P(T(*lo2[2]), ah), P(T(*lo2[1]), ah), P(T(*rr[1]), 5.0))
    g.triangle("roof", P(T(*lo2[0]), ah), P(T(*lo2[3]), ah), P(T(*rr[0]), 5.0))
    # rear 2nd-story gable atop addition (photo p.3)
    dormer(S(1.9, av1-0.1, -1.9, av1-0.1), 0.5, 3.8, 3.0, 5.6, 6.7, 2, (0, av1-2.3))
    # front (SE) large dormer, tripled 1/1; side dormers paired
    dormer(S(-1.85, -D+0.55, 1.85, -D+0.55), 0.5, 3.7, EAVE-0.15, 6.15, 7.9, 3, (0, -D+2.3))
    dormer(S(W-0.55, -3.4, W-0.55, -0.6), 0.5, 2.8, EAVE-0.15, 5.9, 7.4, 2, (2.1, -2.0))
    dormer(S(-W+0.55, -0.6, -W+0.55, -3.4), 0.5, 2.8, EAVE-0.15, 5.9, 7.4, 2, (-2.1, -2.0))
    # --- front fenestration: central door, flanking 1/1, cottage window ---
    f = faces["front"]
    B.door(f[0], f[1], 0.5, w=1.05, h0=0.55, h1=2.85, transom=True)
    B.rect(f[0], f[1], ( -2.6+W)/(2*W), 1.0, 1.15, 2.95, mullions=0)
    B.rect(f[0], f[1], (2.9+W)/(2*W), 1.7, 1.25, 2.8, mullions=1)  # cottage window
    ne = faces["ne"]
    for vpos in (-4.2, -1.2, 1.2):
        B.rect(ne[0], ne[1], (vpos+D)/(MV1+D), 0.95, 1.15, 2.95, mullions=0)
    sw = faces["sw"]
    B.rect(sw[0], sw[1], (MV1-0.9)/(MV1+D), 0.65, 1.7, 2.6, mullions=0)  # small fixed sash
    # rear addition windows
    rseg = S(au, av1, -au, av1)
    for t in (0.22, 0.78):
        B.rect(rseg[0], rseg[1], t, 0.9, 1.2, 2.7, mullions=0)
    # --- three-sided square bay on SW elevation near front, own hip cap ---
    bu, bv0, bv1 = -W-0.85, -5.3, -2.7
    bay_faces = [S(bu, bv0, bu, bv1), S(-W, bv0, bu, bv0+0.85), S(bu, bv1-0.85, -W, bv1)]
    # angled faces approximated by segments above; front bay face:
    B.wall(bay_faces[0][0], bay_faces[0][1], 3.15, "wall")
    B.rect(bay_faces[0][0], bay_faces[0][1], 0.5, 1.5, 1.05, 2.75, mullions=1)
    B.rect(bay_faces[0][0], bay_faces[0][1], 0.5, 1.5, 2.82, 3.08, mat="trim", trim=False, mullions=2)
    for seg in bay_faces[1:]:
        B.wall(seg[0], seg[1], 3.15, "wall")
        B.rect(seg[0], seg[1], 0.5, 0.8, 1.05, 2.75, mullions=0)
    quad_uv("roof", [(bu-0.3, bv0-0.3, 3.3), (bu-0.3, bv1+0.3, 3.3),
                     (-W+0.3, bv1+0.3, 3.85), (-W+0.3, bv0-0.3, 3.85)])
    # --- pedimented hipped front porch, six square posts ---
    pv = -D-1.95
    box("trim", 0, (pv-D)/2, 2*W-0.2, 2.05, 0.32, 0.55)  # porch deck
    lo3 = [(-W+0.05, pv-0.25), (W-0.05, pv-0.25), (W-0.05, -D+0.2), (-W+0.05, -D+0.2)]
    quad_uv("roof", [(lo3[0][0], lo3[0][1], 3.35), (lo3[1][0], lo3[1][1], 3.35),
                     (2.6, pv+1.15, 4.15), (-2.6, pv+1.15, 4.15)])
    g.triangle("roof", P(T(*lo3[1]), 3.35), P(T(*lo3[2]), 3.35), P(T(2.6, pv+1.15), 4.15))
    g.triangle("roof", P(T(*lo3[3]), 3.35), P(T(*lo3[0]), 3.35), P(T(-2.6, pv+1.15), 4.15))
    # pediment over porch center front
    g.triangle("trim", P(T(-1.5, pv-0.28), 3.35), P(T(1.5, pv-0.28), 3.35), P(T(0, pv-0.28), 4.05))
    for i in range(6):
        u = -W+0.55 + i*(2*W-1.1)/5
        c = T(u, pv+0.15); B.column(c[0], c[1], 0.55, 3.35, r=0.11, mat="trim", square=True)
        box("trim", u, pv+0.15, 0.42, 0.1, 2.95, 3.35)  # frieze bracket
    box("trim", 0, pv+0.15, 2*W-0.6, 0.09, 3.12, 3.35)  # porch frieze
    B.steps(f[0], f[1], 0.5, w=1.8, top=0.55, n=3)
    # --- shouldered brick chimney at east (NE front) corner ---
    box("wall", W-0.15, -D+1.3, 0.9, 0.9, 0, 5.2)
    box("wall", W-0.15, -D+1.3, 0.72, 0.72, 5.2, 7.65)
    box("trim", W-0.15, -D+1.3, 0.88, 0.88, 7.42, 7.65)
    # lean-to at west corner (SW side, rearward): shed roof, entry + 2 windows
    lu0, lu1 = -W-1.15, -W+0.05
    for seg in [S(lu0, 0.6, lu0, 4.6), S(lu0, 4.6, lu1, 4.6)]:
        B.wall(seg[0], seg[1], 2.75, "wall")
    quad_uv("roof", [(lu0-0.25, 0.35, 2.85), (lu0-0.25, 4.85, 2.85),
                     (lu1+0.3, 4.85, 3.45), (lu1+0.3, 0.35, 3.45)])
    lseg = S(lu0, 0.6, lu0, 4.6)
    B.door(lseg[0], lseg[1], 0.5, w=0.9, h0=0.15, h1=2.35, transom=False)
    for t in (0.18, 0.82):
        B.rect(lseg[0], lseg[1], t, 0.6, 1.5, 2.3, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Paxson, Edgar, House", GERS, B,
        [0.56, 0.58, 0.51, 1], [0.34, 0.33, 0.32, 1], [0.18, 0.22, 0.26, 1],
        EAVE, 7.9,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. 1-1/2 story lapped-"
        "siding vernacular, steep hip roof (eave 3.55m, ridge 7.3m, front "
        "dormer peak 7.9m by photo proportion; ML 6.78/10.35 rejected), "
        "triple front dormer + paired side dormers, pedimented hipped porch "
        "on six square posts, three-sided SW bay, rear hip addition + rear "
        "gable, west lean-to, shouldered brick chimney east corner. Siding "
        "color unknown from B/W photos. Footprint 9.3x12.9m used as-is. "
        "No generator, no photo textures.",
        texture="clapboard")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/bfa76b05-5d2f-4f7e-b67e-cbb4a218df14/model.gltf",
        _here.parent / "models-by-gers/bfa76b05-5d2f-4f7e-b67e-cbb4a218df14.gltf",
        _repo / "public/models/montana/86002935.gltf",
        _here / "model.gltf",
        _here / "86002935.gltf",
        _here / "bfa76b05-5d2f-4f7e-b67e-cbb4a218df14.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 86002935 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 86002935 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
