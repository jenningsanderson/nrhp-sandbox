#!/usr/bin/env python3
"""MANUAL bespoke: Milwaukee Depot, Missoula (82003175), 1910, J.A. Lindstrand.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8: looking SW, SW, NE, addition).
Evidence: depot 94x44ft two-story + baggage 76x28ft one-story, both brick,
cast-concrete detailing/base, hipped roofs (Spanish tile originally, asphalt
shingles on depot hip by 1980, tile retained on tower), lower floor large
double-hung + transom band >50% wall, second floor rounded-arch band on heavy
cast lintel, two Mission towers (~5 and ~3 stories, parapet walls, stretched
window detailing, tall tower 8 mini-Romanesque observation windows 2/side),
modillion eaves, four entrances through tapered concrete base with pyramidal
steps, striped canopies at tower-base entrances (photos), 1980-81 gable-roofed
connector addition with band of five panes on south wall, 12ft-wide exterior
chimney on west side of baggage, massive brick planters/new stairs north.
FOOTPRINT: Overture/OSM polygon (u -35.8..28.9, v -11.4..13.0 in local frame)
merges depot+baggage+connector into one simplified polygon; dimensions match
S7 (28.6x13.4m depot east, 23.2x8.5m baggage west offset to SW, connector
between). Towers not delineated in polygon - placed on north (track) facade
per photos looking SW (tall tower east end, short tower west third).
Heights: eave 8.69m Overture; tall tower 17.4m (~5 stories, = manifest total),
short tower 12.7m (~3 stories), hip ridge 11.0m by photo proportion.
Local: u NW->SE along building, v SW->NE (north/track side +v).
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
 {'gersId':'147b0363-d075-47c6-a447-83269d2b36b2','version':2,
  'outline':[[-113.9983958,46.867631],[-113.9984049,46.8676184],[-113.9984973,46.8676497],[-113.9987912,46.8677493],[-113.9988479,46.8676711],[-113.998554,46.8675715],[-113.9984616,46.8675402],[-113.998488,46.8675038],[-113.9981267,46.8673814],[-113.9980345,46.8675086],[-113.9983958,46.867631]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82003175", "147b0363-d075-47c6-a447-83269d2b36b2"
EU = (0.78, -0.62); EV = (0.62, 0.78)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]

def vol(B, u0, u1, v0, v1):
    pts = [T(u0,v0), T(u1,v0), T(u1,v1), T(u0,v1)]
    b = Builder(pts); b.g = B.g
    faces = {"N": (T(u0,v1), T(u1,v1)), "S": (T(u1,v0), T(u0,v0)),
             "E": (T(u1,v1), T(u1,v0)), "W": (T(u0,v0), T(u0,v1))}
    return b, faces

def hip(B, u0, u1, v0, v1, eave, top, inset, mat="roof", over=0.45):
    u0-=over; u1+=over; v0-=over; v1+=over
    if (u1-u0) >= (v1-v0):
        vm=(v0+v1)/2; ru0,ru1=u0+inset,u1-inset
        B.roof_quad(mat,(T(u0,v0),eave),(T(u1,v0),eave),(T(ru1,vm),top),(T(ru0,vm),top))
        B.roof_quad(mat,(T(u1,v1),eave),(T(u0,v1),eave),(T(ru0,vm),top),(T(ru1,vm),top))
        B.g.triangle(mat,P(T(u1,v0),eave),P(T(u1,v1),eave),P(T(ru1,vm),top))
        B.g.triangle(mat,P(T(u0,v1),eave),P(T(u0,v0),eave),P(T(ru0,vm),top))
    else:
        um=(u0+u1)/2; rv0,rv1=v0+inset,v1-inset
        B.roof_quad(mat,(T(u1,v0),eave),(T(u1,v1),eave),(T(um,rv1),top),(T(um,rv0),top))
        B.roof_quad(mat,(T(u0,v1),eave),(T(u0,v0),eave),(T(um,rv0),top),(T(um,rv1),top))
        B.g.triangle(mat,P(T(u0,v1),eave),P(T(u1,v1),eave),P(T(um,rv1),top))
        B.g.triangle(mat,P(T(u1,v0),eave),P(T(u0,v0),eave),P(T(um,rv0),top))

def gable_u(B, u0, u1, v0, v1, eave, top, mat="roof", gmat="wall", over=0.35):
    vm=(v0+v1)/2
    B.roof_quad(mat,(T(u0-over,v0-over),eave),(T(u1+over,v0-over),eave),(T(u1+over,vm),top),(T(u0-over,vm),top))
    B.roof_quad(mat,(T(u1+over,v1+over),eave),(T(u0-over,v1+over),eave),(T(u0-over,vm),top),(T(u1+over,vm),top))
    for u in (u0,u1):
        B.g.triangle(gmat,P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,vm),top))

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    EAVE = 8.69
    # ---------- depot block ----------
    d, df = vol(B, -1.0, 27.6, -1.0, 12.4)
    for seg in df.values():
        d.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        d.strip(seg[0], seg[1], 0, 1.15, "trim", 0.14)          # tapered concrete base
        d.strip(seg[0], seg[1], 1.15, 1.38, "trim", 0.20)
        d.strip(seg[0], seg[1], 4.62, 4.95, "trim", 0.13)      # heavy cast lintel band
        d.strip(seg[0], seg[1], 8.18, 8.42, "trim", 0.16)      # eave / modillion band
        for i in range(28):                                     # modillions (long faces approx)
            pass
    hip(B, -1.0, 27.6, -1.0, 12.4, EAVE, 11.0, 6.2)
    # fenestration: N (track) + S long faces, bays aligned lower/upper
    for fname, u0, u1 in (("N", -1.0, 27.6), ("S", -1.0, 27.6)):
        seg = df[fname]
        for i in range(11):
            u = 1.2 + i*2.42
            if fname=="N" and (2.0 < u < 8.0 or 21.0 < u < 27.6): continue  # towers
            t = (u-u0)/(u1-u0) if fname=="N" else (u1-u)/(u1-u0)
            d.rect(seg[0], seg[1], t, 1.25, 1.38, 3.85, mullions=0)         # double-hung
            d.rect(seg[0], seg[1], t, 1.25, 4.02, 4.55, mullions=1)         # transom
            d.arch(seg[0], seg[1], t, 1.15, 5.25, 7.75)                     # arched band
    # east end face (photo p.1 foreground): 4 bays
    seg = df["E"]
    for i, v in enumerate((1.2, 3.9, 6.6, 9.3)):
        t = (12.4-v)/13.4
        if v > 6.0: continue  # tall tower zone
        d.rect(seg[0], seg[1], t, 1.25, 1.38, 3.85, mullions=0)
        d.rect(seg[0], seg[1], t, 1.25, 4.02, 4.55, mullions=1)
        d.arch(seg[0], seg[1], t, 1.15, 5.25, 7.75)
    # west end: 2 windows removed for connector (S7) - upper arches only
    seg = df["W"]
    for v in (2.5, 5.5, 8.5):
        d.arch(seg[0], seg[1], (v+1)/13.4, 1.15, 5.25, 7.75)
    # entrances N + S with pyramidal steps + striped canopy slabs
    for fname, u in (("N", 14.5), ("S", 14.5), ("S", 24.5)):
        seg = df[fname]; u0,u1=-1.0,27.6
        t = (u-u0)/(u1-u0) if fname=="N" else (u1-u)/(u1-u0)
        d.door(seg[0], seg[1], t, w=1.7, h0=1.15, h1=3.9, double=True, transom=True)
        d.steps(seg[0], seg[1], t, w=2.6, top=1.15, n=4)
    # ---------- towers ----------
    def tower(u0, u1, v0, v1, top, tall):
        tb, tf = vol(B, u0, u1, v0, v1)
        for seg in tf.values():
            tb.wall(seg[0], seg[1], top-1.5, "wall", 0, 0)
            tb.strip(seg[0], seg[1], 0, 1.15, "trim", 0.14)
            tb.strip(seg[0], seg[1], 4.62, 4.95, "trim", 0.13)
            tb.strip(seg[0], seg[1], 8.18, 8.42, "trim", 0.16)
        # Mission parapet: stepped gable caps on N and S faces + corner pinnacles
        for fname in ("N","S","E","W"):
            seg = tf[fname]
            # parapet wall band
            tb.strip(seg[0], seg[1], top-1.5, top-0.85, "wall", 0.05)
            tb.strip(seg[0], seg[1], top-0.85, top-0.68, "trim", 0.12)
            # central stepped gable block
            L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
            tb.rect(seg[0], seg[1], 0.5, L*0.52, top-0.68, top-0.18, mat="wall", trim=False, mullions=0)
            tb.rect(seg[0], seg[1], 0.5, L*0.30, top-0.18, top, mat="wall", trim=False, mullions=0)
            tb.rect(seg[0], seg[1], 0.5, L*0.34, top-0.05, top+0.02, mat="trim", trim=False, mullions=0)
            tb.rect(seg[0], seg[1], 0.5, L*0.56, top-0.24, top-0.14, mat="trim", trim=False, mullions=0)
        for (cu,cv) in ((u0,v0),(u0,v1),(u1,v0),(u1,v1)):
            c=T(cu,cv); yaw=math.atan2(-EU[1],EU[0])
            B.g.box("wall",[c[0],top-0.55,-c[1]],[0.55,1.7,0.55],yaw=yaw)
            B.g.box("trim",[c[0],top+0.32,-c[1]],[0.68,0.16,0.68],yaw=yaw)
        # tile cap roof inside parapet
        hip(B, u0+0.3, u1-0.3, v0+0.3, v1-0.3, top-0.9, top-0.25, 1.6, mat="roof", over=0.0)
        # stretched vertical window slits + arched window near top, N/E/W faces
        for fname in ("N","E","W"):
            seg=tf[fname]
            tb.rect(seg[0], seg[1], 0.5, 0.55, 5.0, top-4.4, mullions=0)
            tb.arch(seg[0], seg[1], 0.5, 0.85, top-4.2, top-2.7)
            if tall:  # mini-Romanesque pair (2 per side)
                for t in (0.32,0.68):
                    tb.arch(seg[0], seg[1], t, 0.5, top-2.45, top-1.65)
            else:
                for t in (0.35,0.65):
                    tb.arch(seg[0], seg[1], t, 0.55, top-2.5, top-1.7)
        # tower-base entrance N with canopy
        seg=tf["N"]
        tb.door(seg[0], seg[1], 0.5, w=1.6, h0=1.15, h1=3.9, double=True, transom=True)
        tb.steps(seg[0], seg[1], 0.5, w=2.5, top=1.15, n=4)
        # striped canopy: sloped slab on brackets
        a,b = T((u0+u1)/2-1.5, v1), T((u0+u1)/2+1.5, v1)
        a2,b2 = T((u0+u1)/2-1.5, v1+1.5), T((u0+u1)/2+1.5, v1+1.5)
        B.roof_quad("trim",(a,4.75),(b,4.75),(b2,4.25),(a2,4.25))
        B.roof_quad("accent",(T((u0+u1)/2-0.5,v1),4.78),(T((u0+u1)/2+0.5,v1),4.78),
                    (T((u0+u1)/2+0.5,v1+1.5),4.28),(T((u0+u1)/2-0.5,v1+1.5),4.28))
    tower(21.6, 27.8, 6.9, 13.1, 17.38, tall=True)    # tall ~5 stories, east end
    tower(2.2, 7.8, 7.1, 12.9, 12.68, tall=False)     # short ~3 stories
    # ---------- connector addition (1980-81) ----------
    c, cf = vol(B, -11.8, -1.0, -5.6, 2.2)
    for seg in cf.values():
        c.wall(seg[0], seg[1], 3.9, "wall", 0, 0)
        c.strip(seg[0], seg[1], 0, 0.85, "trim", 0.10)
    gable_u(B, -11.8, -1.0, -5.6, 2.2, 3.9, 5.5)
    seg=cf["S"]  # band of five panes + BAR double door (photo p.7, no lettering)
    for i in range(5):
        c.rect(seg[0], seg[1], 0.62+i*0.085, 1.35, 1.15, 3.35, mullions=0)
    c.door(seg[0], seg[1], 0.30, w=1.8, h0=0.85, h1=3.3, double=True, transom=True)
    c.steps(seg[0], seg[1], 0.30, w=2.4, top=0.85, n=3)
    seg=cf["N"]
    for i in range(4):
        c.rect(seg[0], seg[1], 0.2+i*0.2, 1.3, 1.2, 3.2, mullions=0)
    # ---------- baggage building ----------
    bg, bf = vol(B, -35.0, -11.8, -10.6, -2.1)
    for seg in bf.values():
        bg.wall(seg[0], seg[1], 4.9, "wall", 0, 0)
        bg.strip(seg[0], seg[1], 0, 0.9, "trim", 0.12)
        bg.strip(seg[0], seg[1], 4.45, 4.68, "trim", 0.14)
    hip(B, -35.0, -11.8, -10.6, -2.1, 4.9, 6.9, 4.2)
    for fname in ("N","S"):
        seg=bf[fname]
        for i in range(6):
            t=0.10+i*0.16
            if i in (1,4):  # freight doors
                bg.rect(seg[0], seg[1], t, 2.4, 0.25, 3.6, mat="accent", mullions=1)
            else:
                bg.rect(seg[0], seg[1], t, 1.15, 1.25, 3.7, mullions=0)
                bg.rect(seg[0], seg[1], t, 1.15, 3.85, 4.3, mullions=1)
    seg=bf["E"]
    bg.rect(seg[0], seg[1], 0.5, 1.2, 1.25, 3.7, mullions=0)
    # 12-ft exterior chimney, west side of baggage (photo p.5)
    ch, chf = vol(B, -36.1, -35.0, -9.4, -5.8)
    for seg in chf.values():
        ch.wall(seg[0], seg[1], 7.6, "wall", 0, 0)
        ch.strip(seg[0], seg[1], 7.25, 7.6, "trim", 0.10)
    c=T(-35.55,-7.6); yaw=math.atan2(-EU[1],EU[0])
    B.g.box("trim",[c[0],7.68,-c[1]],[1.35,0.18,3.9],yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Milwaukee Depot", GERS, B,
        [0.52,0.30,0.22,1],[0.34,0.28,0.24,1],[0.15,0.19,0.24,1],8.69,17.4,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Brick depot 28.6x13.4m two-story hip roof eave 8.69m (Overture), arched upper band, transom lower band, concrete base; tall Mission tower east 17.4m, short tower 12.7m, parapet caps/pinnacles, mini-Romanesque pairs; baggage 23.2x8.5m one-story hip west with 12ft chimney; 1980-81 gable connector. Footprint polygon merges all three volumes, towers undelineated (flagged). No generator, no photo textures.",
        texture="brick")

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
        _repo / "models/montana/by-gers/147b0363-d075-47c6-a447-83269d2b36b2/model.gltf",
        _here.parent / "models-by-gers/147b0363-d075-47c6-a447-83269d2b36b2.gltf",
        _repo / "public/models/montana/82003175.gltf",
        _here / "model.gltf",
        _here / "82003175.gltf",
        _here / "147b0363-d075-47c6-a447-83269d2b36b2.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 82003175 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 82003175 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
