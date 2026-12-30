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
 {'gersId':'3c849a20-a849-4127-857e-4952de923809','version':1,
  'outline':[[-113.301168,46.333721],[-113.301167,46.333684],[-113.300886,46.333689],[-113.300887,46.333739],[-113.300984,46.333737],[-113.300983,46.333725],[-113.301168,46.333721]]},
]
footprints.use(FOOTPRINTS, name='Anderson Lumber Company')


def finish(b,eave,total,evidence,gaps,mismatch=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 Path(__file__).with_name("candidate.gltf").write_bytes((out/"model.gltf").read_bytes())  # own model for county_package legacy lookup
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/granite/86002790/sculpt.py"}},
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

REF="86002790"; AZ=20
# Evidence: inventory text: complex of 5 - #3 SW corner 1.5-story residence, clapboard/
# aluminum S+W, asphalt gable + gabled dormer, 2/2 windows, central brick chimney, full-width
# shed porch turned columns/brackets/spindled frieze/railing, brick/rubble foundation;
# connected north large 2-story L barn #4 vertical board-batten, wood-shingle gable; #5 east barn.
# Photo (looking NE): foreground house gable end east w/2 windows, porch on south/west,
# long board-batten barn extending west/north behind. Footprint 21.7x6.1 stepped = house+barn
# combined matched footprint; model that combined massing only, other structures not in footprint.
b=B(REF,wall=(0.62,0.55,0.45),roof=(0.3,0.27,0.24),trim=(0.88,0.85,0.78),accent=(0.45,0.38,0.3))
# barn west long block, house east block (footprint bounds x-10.2..11.4,y-3.6..2.5)
# Independent review 2026-12-24: photo (looking NE) + sketch plan show house #3 ridge
# N-S with full-width porch across the SOUTH GABLE END (First St), long side wall with
# 2 windows, dormer on side slope, chimney near north end of ridge. Was E-W ridge.
barn=rect(b,-4.5,-0.4,11.5,5.6); house=rect(b,7.9,-0.4,6.4,5.8)
setpts(b,barn); b.colors["barn"]=(0.42,0.36,0.29); b.walls(4.4,mat="barn"); gable(b,4.4,6.3,[1,0])
for i in range(18): b.box("barn",-9.8+i*0.62,-3.25,0,4.4,0.09,0.07)
setpts(b,house); b.walls(3.6); gable(b,3.6,6.1,[0,1])  # ridge N-S, gable ends S/N
openings(b,0,2,1.0,2.5,w=0.85,door_at=1,ts=[0.35,0.72])  # south gable: window + door under porch (photo)
openings(b,1,2,1.0,2.5,w=0.85)   # east long wall 2 windows (photo side wall)
openings(b,3,2,1.0,2.5,w=0.85)   # west long wall (unseen, inferred)
openings(b,2,1,1.0,2.5,w=0.85)   # north gable end
b.box("wall",5.9,0.7,4.0,5.25,1.5,1.25); b.box("roof",5.9,0.7,5.25,5.55,1.8,1.55)
b.box("glass",5.12,0.7,4.3,5.1,0.1,0.75)  # gabled dormer, west slope north part (photo)
b.chimney(0,1.2,h=7.0)            # central/north brick chimney (photo)
b.box("brick",7.9,-3.05,5.5,6.45,0.45,0.45)  # small flue at south gable peak (photo)
b.porch(0,width_frac=0.92,h=2.9,depth=1.7)   # full-width porch, south gable end
for x in (5.1,6.5,7.9,9.3,10.7):
 b.box("trim",x,-4.95,0,2.65,0.22,0.22)
b.box("trim",7.9,-4.95,0.85,0.95,5.8,0.08)  # railing top
b.box("stone",7.9,-4.15,0,0.3,6.2,1.9); b.box("stone",7.9,-0.4,0,0.35,6.5,5.9)
setpts(b,barn); openings(b,0,3,1.0,2.4,w=0.8,door_at=1); openings(b,3,1,1.2,2.6,w=1.6,mat="door")
finish(b,3.6,7.0,["Text #3 house 1.5st porch/dormer/central chimney + #4 connected 2st board-batten barn","Photo looking NE + sketch: house ridge N-S, porch across south gable end, side wall 2 windows, west dormer, long barn west"],["Complex: #1,#2,#5 outside matched footprint not modeled","Colors from B&W photo/text materials only, palette inferred","Porch ornament simplified"],"Footprint is combined house+barn 21.7x6.1m; modeled as connected massing, flagged complex")
