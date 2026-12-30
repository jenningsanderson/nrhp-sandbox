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
 {'gersId':'0edf3292-0880-49e4-bb82-4f14ce55649f','version':1,
  'outline':[[-122.6783685,45.5213872],[-122.6776729,45.5212016],[-122.6776561,45.5212324],[-122.6776204,45.5212229],[-122.6775141,45.5214183],[-122.6775453,45.5214267],[-122.6775316,45.5214518],[-122.6778592,45.5215392],[-122.6782318,45.5216387],[-122.6783685,45.5213872]]},
]
footprints.use(FOOTPRINTS, name='US National Bank Building')
from _oregon_helpers import T,panels,band
from _oregon_finish import finish

"""MANUAL US National Bank: pink-gray glazed terra cotta granite plinth, east 6 colossal Corinthian columns 54ft portico entablature, 5 bays rusticated piers, south 12 bays 14 pilasters, parapet piers."""
b=B('86002842',wall=(0.82,0.76,0.7),roof=(0.5,0.47,0.44),trim=(0.92,0.89,0.83),accent=(0.55,0.52,0.5))
b.walls(19.2);b.walls(1.4,0,'accent',b._offset(0.14));band(b,18.35,19.45,'trim',off=0.28)
for e,c in [(0,12),(6,6),(7,7),(8,6)]:
 for s,h0 in enumerate((2.2,6.4,10.6,14.8)): panels(b,e,c,h0,h0+3.2,1.55)
panels(b,3,5,2.2,5.6,1.8,doors=(2,))
for s,h0 in enumerate((6.4,10.6,14.8)): panels(b,3,5,h0,h0+3.2,1.7)
import math as m
a,c=b.edges()[3];n,L=b.outward(a,c)
for k in range(6):
 t=(k+0.5)/6;x=a[0]+(c[0]-a[0])*t+n[0]*2.1;y=a[1]+(c[1]-a[1])*t+n[1]*2.1
 b.box('trim',x,y,1.2,17.6,1.05,1.05)
t=T(b,23.0,-7.7,-20);t.slab(0,0,4.6,24.5,18.15,'trim');t.slab(0,0,4.2,24.0,1.25,'accent')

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
_ir_roof(19.38);band(b,18.7,19.55,'trim',off=0.34)
finish(b,19.2,19.45,evidence='Sec7+photos: steel reinforced concrete faced pinkish-gray glazed architectural terra cotta granite plinth, east Sixth Ave six free-standing colossal Corinthian columns 4 stories/54ft massive portico decorated entablature lion heads/palmettes/dentils/rinceau, five bays rusticated terra-cotta piers bronze window modules segmental pediments, central bronze doors eagle acroterion, south Stark 14 Corinthian pilasters 12 bays, elaborate parapet piers, enlarged 1925 matching Doyle design.',gaps='Diagonal footprint; columns square-section approximations, ornament simplified.',az=105)
