#!/usr/bin/env python3
"""MANUAL bespoke: Bellows House/Residence (96000120), Missoula, 1909.
Read S7 pp.1-2 + Photos pp.1,3,5,7 (captions 2,4,6,8).
Evidence: Neoclassical eclectic rectangular 1.5-story cast concrete block,
intersecting gable + simple hipped roofs, asphalt shingles, front-end gable
extends over full-width open front porch, clapboard pedimented gable w/ raking
cornice/frieze, paired 6-light casements + fanlight in front gable, pedimented
gable dormers N (3 windows) + S (1 window), porch architrave on Roman Doric
columns w/ capitals/plinths, latticed porch apron, off-center front door w/
vertical elliptical window, flanking large fixed windows w/ diamond-light
upper bands, concrete-block quoins, plain frieze, belt course ~2ft above
poured concrete foundation, side/rear 2/2 double-hung w/ concrete sills,
rear enclosed clapboard back porch under extending gable, louvered vent,
6/6 windows, 15-light rear door, latticed apron, concrete steps, covered
basement entry N side (recent).
Footprint 16.14x9.17m rectangle, long axis E-W: front (porch/gable) EAST
facing S Higgins, rear west. Porch inside footprint east strip.
Heights: eave 4.25m, front ridge 8.15m, chimney 8.8m by photo proportion;
Overture ML 6.09m treated as roof-mean, not ridge (flagged).
Palette: wall=cast concrete block (ashlar texture), trim=cream clapboard/
columns, roof=dark shingle, accent=dark glass/door.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'b1149cde-d292-496b-9f6b-4ea2d891fb2e','version':2,
  'outline':[[-113.99785,46.855272],[-113.99785,46.855189],[-113.997638,46.855189],[-113.997638,46.855272],[-113.99785,46.855272]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "96000120", "b1149cde-d292-496b-9f6b-4ea2d891fb2e"
EAVE, RIDGE = 4.25, 8.15
def S(x0,y0,x1,y1): return [x0,y0],[x1,y1]
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    # main block x -6.2..5.6, porch x 5.6..8.07, rear porch x -8.07..-6.2
    X0,X1,Y0,Y1=-6.2,5.6,-4.59,4.59
    for seg in [S(X0,Y1,X1,Y1),S(X1,Y1,X1,Y0),S(X1,Y0,X0,Y0),S(X0,Y0,X0,Y1)]:
        B.wall(seg[0],seg[1],0.62,"trim",0,0.05)          # poured concrete foundation
        B.wall(seg[0],seg[1],EAVE,"wall",0.62,0)          # cast concrete block
        B.strip(seg[0],seg[1],1.18,1.42,"trim",0.09)      # belt course
        B.strip(seg[0],seg[1],EAVE-0.30,EAVE,"trim",0.12) # plain frieze
    # quoins at main corners (stacked trim blocks)
    for seg,t in [(S(X1,Y1,X1,Y0),0.035),(S(X1,Y1,X1,Y0),0.965),
                  (S(X0,Y1,X1,Y1),0.03),(S(X0,Y0,X1,Y0),0.97)]:
        for k in range(5):
            B.rect(seg[0],seg[1],t,0.55,0.75+k*0.68,1.25+k*0.68,mat="trim",trim=False,mullions=0)
    # roofs: front gable ridge E-W over porch+front, hip behind, rear porch gable
    B.gable(-0.6,8.07,Y0,Y1,EAVE,RIDGE,axis="x",over=0.42,gable_mat="trim")
    B.hip(-6.2,0.6,Y0,Y1,EAVE,6.85,2.4,over=0.42)
    B.gable(-8.07,-5.9,-3.5,3.5,3.55,5.55,axis="x",over=0.35,gable_mat="trim")
    # raking cornice suggestion on front gable: trim strips along slopes
    front=S(8.28,Y1,8.28,Y0)
    # front gable: fanlight + paired casements (on gable triangle plane x~7.65+over)
    gf=S(8.14,Y1,8.14,Y0)
    B.arch(gf[0],gf[1],0.5,1.15,5.85,7.15)
    B.rect(gf[0],gf[1],0.42,0.62,4.65,5.75,mullions=1)
    B.rect(gf[0],gf[1],0.58,0.62,4.65,5.75,mullions=1)
    # porch: floor, latticed apron, Doric columns, architrave beam
    B.box("trim",5.6,8.07,Y0,Y1,0.55,0.78)
    for seg in [S(8.07,Y1,8.07,Y0),S(5.6,Y1,8.07,Y1),S(8.07,Y0,5.6,Y0)]:
        B.wall(seg[0],seg[1],0.55,"roof",0,0.02)          # lattice apron
    for y in (-4.25,-1.45,1.45,4.25):
        B.column(7.78,y,0.78,3.95,r=0.17,mat="trim")
    for seg in [S(7.95,Y1,7.95,Y0),S(5.6,Y1,7.95,Y1),S(7.95,Y0,5.6,Y0)]:
        B.strip(seg[0],seg[1],3.95,EAVE,"trim",0.10)      # architrave
    # front wall behind porch: off-center door (S of centre), flanking fixed windows
    fw=S(X1,Y1,X1,Y0)
    def aty(y): return (Y1-y)/(Y1-Y0)
    B.door(fw[0],fw[1],aty(-0.9),w=1.1,h0=0.78,h1=3.05,transom=False)
    B.disc(fw[0],fw[1],aty(-0.9),0.55,2.35,"trim",0.10)   # elliptical door light (disc approx)
    for y in (2.7,-3.4):
        B.rect(fw[0],fw[1],aty(y),1.65,1.15,3.25,mullions=1)
        B.rect(fw[0],fw[1],aty(y),1.65,2.85,3.25,mat="accent",trim=False,mullions=3)  # diamond band
    B.steps(*S(8.07,Y1,8.07,Y0),aty(-0.9),w=1.9,top=0.78,n=4)
    # side windows 2/2 + dormers
    north=S(X0,Y1,X1,Y1); south=S(X1,Y0,X0,Y0)
    for x in (-4.6,-1.6,1.6,4.2):
        B.rect(north[0],north[1],(x-X0)/(X1-X0),1.0,1.55,3.35,mullions=1)
    for x in (-4.6,-0.6,3.4):
        B.rect(south[0],south[1],(X1-x)/(X1-X0),1.0,1.55,3.35,mullions=1)
    def dormer(side,xc,nwin):
        # pedimented gable dormer projecting from roof slope; side=+1 north,-1 south
        y_face=side*(4.59+0.78); y_back=side*2.2; w=3.1 if nwin==3 else 2.6
        # cheeks + front
        for xx in (xc-w/2,xc+w/2):
            seg=S(xx,y_back,xx,y_face); B.wall(seg[0],seg[1],5.15,"trim",3.6,0)
        seg=S(xc-w/2,y_face,xc+w/2,y_face) if side>0 else S(xc+w/2,y_face,xc-w/2,y_face)
        B.wall(seg[0],seg[1],5.15,"trim",3.6,0)
        # gable roof ridge N-S
        B.gable(xc-w/2,xc+w/2,min(y_back,y_face),max(y_back,y_face),5.15,6.75,axis="y",over=0.28,gable_mat="trim")
        if nwin==3:
            for t in (0.22,0.5,0.78): B.rect(seg[0],seg[1],t,0.68,3.95,5.0,mullions=1)
        else:
            B.rect(seg[0],seg[1],0.5,0.85,3.95,5.0,mullions=1)
    dormer(+1,-1.2,3)   # north dormer, 3 windows (text)
    dormer(-1,0.9,1)    # south dormer, 1 window (text; photo p.1 big cross gable)
    # rear enclosed back porch (clapboard)
    for seg in [S(-8.07,3.5,-8.07,-3.5),S(-8.07,3.5,-6.2,3.5),S(-6.2,-3.5,-8.07,-3.5)]:
        B.wall(seg[0],seg[1],0.55,"accent",0,0.02)
        B.wall(seg[0],seg[1],3.55,"trim",0.55,0)
    rear=S(-8.07,3.5,-8.07,-3.5)
    B.door(rear[0],rear[1],0.5,w=1.05,h0=0.55,h1=2.8,transom=False)
    B.rect(rear[0],rear[1],0.5,0.62,1.55,2.65,mullions=2)  # 15-light door window
    for t in (0.18,0.82): B.rect(rear[0],rear[1],t,1.05,1.35,2.95,mullions=1)  # 6/6
    B.rect(rear[0],rear[1],0.5,0.7,4.35,5.05,mat="accent",mullions=2)          # louvered vent
    B.steps(rear[0],rear[1],0.5,w=1.8,top=0.55,n=3)
    for seg in [S(-8.07,3.5,-6.2,3.5),S(-6.2,-3.5,-8.07,-3.5)]:
        B.rect(seg[0],seg[1],0.5,1.0,1.35,2.95,mullions=1)
    # covered basement entry, north side near rear (recent addition)
    B.box("trim",-5.4,-3.9,4.59,5.55,0,1.15)
    B.gable(-5.4,-3.9,4.5,5.65,1.95,2.65,axis="y",over=0.18,gable_mat="trim")
    for xx in (-5.25,-4.05): B.column(xx,5.45,0,1.95,r=0.07,mat="trim",square=True)
    # chimney near ridge
    B.chimney(2.6,0,5.6,8.8,w=0.72,mat="wall")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Bellows House",GERS,B,
      [0.77,0.73,0.66,1],[0.36,0.34,0.33,1],[0.19,0.25,0.30,1],EAVE,8.8,
      "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Cast concrete block 1.5-story, front gable over full-width Doric porch (E), ridge 8.15m eave 4.25m chimney 8.8m by photo proportion (Overture ML 6.09m roof-mean, flagged); N dormer 3 windows, S dormer 1, rear clapboard porch. No generator, no photo textures.",
      texture="ashlar")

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
        _repo / "models/montana/by-gers/b1149cde-d292-496b-9f6b-4ea2d891fb2e/model.gltf",
        _here.parent / "models-by-gers/b1149cde-d292-496b-9f6b-4ea2d891fb2e.gltf",
        _repo / "public/models/montana/96000120.gltf",
        _here / "model.gltf",
        _here / "96000120.gltf",
        _here / "b1149cde-d292-496b-9f6b-4ea2d891fb2e.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 96000120 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 96000120 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
