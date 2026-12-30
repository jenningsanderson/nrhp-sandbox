# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))

import sys,json,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5','version':2,
  'outline':[[-113.293967,46.328798],[-113.293965,46.32861],[-113.293831,46.32861],[-113.293832,46.328658],[-113.293781,46.328658],[-113.293782,46.328799],[-113.293967,46.328798]]},
]
footprints.use(FOOTPRINTS, name='Doe, M. E., House')


def finish(b,eave,total,evidence,gaps,mismatch=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 Path(__file__).with_name("candidate.gltf").write_bytes((out/"model.gltf").read_bytes())  # own model for county_package legacy lookup
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/granite/86002788/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 print(REF,gers,res)
def rect(b,cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=12,roof_h=0):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts)
 if roof_h:
  apex=[cx,h+roof_h,-cy]
  for i in range(n): b.tri("roof",b.P(pts[i],h),b.P(pts[(i+1)%n],h),apex)
 else:
  c=[cx,h,-cy]
  for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts

def gable(b,eave,ridge,axis,mat="roof",over=0.35):
 pts=b.pts; ax=axis; perp=[-ax[1],ax[0]]
 proj=[(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in pts]
 perpproj=[(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in pts]
 lo,hi=min(proj)-over,max(proj)+over; plo,phi=min(perpproj)-over,max(perpproj)+over
 def pt(u,v,h): return [b.cx+ax[0]*u+perp[0]*v,h,-(b.cy+ax[1]*u+perp[1]*v)]
 # two roof planes
 b.quad(mat,pt(lo,plo,eave),pt(hi,plo,eave),pt(hi,0,ridge),pt(lo,0,ridge))
 b.quad(mat,pt(hi,phi,eave),pt(lo,phi,eave),pt(lo,0,ridge),pt(hi,0,ridge))
 # gable infill at footprint ends (no overhang)
 for u in (min(proj),max(proj)):
  b.tri("wall",pt(u,min(perpproj),eave),pt(u,max(perpproj),eave),pt(u,0,ridge))
def openings(b,edge,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,ts=None):
 a,c=b.edges()[edge]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 ts=ts or [(k+1)/(count+1) for k in range(count)]
 for k,t in enumerate(ts):
  m="door" if door_at is not None and k==door_at else mat
  hh0=0.05 if m=="door" else h0
  x=a[0]+(c[0]-a[0])*t+n[0]*0.07; y=a[1]+(c[1]-a[1])*t+n[1]*0.07
  b.box("trim",x-n[0]*0.02,y-n[1]*0.02,hh0-0.07,h1+0.07,w+0.18,0.08,yaw=yaw)
  b.box(m,x,y,hh0,h1,w,0.09,yaw=yaw)
  if arch: b.box("trim",x,y,h1,h1+0.18,w*0.7,0.1,yaw=yaw)

REF="86002788"; AZ=100  # turret foreground, matching photo looking SW
# Evidence: 1902 two-story wood frame late Victorian, basically square block, one-story
# conical turret NE corner, elaborate porch wraps 3 sides (turned columns, spindled frieze,
# balustrade, lattice), large 1/1 double-hung+fixed, vertical wood/asbestos siding,
# multi-gabled asphalt roof, two chimneys, rubble/concrete foundation.
# Photo looking SW: turret foreground, wraparound porch w/ curved corner, steep cross gables.
# Footprint 14.3x20.9 L 275m2 far larger than square house+porch: main block ~10.5m sq
# rooted at footprint centroid/north, porch+turret added; mismatch flagged.
b=B(REF,wall=(0.78,0.74,0.66),roof=(0.32,0.3,0.28),trim=(0.92,0.9,0.84),accent=(0.2,0.26,0.32))
main=rect(b,-0.5,1.5,10.5,10.5); setpts(b,main)
b.walls(6.0); gable(b,6.0,9.2,[1,0])
# cross gable N-S (photo: multi-gabled, gable facing E behind turret + gable facing S/N)
# narrower intersecting prism; planes intersect main roof as in real cross-gable
setpts(b,rect(b,0.8,1.5,7.5,10.5)); gable(b,6.0,8.8,[0,1]); setpts(b,main)
for e in range(4):
 openings(b,e,3,3.8,5.4,w=0.95)
 openings(b,e,3,0.9,2.7,w=1.0,door_at=(1 if e==0 else None))
# turret NE corner: cylindrical 1-story + conical roof + windows
prism(b,4.9,6.6,1.9,0,4.7,mat="wall",n=14,roof_h=3.3)  # turret rises through porch roof, tall cone (photo)
b.box("trim",4.9,6.6,7.95,8.35,0.16,0.16)  # finial
for ang in (0,45,90):
 x=4.9+1.95*math.cos(math.radians(ang)); y=6.6+1.95*math.sin(math.radians(ang))
 b.box("glass",x,y,1.0,2.7,0.7,0.12,yaw=math.radians(ang+90))  # tangent to turret wall
# wraparound porch S,W,E: slabs, posts, railing
for e in (0,1,2): b.porch(e,width_frac=0.96,h=3.1,depth=1.9)  # N/E/S wrap per photo around turret
for x in range(-5,6,2):
 b.box("trim",x,-5.55,0,2.85,0.22,0.22); b.box("trim",x,8.65,0,2.85,0.22,0.22)
b.box("trim",-0.5,-5.55,0.85,0.95,10.2,0.08)
for y in range(-3,7,2): b.box("trim",6.65,y,0,2.85,0.22,0.22)
b.chimney(-2.5,1.0,h=9.6); b.chimney(1.5,-1.5,h=9.4)
finish(b,6.0,9.6,["Text: square 2st block, 1st conical turret NE, porch wraps 3 sides, multi-gabled, large 1/1 windows, 2 chimneys","Photo SW: turret+ tall conical cap/finial foreground, wraparound porch, cross-gabled steep roofs; sketch plan shows porch E side/turret curve S - conflicts text NE, text kept, labeled"],["Footprint oversize - see mismatch","Exact bay rhythm unseen elevations inferred","Porch ornament simplified to posts/railing"],"Footprint 275m2 14.3x20.9 L vs square house; main block 10.5m sq rooted centroid, porch/turret per text")
