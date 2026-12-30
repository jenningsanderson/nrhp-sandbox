# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _or4_helpers import *
import footprints
FOOTPRINTS=[
 {'gersId':'295179c5-f571-4b44-96bc-889dd258596e','version':1,
  'outline':[[-122.7045673,45.5366141],[-122.7043776,45.536617],[-122.7043818,45.5367496],[-122.7047762,45.5367434],[-122.7047584,45.5361823],[-122.7041671,45.5361915],[-122.7041716,45.5363319],[-122.7045452,45.5363261],[-122.7045467,45.5363733],[-122.7041792,45.5363791],[-122.704181,45.5364458],[-122.7041464,45.5364466],[-122.7041457,45.5363822],[-122.7040643,45.5363833],[-122.704061,45.5364738],[-122.7043773,45.5364699],[-122.7043802,45.5365652],[-122.7045657,45.5365623],[-122.7045673,45.5366141]]},
]
footprints.use(FOOTPRINTS, name='Fairmount Hotel')
REF="00000448"; AZ=300  # indep: west main elevation as photo (was courtyard view)
# Evidence: Fairmount Hotel, 2-story wood frame vernacular Colonial Revival,
# E-shaped footprint (primary N-S wing + 3 east wings, 2 courtyards), flat
# roof simple cornice, stucco 1st / wood shingles 2nd, wood quoins at 2nd-
# floor corners + porticos, 1st-floor porch within main roofline ~6ft deep
# circling N/W/S w/ square posts, 2nd story projects over 1st on N/W/S,
# symmetrical west front on NW 26th w/ slightly projecting portico, pyramidal
# skylights, concrete foundation exposed north. Photos: long west elevation,
# continuous porch, regular upper windows, quoin corners.
b=B(REF,wall=(0.72,0.66,0.55),roof=(0.35,0.33,0.30),trim=(0.90,0.87,0.78),accent=(0.42,0.36,0.30))
b.colors["shingle"]=(0.55,0.50,0.44)
cx,cy=b.cx,b.cy; orig=list(b.pts)
b.walls(3.1,mat="wall")                    # pebbled stucco 1st
b.walls(6.3,3.1,mat="shingle")             # wood shingles 2nd
band(b,6.3,6.75,"trim",0.22)               # simple cornice
# indep: flat_roof fan roofed over courtyards; slab each E wing instead
for _dx,_dy,_sx,_sy in [(-23.5,0,18,62),(-9,24,15,16),(0,-22,31,16),(4,-4.5,39,10),(10,6,25,9)]:
 slab(b,cx+_dx,cy+_dy,_sx,_sy,6.85)
# upper windows: west long front e3, north e2, south e4, east wings e6/e8/e14
panels(b,3,16,3.9,5.7,w=0.95); panels(b,2,8,3.9,5.7,w=0.95); panels(b,4,10,3.9,5.7,w=0.95)
panels(b,6,7,3.9,5.7,w=0.95); panels(b,8,7,3.9,5.7,w=0.95); panels(b,14,6,3.9,5.7,w=0.95)
# ground doors/windows behind porch
panels(b,3,14,0.5,2.7,w=1.0,door_at=7); panels(b,2,7,0.5,2.7,w=1.0); panels(b,4,9,0.5,2.7,w=1.0,door_at=4)
# continuous porch W/N/S: slab roof at 3.1 on square posts, deck
def porch_run(x0,y0,x1,y1,nx,ny):
 L=math.hypot(x1-x0,y1-y0); n=int(L//3.2)
 b.box("roof",(x0+x1)/2+nx*0.9,(y0+y1)/2+ny*0.9,3.0,3.25,abs(x1-x0)+1.9 if abs(x1-x0)>abs(y1-y0) else 1.9,abs(y1-y0)+1.9 if abs(y1-y0)>=abs(x1-x0) else 1.9)
 for k in range(n+1):
  t=k/max(n,1); b.box("trim",x0+(x1-x0)*t+nx*1.7,y0+(y1-y0)*t+ny*1.7,0,3.0,0.24,0.24)
 b.box("accent",(x0+x1)/2+nx*0.9,(y0+y1)/2+ny*0.9,0,0.22,abs(x1-x0)+1.9 if abs(x1-x0)>abs(y1-y0) else 1.9,abs(y1-y0)+1.9 if abs(y1-y0)>=abs(x1-x0) else 1.9)
# footprint rel coords: west edge x~-32 rel, use actual pts
pts=orig
porch_run(pts[3][0],pts[3][1],pts[4][0],pts[4][1],-1,0)   # west
porch_run(pts[2][0],pts[2][1],pts[3][0],pts[3][1],0,1)    # north
porch_run(pts[4][0],pts[4][1],pts[5][0],pts[5][1],0,-1)   # south
# quoins at main corners (alternating accent blocks, 2nd floor)
for p in [pts[3],pts[4],pts[2],pts[5]]:
 for i in range(4): b.box("accent",p[0],p[1],3.3+i*0.75,3.85+i*0.75,0.85,0.85)
# projecting west portico centre + pyramidal skylights
mx=(pts[3][0]+pts[4][0])/2; my=(pts[3][1]+pts[4][1])/2
b.box("trim",mx-1.2,my,0,6.3,2.2,5.5); panel_at(b,mx-2.35,my,math.pi/2,0.1,2.9,w=1.6,mat="door")
for dx,dy in [(-18,18),(-18,-2),(-18,-22),(2,-18),(2,6)]:
 pyramid(b,cx+dx,cy+dy,2.0,2.0,6.85,7.7,mat="glass")  # indep: skylights smaller
finish(REF,AZ,b,6.3,8.1,
 ["Text: 2-story wood-frame E-plan, stucco 1st/shingle 2nd, flat roof+simple cornice, wood quoins, porch within roofline circling N/W/S ~6ft, projecting west portico, pyramidal skylights","Photos viewed: long west elevation, continuous porch on posts, regular upper sash, quoin corners, flat roof"],
 ["Courtyard elevations simplified; solarium porch enclosure not modelled (historic, removed)","Foundation slope to north simplified"],
 None)
