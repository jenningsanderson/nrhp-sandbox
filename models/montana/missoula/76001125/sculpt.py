#!/usr/bin/env python3
"""MANUAL bespoke: Missoula County Courthouse (76001125), 1908-10, A.J. Gibson.
Read S7 + Photos p.1 south (main) facade looking northwest, p.3 new 1966
addition + connection looking west-northwest (addition NOT modeled).
Evidence: neoclassical native sandstone, two stories on elevated basement,
heavily rusticated base/piers 3ft thick, south portico pediment on paired
giant-order Ionic columns flanking main entry, granite steps, other facades
slightly projecting pediments on rusticated piers + single columns, E/W
concrete balconies with iron grills at main floor over basement doors,
circular window in each of four tympana, galvanized-iron cornice/pediment
frames, slate hip roof + pediments, central internal dome crowned by clock
tower clocks four sides, concrete dome w/ galvanized panels, small lantern,
arched plate-glass window over entry pediment w/ S-scroll keystone, north
entry similar not identical.
Footprint fits historic block: local u (ESE, -24deg) -19..19, v (NNE)
-14.6..14.8, S portico protrusion u-7..7.4 v-16.7, N protrusion v16.2.
1966 north addition is outside footprint (photo p.3) -- not modeled.
Cornice 11.2m, hip ridge 12.9, lantern top 19.6 by photo proportion
(basement+2 tall stories+giant order; Overture ML 8.45 rejected as low).
Plan x=east,y=north; local T(u,v). No generator, no photo textures.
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
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'5c0b0e80-1995-40a3-9f47-f2c8969a2c0c','version':2,
  'outline':[[-113.9959171,46.8731224],[-113.995777,46.8730801],[-113.9957144,46.8731767],[-113.9956987,46.873201],[-113.9956897,46.8732149],[-113.9956227,46.8733185],[-113.9957604,46.8733603],[-113.9957525,46.8733724],[-113.9959162,46.8734221],[-113.9959246,46.873409],[-113.9960798,46.8734561],[-113.9962037,46.8732652],[-113.996236,46.8732155],[-113.9960912,46.8731716],[-113.9961026,46.873154],[-113.9960475,46.8731373],[-113.9959623,46.8731116],[-113.9959303,46.8731019],[-113.9959171,46.8731224]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder
REF, GERS = "76001125", "5c0b0e80-1995-40a3-9f47-f2c8969a2c0c"
EAVE, TOTAL = 11.2, 20.25
A = math.radians(-24); EU=(math.cos(A),math.sin(A)); EV=(-math.sin(A),math.cos(A))
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    def seg(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
    def walls(u0,u1,v0,v1,h,mat="wall",h0=0.0):
        ref=T((u0+u1)/2,(v0+v1)/2)
        for a,b in [seg(u0,v0,u1,v0),seg(u1,v0,u1,v1),seg(u1,v1,u0,v1),seg(u0,v1,u0,v0)]:
            B.wall(a,b,h,mat,h0,0,ref)
    def box_uv(u0,u1,v0,v1,h0,h1,mat="wall"):
        c=T((u0+u1)/2,(v0+v1)/2); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[u1-u0,h1-h0,v1-v0],yaw=yaw)
    # main block + rusticated basement (trim strips = rustication courses)
    walls(-19,19,-14.6,14.8,EAVE)
    faces={"S":seg(-19,-14.6,19,-14.6),"E":seg(19,-14.6,19,14.8),
           "N":seg(19,14.8,-19,14.8),"W":seg(-19,14.8,-19,-14.6)}
    for f in faces.values():
        B.strip(f[0],f[1],0,2.7,"trim",0.14,ref=T(0,0))
        for h in (0.7,1.4,2.1): B.strip(f[0],f[1],h,h+0.12,"wall",0.2,ref=T(0,0))
        B.strip(f[0],f[1],2.7,3.05,"trim",0.22,ref=T(0,0))       # water table
        B.strip(f[0],f[1],6.55,6.85,"trim",0.16,ref=T(0,0))      # floor band
        B.strip(f[0],f[1],10.35,10.7,"trim",0.24,ref=T(0,0))     # frieze
        B.strip(f[0],f[1],10.7,EAVE,"trim",0.42,ref=T(0,0))      # cornice
        B.dentils(f[0],f[1],10.02,ref=T(0,0),spacing=0.55)
    # corner piers rusticated (photo p.1/p.3 quoined corners)
    for u,v in [(-18.4,-14),(18.4,-14),(18.4,14.2),(-18.4,14.2)]:
        box_uv(u-0.8,u+0.8,v-0.8,v+0.8,0,10.35,"trim")
    # slate hip roof behind cornice
    eave,top=11.05,12.35
    corners=[T(-17.8,-13.4),T(17.8,-13.4),T(17.8,13.6),T(-17.8,13.6)]
    ridge=[T(-9,0.1),T(9,0.1)]
    g.quad("roof",P(corners[0],eave),P(corners[1],eave),P(ridge[1],top),P(ridge[0],top),u=8,v=2)
    g.quad("roof",P(corners[2],eave),P(corners[3],eave),P(ridge[0],top),P(ridge[1],top),u=8,v=2)
    g.triangle("roof",P(corners[1],eave),P(corners[2],eave),P(ridge[1],top))
    g.triangle("roof",P(corners[3],eave),P(corners[0],eave),P(ridge[0],top))
    # pediment helper: triangular prism face + slate cap slopes + oculus
    def pediment(face,cu,cv,half_w,base,apex,out_v=None,out_u=None):
        # face S/N: pediment in u-h plane at v=cv; E/W: in v-h plane at u=cu
        if face in "SN":
            a,b,c=T(cu-half_w,cv),T(cu+half_w,cv),T(cu,cv)
            g.triangle("wall",P(a,base),P(b,base),P(c,apex))
            d=1.6 if face=="S" else -1.6
            a2,b2,c2=T(cu-half_w,cv+d),T(cu+half_w,cv+d),T(cu,cv+d)
            g.quad("roof",P(a,base),P(c,apex),P(c2,apex),P(a2,base),u=3,v=1)
            g.quad("roof",P(c,apex),P(b,base),P(b2,base),P(c2,apex),u=3,v=1)
            f=seg(cu-half_w,cv,cu+half_w,cv)
            B.disc(f[0],f[1],0.5,1.15,base+(apex-base)*0.38,"accent",off=0.1,ref=T(0,0))
            B.disc(f[0],f[1],0.5,1.45,base+(apex-base)*0.38,"trim",off=0.06,ref=T(0,0))
        else:
            a,b,c=T(cu,cv-half_w),T(cu,cv+half_w),T(cu,cv)
            g.triangle("wall",P(a,base),P(b,base),P(c,apex))
            d=-1.6 if face=="E" else 1.6
            a2,b2,c2=T(cu+d,cv-half_w),T(cu+d,cv+half_w),T(cu+d,cv)
            g.quad("roof",P(a,base),P(c,apex),P(c2,apex),P(a2,base),u=3,v=1)
            g.quad("roof",P(c,apex),P(b,base),P(b2,base),P(c2,apex),u=3,v=1)
            f=seg(cu,cv-half_w,cu,cv+half_w)
            B.disc(f[0],f[1],0.5,1.15,base+(apex-base)*0.38,"accent",off=0.1,ref=T(0,0))
            B.disc(f[0],f[1],0.5,1.45,base+(apex-base)*0.38,"trim",off=0.06,ref=T(0,0))
    # SOUTH portico: podium, paired giant Ionic columns, pediment
    box_uv(-7,7.4,-16.7,-14.4,0,2.7,"trim")
    for u in (-6.2,-4.9,5.3,6.6):  # paired columns flanking entry (photo)
        c=T(u,-16.1); B.column(c,0.42,2.7,10.35,"trim",seg=14)
        box_uv(u-0.55,u+0.55,-16.65,-15.55,2.7,3.15,"wall")
    box_uv(-7.2,7.6,-16.9,-14.4,10.35,11.2,"trim")  # entablature
    pediment("S",0.2,-16.85,7.4,11.2,13.6)
    # entry: arched plate glass over door pediment, granite steps
    sf=faces["S"]
    B.arch(sf[0],sf[1],0.505,3.4,5.6,9.9)
    B.door(sf[0],sf[1],0.505,w=2.4,h0=2.7,h1=5.3)
    g.triangle("trim",P(T(-1.8,-14.75),5.45),P(T(2.2,-14.75),5.45),P(T(0.2,-14.75),6.15))
    for i in range(4):
        box_uv(-2.6,3.0,-18.3+i*0.42,-17.9+i*0.42,0,0.68*(i+1),"trim")
    # NORTH projecting pediment + entry (similar, not identical: no portico)
    box_uv(-6,6.4,14.8,16.2,0,10.35,"wall")
    pediment("N",0.2,16.2,6.2,11.0,13.0)
    nf=seg(19,14.8,-19,14.8)
    B.arch(seg(-6,16.2,6.4,16.2)[0],seg(-6,16.2,6.4,16.2)[1],0.5,3.0,5.6,9.6,ref=T(0,0))
    B.door(seg(-6,16.2,6.4,16.2)[0],seg(-6,16.2,6.4,16.2)[1],0.5,w=2.2,h0=2.7,h1=5.3,ref=T(0,0))
    # E/W projecting pediments, piers + single columns, balconies
    for face,uu in (("E",19),("W",-19)):
        sgn=1 if face=="E" else -1
        box_uv(min(uu,uu+sgn*0.9),max(uu,uu+sgn*0.9),-4.2,4.4,0,10.35,"wall")
        pediment(face,uu+sgn*0.9,0.1,4.3,11.0,12.9)
        for v in (-3.6,3.8):
            c=T(uu+sgn*1.15,v); B.column(c,0.36,2.7,10.35,"trim",seg=12)
        # balcony slab + iron grill rails at main floor, basement door below
        box_uv(min(uu,uu+sgn*1.7),max(uu,uu+sgn*1.7),-3.2,3.4,6.35,6.6,"trim")
        f=seg(uu+sgn*1.7,-3.2,uu+sgn*1.7,3.4)
        B.strip(f[0],f[1],7.35,7.5,"accent",0.0,ref=T(0,0))
        for i in range(13):
            c=T(uu+sgn*1.7,-3.0+i*0.52); B.column(c,0.03,6.6,7.4,"accent",seg=6)
        pf=seg(uu+sgn*0.9,-4.2,uu+sgn*0.9,4.4)
        B.door(pf[0],pf[1],0.5,w=1.6,h0=0.15,h1=2.45,ref=T(0,0))
        B.arch(pf[0],pf[1],0.5,2.4,3.4,6.2,ref=T(0,0))
        B.window(pf[0],pf[1],0.5,2.0,7.15,10.0,mullions=1,ref=T(0,0))
    # windows: S/N wings 3 bays each side, paired tall; E/W 3 double bays
    for face in ("S","N"):
        f=faces[face]
        for u in (-16,-12.5,-9,9.4,12.9,16.4):
            t=(u+19)/38 if face=="S" else (19-u)/38
            B.window(f[0],f[1],t,1.5,7.15,10.0,mullions=1,ref=T(0,0))
            B.window(f[0],f[1],t,1.5,3.55,6.35,mullions=1,ref=T(0,0))
            B.window(f[0],f[1],t,1.3,0.65,2.35,mullions=1,ref=T(0,0))
    for face in ("E","W"):
        f=faces[face]
        for v in (-10.5,-7.8,7.9,10.6):
            t=(v+14.6)/29.4 if face=="E" else (14.8-v)/29.4
            B.window(f[0],f[1],t,1.5,7.15,10.0,mullions=1,ref=T(0,0))
            B.window(f[0],f[1],t,1.5,3.55,6.35,mullions=1,ref=T(0,0))
            B.window(f[0],f[1],t,1.3,0.65,2.35,mullions=1,ref=T(0,0))
    # CLOCK TOWER center: square stage, arched bell openings, clocks, dome, lantern
    box_uv(-3.4,3.4,-3.3,3.5,11.4,12.3,"trim")          # tower base plinth
    walls(-3.0,3.0,-2.9,3.1,16.1,"wall",h0=12.3)
    for f in [seg(-3,-2.9,3,-2.9),seg(3,-2.9,3,3.1),seg(3,3.1,-3,3.1),seg(-3,3.1,-3,-2.9)]:
        B.arch(f[0],f[1],0.5,1.5,12.8,14.7,ref=T(0,0))   # bell opening
        B.disc(f[0],f[1],0.5,1.9,15.45,"accent",off=0.09,ref=T(0,0))   # clock rim
        B.disc(f[0],f[1],0.5,1.6,15.45,"trim",off=0.12,ref=T(0,0))   # light clock face (photo)
        B.rect(f[0],f[1],0.5,0.09,15.45,16.05,"accent",off=0.15,ref=T(0,0))  # hand
        B.strip(f[0],f[1],16.1,16.45,"trim",0.3,ref=T(0,0))
    for u,v in [(-3,-2.9),(3,-2.9),(3,3.1),(-3,3.1)]:
        box_uv(u-0.45,u+0.45,v-0.45,v+0.45,12.3,16.45,"trim")
    c=T(0,0.1)
    g.sphere("roof",[c[0],16.9,-c[1]],2.95,y_scale=0.82,segments=20,rings=10)
    B.column(c,0.58,18.9,19.6,"trim",seg=12)           # lantern
    g.cone("roof",[c[0],19.55,-c[1]],0.9,0.8,segments=12)
    B.column(c,0.05,19.9,20.25,"accent",seg=6)           # finial (total ~20.25 incl)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Missoula County Courthouse",GERS,B,
      [0.78,0.70,0.58,1],[0.30,0.32,0.36,1],[0.15,0.18,0.22,1],EAVE,20.25,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Neoclassical sandstone, elevated rusticated basement, S portico paired giant Ionic columns + pediment/oculus, projecting pediments all facades, E/W balconies, slate hip, central clock tower clocks 4 sides + dome + lantern. Cornice 11.2 total 20.25 by photo proportion (Overture ML 8.45 low, flagged). 1966 N addition outside footprint, not modeled. No generator/textures.",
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
        _repo / "models/montana/by-gers/5c0b0e80-1995-40a3-9f47-f2c8969a2c0c/model.gltf",
        _here.parent / "models-by-gers/5c0b0e80-1995-40a3-9f47-f2c8969a2c0c.gltf",
        _repo / "public/models/montana/76001125.gltf",
        _here / "model.gltf",
        _here / "76001125.gltf",
        _here / "5c0b0e80-1995-40a3-9f47-f2c8969a2c0c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 76001125 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 76001125 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
