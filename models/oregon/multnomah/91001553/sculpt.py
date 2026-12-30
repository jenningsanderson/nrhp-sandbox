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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'f90ab17b-c0b0-42a3-8e50-b0d033a69587','version':1,
  'outline':[[-122.6867902,45.5202915],[-122.68673,45.520402],[-122.6870771,45.5204962],[-122.6872175,45.5202389],[-122.6871425,45.5202189],[-122.6871352,45.5202317],[-122.6868611,45.5201586],[-122.6868083,45.5202561],[-122.686972,45.520301],[-122.6869519,45.5203362],[-122.6867902,45.5202915]]},
]
footprints.use(FOOTPRINTS, name='Brown Apartments')
from _oregon_helpers import T
from _oregon_finish import finish
REF="91001553"; AZ=118
# Evidence: Text Sec.7 read + Photos viewed (north+east, east+south plain,
# north oriel, entrance detail). Brown Apartments 1915 American Renaissance,
# 4 stories + daylight basement, U footprint 95x95ft, courtyard east
# 15ft wide 50ft deep recessed entrance, dark reddish-brown brick cream
# cast stone/wood, oriel stacks 2nd-4th at wing corners tripartite with
# entablature/dentils bracketed cap, belt courses base 2nd + below cornice,
# paired windows keystones between oriels, 1st/basement rows 6 per wing,
# elliptical portal pilasters leaded transom, flat roof. Footprint rotated U.
b=B(REF, wall=(0.42,0.26,0.21), roof=(0.38,0.36,0.34), trim=(0.88,0.83,0.72),
    accent=(0.62,0.55,0.45))
b.colors.update({"glass":(0.32,0.40,0.44),"conc":(0.70,0.67,0.60)})
# u=ESE (east front +u), v=NNE; U: west block + north/south wings east
t=T(b,-3.5,2.5,-21)
TOP=16.4
def vol(cu,cv,su,sv):
    t.walls(cu,cv,su,sv,2.2,mat="conc")
    t.walls(cu,cv,su,sv,TOP,2.2,mat="wall")
    t.slab(cu,cv,su-0.6,sv-0.6,TOP+0.1,mat="roof")
vol(-7.5,0,13.5,28.5)                                  # west block
vol(6.8,10.6,15.5,7.3)                                 # north wing
vol(6.8,-10.6,15.5,7.3)                                # south wing
# belt courses + cornice on east/north faces of wings+block
for h0,h1 in [(5.15,5.5),(14.9,15.25),(15.7,16.45)]:
    for cv in (10.6,-10.6): t.box(14.65,cv,h0,h1,0.34,7.6,"trim")
    t.box(6.8,14.35,h0,h1,15.8,0.34,"trim")
    t.box(-14.35,0,h0,h1,0.34,28.8,"trim")
# oriel stacks at east wing corners (4), tripartite, caps
def oriel(cu,cv,nu,nv):
    for fl in range(3):
        h0=5.7+fl*3.35; h1=h0+2.55
        t.box(cu+nu*0.5,cv+nv*0.5,h0,h1,1.2 if nu else 3.2,3.2 if nu else 1.2,"trim")
        t.panel(cu+nu*1.12,cv+nv*1.12,nu,nv,h0+0.2,h1-0.2,w=2.4)
        t.box(cu+nu*0.55,cv+nv*0.55,h1,h1+0.32,1.35 if nu else 3.5,3.5 if nu else 1.35,"trim")
    t.slab(cu+nu*0.55,cv+nv*0.55,1.7 if nu else 3.9,3.9 if nu else 1.7,16.15,mat="trim",thick=0.3)
oriel(14.55,12.9,1,0); oriel(14.55,8.3,1,0)
oriel(14.55,-8.3,1,0); oriel(14.55,-12.9,1,0)
oriel(11.5,14.25,0,1); oriel(-1.0,14.25,0,1)
# east wing windows: 1st/basement rows, paired upper between oriels
for cv in (10.6,-10.6):
    for dv in (-2.4,0,2.4):
        t.panel(14.55,cv+dv,1,0,0.55,1.95,w=1.05)
        t.panel(14.55,cv+dv,1,0,2.75,4.85,w=1.05)
    for fl in range(3):
        h0=5.95+fl*3.35
        for dv in (-0.75,0.75):
            t.panel(14.55,cv+dv,1,0,h0,h0+2.2,w=0.95)
            t.box(14.72,cv+dv,h0+2.2,h0+2.5,0.16,0.4,"trim")
# north facade windows + courtyard inner windows
for fl in range(4):
    h0=2.75+fl*3.35; h1=h0+2.1
    if fl==0: h0,h1=2.75,4.85
    for u in (-11,-7,-3,3,7): t.panel(u,14.25,0,1,h0,h1,w=1.1)
    for u in (2,6,10):
        t.panel(u,6.95,0,-1,h0,h1,w=1.05); t.panel(u,-6.95,0,1,h0,h1,w=1.05)
    for v in (-11,-6,0,6,11): t.panel(-14.25,v,-1,0,h0,h1,w=1.05)
    for u in (-8,-3,3,8): t.panel(u,-14.25,0,-1,h0,h1,w=1.05)
# courtyard portal west end of court: elliptical arch, pilasters, steps
t.box(-0.65,0,2.2,7.6,0.55,4.4,"trim")
t.panel(-0.35,0,1,0,2.2,6.1,w=2.2,arch=True,mat="door")
t.panel(-0.32,0,1,0,6.15,6.95,w=2.2,arch=True)
for dv in (-2.0,2.0): t.box(-0.45,dv,2.2,7.6,0.5,0.6,"trim")
for k in range(4): t.slab(0.6+k*1.1,0,1.15,4.6,2.35-k*0.5,mat="conc")
t.slab(7.5,0,11.0,6.8,0.35,mat="conc")                # courtyard floor
finish(b,TOP,TOP+0.1,
 ["Text Sec.7: 1915 American Renaissance Brown Apartments 4st+daylight basement U 95x95ft east courtyard 15x50ft, dark brick cream cast stone, oriel stacks wing corners, belt courses/cornice, paired keystone windows, elliptical portal leaded transom",
  "Photos viewed: dark brick U block cream oriels/bands, plain south/west, arched entrance"],
 ["Volumes rooted in rotated U footprint (approx. wing widths); garland friezes simplified to entablature bands",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Top 16.4m 4 floors+daylight basement; Overture heightM 16.7")
