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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'d2aaf450-9db8-47e8-a16b-04160d622c78','version':1,
  'outline':[[-122.6845049,45.5202362],[-122.6843522,45.5205223],[-122.6846581,45.5206024],[-122.6847625,45.5206298],[-122.684792,45.5206375],[-122.6848008,45.5206209],[-122.6848389,45.5205495],[-122.6848482,45.5205322],[-122.6848189,45.5205245],[-122.6848431,45.5204792],[-122.6848723,45.5204245],[-122.6847679,45.5203971],[-122.6846902,45.5203767],[-122.6847333,45.520296],[-122.6847435,45.520277],[-122.6845151,45.5202172],[-122.6845049,45.5202362]]},
]
footprints.use(FOOTPRINTS, name='Terminal Sales Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL Terminal Sales: Neo-Gothic Art Deco concrete, setback massing central tower, projecting piers, vertical window strips, arched travertine entry, low SE block."""
b=B('91001555',wall=(0.78,0.72,0.64),roof=(0.45,0.42,0.38),trim=(0.9,0.86,0.78),accent=(0.6,0.52,0.44))
b.walls(11.0);band(b,10.6,11.15,'trim',off=0.16)
panels(b,0,8,0.4,4.6,2.0,doors=(3,));panels(b,0,8,6.2,9.8,1.5)
panels(b,1,6,0.4,4.6,2.0);panels(b,1,6,6.2,9.8,1.5)
panels(b,14,5,0.4,4.6,2.0);panels(b,14,5,6.2,9.8,1.5)
t=T(b,4.0,1.0,70);t.walls(0,0,36,17,32.5,0,'wall')
for s in range(7):
 t.row('-v',0,0,36,17,11,13.0+s*2.75,15.1+s*2.75,1.15)
 t.row('+v',0,0,36,17,11,13.0+s*2.75,15.1+s*2.75,1.15)
for s in range(7): t.row('+u',0,0,36,17,5,13.0+s*2.75,15.1+s*2.75,1.2)
t=T(b,4.0,1.0,70);t.walls(10.5,0,15,16.4,42.0,32.5,'wall')
for s in range(3):
 t.row('-v',10.5,0,15,16.4,5,33.6+s*2.8,35.7+s*2.8,1.15)
 t.row('+v',10.5,0,15,16.4,5,33.6+s*2.8,35.7+s*2.8,1.15)
t.slab(10.5,0,15.6,17.0,42.5,'trim')
panels(b,0,1,0.1,7.2,2.6,arch=True,doors=(0,),ts=[0.42])

# --- Independent review (separate reviewer agent, tranche 8): largest-discrepancy fix ---
def _ir_roof(h,mat='roof',pts=None):
 pts=[list(p) for p in (pts or b.pts)]
 def _cr(o,a,c): return (a[0]-o[0])*(c[1]-o[1])-(a[1]-o[1])*(c[0]-o[0])
 if sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))<0: pts=pts[::-1]
 idx=list(range(len(pts))); guard=0
 def _in(p,a,c,d):
  return _cr(a,c,p)>=-1e-9 and _cr(c,d,p)>=-1e-9 and _cr(d,a,p)>=-1e-9
 while len(idx)>3 and guard<5000:
  guard+=1; done=False
  for k in range(len(idx)):
   i0,i1,i2=idx[k-1],idx[k],idx[(k+1)%len(idx)]; a,c,d=pts[i0],pts[i1],pts[i2]
   if _cr(a,c,d)<=1e-9: continue
   if any(_in(pts[j],a,c,d) for j in idx if j not in (i0,i1,i2)): continue
   b.tri(mat,b.P(a,h),b.P(c,h),b.P(d,h)); idx.pop(k); done=True; break
  if not done: break
 if len(idx)==3:
  a,c,d=[pts[j] for j in idx]; b.tri(mat,b.P(a,h),b.P(c,h),b.P(d,h))
def _ir_posts(e,count,h,off=1.8,h0=0.0,mat='trim',size=0.2,frac=0.92):
 a,c=b.edges()[e]; n,L=b.outward(a,c)
 for k in range(count):
  t=(0.5 if count==1 else (1-frac)/2+frac*k/(count-1))
  b.box(mat,a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off,h0,h,size,size)
def _ir_rail(e,h,off=1.8,frac=0.92,mat='trim'):
 a,c=b.edges()[e]; n,L=b.outward(a,c); t0,t1=(1-frac)/2,(1+frac)/2
 p=lambda t,hh:[a[0]+(c[0]-a[0])*t+n[0]*off,hh,-(a[1]+(c[1]-a[1])*t+n[1]*off)]
 b.quad(mat,p(t0,h-0.08),p(t1,h-0.08),p(t1,h),p(t0,h))
 b.quad(mat,p(t0,h-0.55),p(t1,h-0.55),p(t1,h-0.47),p(t0,h-0.47))
 _ir_posts(e,9,h,off=off,h0=h-0.85,mat=mat,size=0.09,frac=frac)
def _ir_dormer(e,along,h0,h1,w=1.9,depth=1.7):
 a,c=b.edges()[e]; n,L=b.outward(a,c)
 cx=a[0]+(c[0]-a[0])*along-n[0]*depth*0.35; cy=a[1]+(c[1]-a[1])*along-n[1]*depth*0.35
 yaw=math.degrees(math.atan2(c[1]-a[1],c[0]-a[0])); t=T(b,cx,cy,yaw)
 t.walls(0,0,w,depth,h1,h0,'wall'); t.gable(0,0,w,depth,h1,h1+0.85,axis='v')
 face='+v' if n[0]*t.V[0]+n[1]*t.V[1]>0 else '-v'; t.row(face,0,0,w,depth,1,h0+0.25,h1-0.2,0.85)
band(b,31.9,32.7,'trim',off=0.3);b.face_openings(0,1,0.1,7.0,3.2,arch=True)
finish(b,32.5,42.5,evidence='Sec7+photos: 12/13-story reinforced concrete Neo-Gothic Art Deco, setbacks, projecting piers to roofline, vertical emphasis window strips, 23ft round-headed travertine/terra-cotta entry arch, display/office floors plate glass arcade, low block + taller central tower massing, two brown terraconin shades.',gaps='Footprint irregular incl low block/arcade; upper slab/tower inset within footprint, unbuilt west wing not modelled.',az=110)
