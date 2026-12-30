#!/usr/bin/env python3
"""Guy Ressler Homestead House, Huson vicinity (1906). Bespoke manual model.
Evidence: nomination Text S7 narrative (read in full); Photos PDF is a 150x90 PNG
placeholder (not digitized as PDF) - SUBSTITUTE photos embedded in Text PDF
pp.25,27,29,31 viewed (front stoop/door, gable-end + side, long side + stovepipe).
Form: 1-story rectangular log cabin 18 x 24.5 ft, front-gable roof, concrete pier
foundation, log purlins + corrugated galvanized metal roof, purlins extend ~4ft
beyond front (SE) wall sheltering open stoop, peeled logs steeple-notched,
cement-daubed chinking, front door offset right w/ diamond light + shuttered
6-light window left, SW central 3-light, rear pair 4-light casements, NE 3-light
toward front, board shutters (1998), two stainless stovepipes.
Footprint edges: e1 = SE front gable end (6.2m), e0 SW long, e2 NE long, e3 NW rear."""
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
 {'gersId':'f248d1ee-be9e-4726-b7a7-22e8f85f118f','version':4,
  'outline':[[-114.62628,47.21928],[-114.626166,47.219239],[-114.626128,47.219289],[-114.626242,47.219329],[-114.62628,47.21928]]},
]
footprints.use(FOOTPRINTS, name='Ressler, Guy, Homestead House')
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

b = B("12000980", wall=(0.42,0.30,0.19), roof=(0.72,0.73,0.72),
      trim=(0.30,0.21,0.13), accent=(0.25,0.25,0.26))
EAVE, RIDGE = 2.55, 4.55  # 1-story log walls + steep front gable (Text photos pp.29,31)
b.walls(EAVE, 0.25, "wall")
# concrete piers
for p in b.pts:
    b.box("stone", p[0]*0.92+b.cx*0.08, p[1]*0.92+b.cy*0.08, 0.0, 0.3, 0.45, 0.45)
# log courses: thin shadow strips on every wall (peeled horizontal logs, photos)
for a, c in b.edges():
    n, L = b.outward(a, c)
    for i in range(1, 9):
        h = 0.25 + i*(EAVE-0.25)/9
        b.quad("trim", b.P([a[0]+n[0]*0.03, a[1]+n[1]*0.03], h),
               b.P([c[0]+n[0]*0.03, c[1]+n[1]*0.03], h),
               b.P([c[0]+n[0]*0.03, c[1]+n[1]*0.03], h+0.045),
               b.P([a[0]+n[0]*0.03, a[1]+n[1]*0.03], h+0.045))
# Independent review: porch() slab floated across door/window; photo stoop is
# sheltered by the purlin roof overhang itself, no separate slab.
ax=[0.88,-0.47]; perp=[0.47,0.88]
proj=[(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in b.pts]
side=[(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in b.pts]
a0,a1,s0,s1=min(proj)-0.35,max(proj)+1.25,min(side)-0.4,max(side)+0.4  # +1.25m front overhang
def pt(aa,ss): return [b.cx+ax[0]*aa+perp[0]*ss,b.cy+ax[1]*aa+perp[1]*ss]
for ss in (s0,s1):
    b.quad("roof",b.P(pt(a0,ss),EAVE),b.P(pt(a1,ss),EAVE),
           b.P(pt(a1,(s0+s1)/2),RIDGE),b.P(pt(a0,(s0+s1)/2),RIDGE))
for aa in (min(proj),max(proj)):
    b.tri("wall",b.P(pt(aa,s0+0.4),EAVE),b.P(pt(aa,s1-0.4),EAVE),b.P(pt(aa,(s0+s1)/2),RIDGE))
for ss in (-2.4,-1.2,0.0,1.2,2.4):  # exposed purlin ends under front overhang
    hh=RIDGE-abs(ss)/3.1*(RIDGE-EAVE)-0.15
    p=pt(max(proj)+0.9,ss); b.box("trim",p[0],p[1],hh-0.1,hh+0.1,0.22,0.22)
# stoop deck only (milled lumber, text)
a,c=b.edges()[1]; n,L=b.outward(a,c)
b.quad("trim",b.P([a[0],a[1]],0.18),b.P([c[0],c[1]],0.18),
       b.P([c[0]+n[0]*1.1,c[1]+n[1]*1.1],0.18),b.P([a[0]+n[0]*1.1,a[1]+n[1]*1.1],0.18))
panels(b, 1, 2, 1.05, 1.95, w=0.8, door_at=1)  # window left, door offset right
panels(b, 0, 1, 1.05, 1.9, w=0.75)              # SW central 3-light
panels(b, 2, 1, 1.05, 1.9, w=0.75)              # NE 3-light toward front
panels(b, 3, 1, 1.05, 1.95, w=1.15)             # rear pair of casements
# board shutters (1998, photos pp.29,31) flanking front + side windows
for ei,tt in [(1,1/3),(0,0.5),(2,0.5)]:
    a,c=b.edges()[ei]; n,L=b.outward(a,c); d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
    for sgn in (-1,1):
        x=a[0]+(c[0]-a[0])*tt+d[0]*0.68*sgn+n[0]*0.09
        y=a[1]+(c[1]-a[1])*tt+d[1]*0.68*sgn+n[1]*0.09
        b.box("trim",x,y,1.0,2.0,0.5,0.08,yaw=math.atan2(d[1],d[0]))
# two stainless stovepipes, one each roof side (text + photo p.31)
for s,aa in [(-1,-1.6),(1,1.6)]:  # one each slope, staggered (photo p.31)
    p=pt(aa,1.05*s); b.box("accent",p[0],p[1],RIDGE-1.1,RIDGE+0.85,0.2,0.2)
finish(b, eave=EAVE, total=RIDGE+0.85,
  height_source="Estimated from 1-story log form in Text-PDF photos pp.29,31; Overture height null",
  gaps=["Photos PDF not digitized (PNG placeholder returned); substitute photos embedded in nomination Text PDF pp.25-31 viewed and cited",
        "Diamond door light, steeple notches, chinking poles not modeled at this scale; board shutters added in independent review",
        "Log colour estimated from B/W photos"],
  mismatch="Footprint 9.7 x 6.2m (60 m2, ML) vs nomination 24.5 x 18 ft (7.47 x 5.49m, 41 m2): ML outline likely includes roof/purlin overhang. Form rooted in footprint; plan ~30% long - flagged, not rescaled silently.",
  quotes=["one-story, rectangular, log bearing building with a front-gable roof and a concrete pier foundation. The one-room cabin measures 18 feet by 24 feet 6 inches",
          "purlins extend about four feet beyond the wall, forming an overhang that shelters an open stoop",
          "front (southeast) wall has an entry offset right of center... shuttered window opening with a six-light fixed sash is located in the left half",
          "tops of two stainless steel stove pipes project above the roof, one on each side"],
  photo_pages=["Text PDF pp.25,27,29,31 (Photos PDF not digitized - PNG placeholder)"],
  iterations=4, review_notes="Render vs Text-PDF photo p.29 gable-end view.")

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
        _repo / "models/montana/by-gers/f248d1ee-be9e-4726-b7a7-22e8f85f118f/model.gltf",
        _here.parent / "models-by-gers/f248d1ee-be9e-4726-b7a7-22e8f85f118f.gltf",
        _repo / "public/models/montana/12000980.gltf",
        _here / "model.gltf",
        _here / "12000980.gltf",
        _here / "f248d1ee-be9e-4726-b7a7-22e8f85f118f.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 12000980 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 12000980 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
