#!/usr/bin/env python3
"""MANUAL bespoke: Missoula Mercantile Warehouse (04000266), 1893-1912.
Read S7 + Photos pp.1,3,5,7,9,11,13,15,17,19.
Evidence: three commercial storefront sections built west->east 1893/1902/1912,
each one-story with full basement; Front St (north) a full story above alley
(south), basement access from rear. North facade white stucco (1948-49) except
three center pilasters dark red; six tin-capped pilasters street level to ~1ft
above parapet; parapet tin-capped, steps down west(oldest,taller)->east.
West section 2 bays: 12ft-square recessed stained vertical-wood sign panel
(no lettering modeled), bulletin board, 1-light door+transom, large picture
window. Center 2 bays: narrow 10ft aluminum windows (former doors), 10ft-square
opening door+picture windows+4-light transom, 10x6ft window w/ center panel.
East 1 bay symmetrical: centered wide 4-panel carriage door, sidelights/
transoms, flanking 6/6 double-hung, concrete sills. East elevation blank
common-bond brick, partly white-painted. West elevation massive stone wall
(remnant Stone Warehouse) on brick, buttress at south end, bricked arched
window, door 3/4 back w/ wood stair, stepped roofline, 4 corbelled chimneys,
bricked mill-race arch at ground level. Rear (south) exposed Missoula brick,
section party walls ~2ft above roofline, arched openings center/east, flat-
arch west, paired 6/6, 2 garage doors, carriage door east, metal doors, metal
stair to upper middle door (block-filled, arched header).
FOOTPRINT: Overture/OSM pentagon u -18.7..18.1 (36.8m front), v -19.7..19.2
(38.9m deep), NE corner cut at east side. Model follows polygon extents;
east wall stepped in at rear third per polygon notch.
Heights: Overture 8.42m = alley-to-parapet west section. Grade falls north->
south one story; model base = alley level, north storefronts sit on 2.4m
plinth with steps (labeled inference), parapets 8.4/7.9/7.4m W->E stepping.
Local: u west->east along Front St, v south(alley)->north(front).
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
 {'gersId':'a46df713-1d5e-4d3d-883f-d6f88829dab4','version':2,
  'outline':[[-113.9931333,46.8695424],[-113.9932893,46.8692199],[-113.9928403,46.8691195],[-113.9927923,46.8692257],[-113.9926893,46.869455],[-113.9931333,46.8695424]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "04000266", "a46df713-1d5e-4d3d-883f-d6f88829dab4"
EU=(0.96,-0.27); EV=(0.27,0.96)
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def vol(B,u0,u1,v0,v1):
    b=Builder([T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]); b.g=B.g
    return b,{"N":(T(u0,v1),T(u1,v1)),"S":(T(u1,v0),T(u0,v0)),
              "E":(T(u1,v1),T(u1,v0)),"W":(T(u0,v0),T(u0,v1))}

def build():
    pts,_=footprint(GERS); B=Builder(pts)
    U0,U1,V0,V1=-18.4,17.9,-19.2,18.9
    secs=[(-18.4,-6.2,8.42),(-6.2,5.9,7.92),(5.9,17.9,7.42)]  # W,C,E parapets
    # main mass per section (brick; north stucco overlaid below)
    for (u0,u1,par) in secs:
        s,sf=vol(B,u0,u1,V0,V1)
        for seg in sf.values():
            s.wall(seg[0],seg[1],par-0.35,"wall",0,0)
        # flat asphalt roof behind parapet
        B.g.quad("roof",P(T(u0,V0),par-0.42),P(T(u1,V0),par-0.42),
                 P(T(u1,V1),par-0.42),P(T(u0,V1),par-0.42),u=6,v=6,normal=[0,1,0])
        # tin parapet cap strips N+S
        for f in ("N","S"):
            seg=sf[f]; s.strip(seg[0],seg[1],par-0.35,par,"wall",0.10)
            s.strip(seg[0],seg[1],par-0.08,par,"accent",0.16)
    # party walls above roofline at section joints (rear evidence, run full depth)
    for u in (-6.2,5.9):
        p,pf=vol(B,u-0.22,u+0.22,V0,V1)
        for seg in pf.values(): p.wall(seg[0],seg[1],8.55,"wall",7.3,0)
    # ---- north (Front St) facade: white stucco overlay + plinth ----
    n,nf=vol(B,U0,U1,V0,V1)
    seg=nf["N"]
    for (u0,u1,par) in secs:  # stucco field, stepped tops, behind window planes
        ss=(T(u0,V1),T(u1,V1)); n.strip(ss[0],ss[1],2.4,par-0.35,"trim",0.03)
    n.strip(seg[0],seg[1],0,2.4,"wall",0.04)             # plinth below street level
    n.strip(seg[0],seg[1],2.28,2.48,"accent",0.16)
    def nt(u): return (u-U0)/(U1-U0)
    # six tin-capped pilasters; three center dark (accent), outer stucco (trim)
    for i,u in enumerate((-18.1,-12.3,-6.2,-0.1,5.9,11.9)):
        par=8.42 if u<-6.2 else (7.92 if u<5.9 else 7.42)
        mat="accent" if i in (2,3,4) else "trim"
        n.rect(seg[0],seg[1],nt(u),0.85,2.4,par+0.30,mat=mat,trim=False,mullions=0)
        n.rect(seg[0],seg[1],nt(u),1.0,par+0.30,par+0.42,mat="accent",trim=False,mullions=0)
    n.rect(seg[0],seg[1],nt(17.6),0.85,2.4,7.72,mat="trim",trim=False,mullions=0)
    # west section: sign recess (dark wood panel, NO lettering), door, picture window
    n.rect(seg[0],seg[1],nt(-15.6),3.6,3.6,7.15,mat="accent",trim=False,mullions=0)
    n.rect(seg[0],seg[1],nt(-15.6),3.0,3.75,4.9,mat="trim",trim=False,mullions=2)  # bulletin board
    n.door(seg[0],seg[1],nt(-13.2),w=1.05,h0=2.4,h1=5.1,transom=True)
    n.steps(seg[0],seg[1],nt(-13.2),w=1.7,top=2.4,n=5)
    n.rect(seg[0],seg[1],nt(-9.2),4.4,3.1,6.3,mullions=2)
    # center section
    n.rect(seg[0],seg[1],nt(-4.6),1.12,2.9,6.0,mullions=0)          # narrow tall window
    n.rect(seg[0],seg[1],nt(-1.6),3.05,3.0,6.05,mullions=2)         # 10ft opening glazing
    n.door(seg[0],seg[1],nt(-0.6),w=1.1,h0=2.4,h1=5.2,transom=False)
    n.steps(seg[0],seg[1],nt(-0.6),w=1.7,top=2.4,n=5)
    n.rect(seg[0],seg[1],nt(-1.6),3.05,6.15,6.75,mullions=3)        # 4-light transom
    n.rect(seg[0],seg[1],nt(2.6),3.05,3.6,5.45,mullions=1)          # 10x6 window
    n.rect(seg[0],seg[1],nt(2.6),0.9,3.6,5.45,mat="trim",trim=False,mullions=0)
    n.rect(seg[0],seg[1],nt(4.9),1.12,2.9,6.0,mullions=0)
    # east section: carriage door + sidelights + 6/6 windows
    for u in (8.3,15.4):
        n.rect(seg[0],seg[1],nt(u),1.15,3.55,6.15,mullions=1)
        n.rect(seg[0],seg[1],nt(u),1.45,3.38,3.55,mat="trim",trim=False,mullions=0)
    n.door(seg[0],seg[1],nt(11.85),w=2.15,h0=2.4,h1=5.55,double=True,transom=True)
    for du in (-1.45,1.45):
        n.rect(seg[0],seg[1],nt(11.85+du),0.5,2.7,5.55,mullions=0)
    n.steps(seg[0],seg[1],nt(11.85),w=2.8,top=2.4,n=5)
    # ---- west stone wall overlay + buttress + arches + door/stair ----
    w,wf=vol(B,U0,U1,V0,V1); seg=wf["W"]
    w.strip(seg[0],seg[1],0,7.9,"trim",0.03)              # stone field (light grey)
    # stepped top following roofline: overlay brick steps at rear
    for i,(v0,v1,h) in enumerate(((-19.2,-10,6.4),(-10,-1,7.15),(-1,9,7.9))):
        ss=(T(U0,v0),T(U0,v1)); w.wall(ss[0],ss[1],8.42,"wall",h,0.16)
    # bricked arched window 1/4 back from facade (v~9.5), mill-race arch low (v~-6)
    w.arch(seg[0],seg[1],(9.5-V0)/(V1-V0),1.25,4.6,6.7,mat="wall")
    w.arch(seg[0],seg[1],(-6.0-V0)/(V1-V0),2.6,0.0,2.5,mat="accent")
    w.door(seg[0],seg[1],(-9.5-V0)/(V1-V0),w=1.05,h0=2.6,h1=5.0,transom=False)
    w.steps(seg[0],seg[1],(-9.5-V0)/(V1-V0),w=1.6,top=2.6,n=6)
    # south-end stone buttress (tapered approx by stacked boxes)
    for i,(dep,h) in enumerate(((1.15,2.2),(0.85,4.2),(0.55,6.1))):
        p,pf=vol(B,U0-dep,U0,-19.2,-18.2)
        for s2 in pf.values(): p.wall(s2[0],s2[1],h,"trim",0,0)
    # four corbelled chimneys along west roof edge
    for v in (-14,-6,2,10):
        c=T(U0+0.7,v); yaw=math.atan2(-EU[1],EU[0])
        B.g.box("wall",[c[0],8.55,-c[1]],[0.85,1.5,0.85],yaw=yaw)
        B.g.box("accent",[c[0],9.34,-c[1]],[1.0,0.14,1.0],yaw=yaw)
    # ---- east blank brick wall, partly white-painted ----
    e,ef=vol(B,U0,U1,V0,V1); seg=ef["E"]
    e.strip(seg[0],seg[1],0,7.35,"wall",0.02)
    e.rect(seg[0],seg[1],0.42,9.0,0.4,6.9,mat="trim",trim=False,mullions=0)  # painted patch
    # ---- rear (south) brick elevation ----
    r,rf=vol(B,U0,U1,V0,V1); seg=rf["S"]
    def rt(u): return (U1-u)/(U1-U0)
    # west section flat-arch windows + garage + metal door
    for u in (-16,-13.5,-8.5):
        r.rect(seg[0],seg[1],rt(u),1.25,3.9,6.5,mullions=1)
    r.rect(seg[0],seg[1],rt(-10.8),3.1,0.15,3.3,mat="trim",mullions=1)   # garage door
    r.door(seg[0],seg[1],rt(-17.2),w=1.0,h0=0.15,h1=2.5,transom=False)
    # center/east arched paired 6/6
    for u in (-4.2,-2.4,1.8,3.6,8.2,10.0,13.8,15.6):
        r.arch(seg[0],seg[1],rt(u),1.1,3.9,6.45)
    r.rect(seg[0],seg[1],rt(-0.4),3.1,0.15,3.3,mat="trim",mullions=1)    # garage
    r.door(seg[0],seg[1],rt(11.85),w=2.3,h0=0.15,h1=3.6,double=True,transom=False)  # carriage
    # block-filled upper door w/ arched header + metal stair (center)
    r.arch(seg[0],seg[1],rt(5.0),1.15,3.4,6.0,mat="trim")
    r.steps(seg[0],seg[1],rt(5.0),w=1.3,top=3.4,n=8)
    for u in (-15,-3,9,16):  # basement windows
        r.rect(seg[0],seg[1],rt(u),1.0,1.0,2.1,mullions=1)
    return B

if __name__=="__main__":
    B=build()
    write_model(REF,"Missoula Mercantile Warehouse",GERS,B,
        [0.58,0.34,0.24,1],[0.30,0.29,0.28,1],[0.20,0.16,0.15,1],8.42,9.4,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15,17,19 viewed. Three sections parapets stepping 8.42/7.92/7.42m W->E (Overture 8.42 alley-to-parapet), white stucco Front St facade, six tin-capped pilasters (center dark red), sign recess no lettering, carriage door east, stone west wall+buttress+mill-race arch+chimneys, brick rear w/ arched windows/garages. Base=alley level, north plinth 2.4m for grade change (labeled). No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/a46df713-1d5e-4d3d-883f-d6f88829dab4/model.gltf",
        _here.parent / "models-by-gers/a46df713-1d5e-4d3d-883f-d6f88829dab4.gltf",
        _repo / "public/models/montana/04000266.gltf",
        _here / "model.gltf",
        _here / "04000266.gltf",
        _here / "a46df713-1d5e-4d3d-883f-d6f88829dab4.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 04000266 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 04000266 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
