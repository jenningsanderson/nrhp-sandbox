#!/usr/bin/env python3
"""DeSmet Schoolhouse, 6105 Old Hwy 10 W, Missoula (Folk Vernacular, 1-room).
Evidence: nomination Text S7 (read); Photos pp.1,3,5,7 viewed (SE, SW rear
addition, NE entrance, NW elevations, Oct 1990).
Form: single-story rectangular RED BRICK mass, steeply-pitched gable roof,
wood shingles, shallow overhanging eaves, common bond, fieldstone foundation,
brick chimney originally at ridgeline, symmetrical NE entrance (central door,
rectangular transom, segmental arch, originally open wood porch deck/stairs;
photo shows small gabled hood on posts), SE+NW sides each THREE wide-set
double-hung windows w/ segmental arches, SW rear offset exit + 1933 single-story
wood-frame addition (shed roof, corrugated metal over shingles, clapboard,
cornerboards, 1/1 windows E/W, offset door S).
Footprint 16.8 x 8.0m axis NE-SW: e3 = NE entrance gable, e2 = SE, e0 = NW, e1 = SW rear.
Main brick block modeled on NE ~11m of footprint, addition on SW remainder
narrower (photo), both inside footprint outline."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'0c980dfa-5db6-4420-9259-3ba96cf5b9f4','version':1,
  'outline':[[-114.097387,46.929537],[-114.097534,46.929424],[-114.097455,46.929376],[-114.097308,46.929489],[-114.097387,46.929537]]},
]
footprints.use(FOOTPRINTS, name='DeSmet Schoolhouse')
from _batch2_finish import finish, panels

def openings(b, edge_idx, count, h0, h1, w=0.9, arch=False, door_at=None):
    """Bespoke openings with deeper offsets than builder default so trim/glass
    do not z-fight in painter renders (render1 bowtie artifact)."""
    a, c = b.edges()[edge_idx]; n, L = b.outward(a, c)
    d = [(c[0]-a[0])/L, (c[1]-a[1])/L]
    for k in range(count):
        t = (k+1)/(count+1); m = "door" if door_at is not None and k == door_at else "glass"
        hh0 = 0.05 if m == "door" else h0
        pts2 = [(-w/2, hh0), (w/2, hh0), (w/2, h1)]
        if arch:
            for i in range(1, 7):
                ang = math.pi*i/6; pts2.append((w/2*math.cos(ang), h1+w/2*math.sin(ang)*0.8))
            pts2.append((-w/2, h1))
        else:
            pts2.append((-w/2, h1))
        for scale, mm, off in [(1.28, "trim", 0.05), (1.0, m, 0.16)]:
            cx2 = a[0]+(c[0]-a[0])*t+n[0]*off; cy2 = a[1]+(c[1]-a[1])*t+n[1]*off
            poly = [[cx2+d[0]*u*scale, h, -(cy2+d[1]*u*scale)] for u, h in pts2]
            cen = [sum(p[i] for p in poly)/len(poly) for i in range(3)]
            for i in range(len(poly)):
                b.tri(mm, cen, poly[i], poly[(i+1) % len(poly)])

def prism_roof(b, eave, ridge, axis):
    """True gable prism over footprint rectangle: 2 slopes + gable triangles,
    replacing builder fan roof which read as hip/pyramid in render1."""
    ax = axis; perp = [-ax[1], ax[0]]
    proj = [(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
    side = [(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
    a0, a1, s0, s1 = min(proj)-0.35, max(proj)+0.35, min(side)-0.35, max(side)+0.35
    def pt(aa, ss): return [b.cx+ax[0]*aa+perp[0]*ss, b.cy+ax[1]*aa+perp[1]*ss]
    for ss in (s0, s1):
        b.quad("roof", b.P(pt(a0, ss), eave), b.P(pt(a1, ss), eave),
               b.P(pt(a1, (s0+s1)/2), ridge), b.P(pt(a0, (s0+s1)/2), ridge))
    for aa in (a0+0.35, a1-0.35):
        b.tri("wall", b.P(pt(aa, s0+0.35), eave), b.P(pt(aa, s1-0.35), eave),
              b.P(pt(aa, (s0+s1)/2), ridge))

b = B("91000151", wall=(0.63,0.39,0.29),  # red brick, lighter (B/W photos read pale) roof=(0.34,0.28,0.23),
      trim=(0.86,0.84,0.78), accent=(0.55,0.53,0.50))
# footprint axes: u = NE along long axis, v = SE across
u = [math.sin(math.radians(42)), math.cos(math.radians(42))]
v = [u[1], -u[0]]
cx, cy = b.cx, b.cy
def rect(cu, cv, lu, lv):
    pts = []
    for su, sv in [(-1,-1), (1,-1), (1,1), (-1,1)]:
        pts.append([cx+u[0]*(cu+su*lu/2)+v[0]*(cv+sv*lv/2),
                    cy+u[1]*(cu+su*lu/2)+v[1]*(cv+sv*lv/2)])
    return pts
# main block: NE portion (cu from -2.6 to +8.4), full 8.0m width
main_pts = rect(2.9, 0.0, 11.0, 8.0)
b.pts = main_pts
EAVE, RIDGE = 3.95, 7.05  # 12ft classroom walls + steep gable (photos)
b.walls(0.45, 0.0, "stone")          # random fieldstone foundation
b.walls(EAVE, 0.45, "wall")
prism_roof(b, EAVE, RIDGE, u)
# edges of main rect: e0 SW(rear), e1 SE, e2 NE entrance, e3 NW (order from rect())
panels(b, 1, 1, 1.1, 2.9, w=1.05, arch=True, door_at=0)  # NE central entrance (e1)
panels(b, 2, 3, 1.25, 3.25, w=0.8, arch=True)            # SE three tall windows (e2)
panels(b, 0, 3, 1.25, 3.25, w=0.8, arch=True)            # NW three tall windows (e0)
# Independent review: 1940 bracketed GABLE hood on 2 posts (Photos pp.1,5),
# not a flat porch slab. Entrance face e1 centre, outward = +u.
ec=rect(8.4,0.0,0.01,0.01)[0]
for sv in (-1.15,1.15):
    p=[cx+u[0]*9.75+v[0]*sv,cy+u[1]*9.75+v[1]*sv]
    b.box("trim",p[0],p[1],0.15,3.0,0.16,0.16)
def UV(cu,cv): return [cx+u[0]*cu+v[0]*cv,cy+u[1]*cu+v[1]*cv]
b.tri("trim",b.P(UV(9.9,-1.5),3.0),b.P(UV(9.9,1.5),3.0),b.P(UV(9.9,0),3.95))
for sgn in (-1,1):
    b.quad("roof",b.P(UV(10.05,sgn*1.65),3.0),b.P(UV(10.05,0),4.05),
           b.P(UV(8.35,0),4.05),b.P(UV(8.35,sgn*1.65),3.0))
b.quad("stone",b.P(UV(8.4,-1.5),0.15),b.P(UV(8.4,1.5),0.15),
       b.P(UV(10.0,1.5),0.15),b.P(UV(10.0,-1.5),0.15))  # concrete deck
# metal stovepipe near ridge toward rear (Photos pp.3,7; brick chimney is 'originally')
p=UV(-0.5,0.35); b.box("accent",p[0],p[1],RIDGE-0.5,RIDGE+0.75,0.22,0.22)
# 1933 rear addition: SW remainder, narrower clapboard box + shed roof
add_pts = rect(-5.7, 0.0, 5.4, 7.2)  # near full width (Photo p.3)
b.walls(2.75, 0.0, "trim", add_pts)
# shed roof slab sloping down to SW
hi = [rect(-3.0, -3.85, 0.01, 0.01)[0], rect(-3.0, 3.85, 0.01, 0.01)[0]]
lo = [rect(-8.65, 3.85, 0.01, 0.01)[0], rect(-8.65, -3.85, 0.01, 0.01)[0]]
b.quad("accent", b.P(hi[0], 3.35), b.P(hi[1], 3.35), b.P(lo[0], 2.8), b.P(lo[1], 2.8))
# addition openings: SW door offset + side windows (approx via boxes on faces)
for cu, cv, yaw in [(-8.45, 1.6, math.atan2(v[1], v[0])), (-8.45, -1.6, math.atan2(v[1], v[0])),
                    (-5.7, 3.65, math.atan2(u[1], u[0])), (-5.7, -3.65, math.atan2(u[1], u[0]))]:
    px, py = cx+u[0]*cu+v[0]*cv, cy+u[1]*cu+v[1]*cv
    mat = "door" if (cu < -8 and cv > 0) else "glass"  # SW face: door + window (Photo p.3)
    b.box(mat, px, py, 0.05 if mat == "door" else 1.05, 2.15, 0.9, 0.1, yaw=yaw)
finish(b, eave=EAVE, total=RIDGE+0.75,
  height_source="12ft interior walls (text) + steep gable proportions in Photos pp.1,5,7; Overture height null",
  gaps=["Noncontributing resource on property excluded; addition is contributing-era 1933 fabric modeled in outline",
        "4/4 sash lights, transom, cornerboards not modeled at scale",
        "Brick/shingle colours from text (red brick, wood shingle); B/W photos"],
  mismatch="Footprint 16.8 x 8.0m (134 m2, OSM w844413490, exact address match 6105) includes main block + rear addition as one rectangle; modeled as brick main (NE 11m) + near-full-width clapboard addition (SW, Photo p.3) inside that outline per Photos pp.3,7.",
  quotes=["traditional, one-room, red brick school house... single-story building is a rectangular mass, with a steeply-pitched gable roof",
          "entrance on the northeast elevation... centrally located with a single door under a rectangular transom",
          "Southeast and northwest elevations... each includes a group of three wide-set window openings",
          "In 1933, a single story, wood frame addition was added to the rear... shed roof... siding is wooden clapboard"],
  photo_pages=[1,3,5,7], iterations=3,
  review_notes="Render vs Photos p.5 NE entrance + p.1 SE three windows.")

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
        _repo / "models/montana/by-gers/0c980dfa-5db6-4420-9259-3ba96cf5b9f4/model.gltf",
        _here.parent / "models-by-gers/0c980dfa-5db6-4420-9259-3ba96cf5b9f4.gltf",
        _repo / "public/models/montana/91000151.gltf",
        _here / "model.gltf",
        _here / "91000151.gltf",
        _here / "0c980dfa-5db6-4420-9259-3ba96cf5b9f4.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 91000151 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 91000151 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
