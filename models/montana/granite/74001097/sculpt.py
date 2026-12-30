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
 {'gersId':'35037030-74ca-4a59-81e2-208dd7d9080b','version':4,
  'outline':[[-113.246599,46.316972],[-113.246526,46.316866],[-113.246449,46.316891],[-113.246521,46.316997],[-113.246599,46.316972]]},
]
footprints.use(FOOTPRINTS, name="Superintendent's House")


def finish(b,eave,total,evidence,gaps,mismatch=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 Path(__file__).with_name("candidate.gltf").write_bytes((out/"model.gltf").read_bytes())  # own model for county_package legacy lookup
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/granite/74001097/sculpt.py"}},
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

REF="74001097"; AZ=260
# Evidence: 32x42ft two-story native granite masonry, granite foundation, steep ~37deg
# wood-shingle gable roof, brick chimney, 3x7ft entry+kitchen doors w/transoms, double-hung
# windows w/decorative brick eyebrow trim, 2 dormers front (west) facade, half-circle window
# north gable, narrow rectangular south gable, entry center west, kitchen door SE.
# Photo looking NW: gable end 2 tall arched lower + arched upper, stone quoins, side arched windows.
# Footprint rotated rect 13x6.5 vs text 12.8x9.8: length kept, width scaled to text.
b=B(REF,wall=(0.62,0.58,0.5),roof=(0.35,0.3,0.26),trim=(0.55,0.3,0.22),accent=(0.18,0.22,0.26))
pts=b.pts[:]; cx,cy=b.cx,b.cy
# long axis e0 direction; rebuild rect 12.8 x 9.0 oriented as footprint
ax=[pts[1][0]-pts[0][0],pts[1][1]-pts[0][1]]; L=math.hypot(*ax); ax=[ax[0]/L,ax[1]/L]
yaw=math.atan2(ax[1],ax[0])
main=rect(b,cx,cy,12.8,9.0,yaw=yaw); setpts(b,main)
b.walls(5.6,mat="stone"); gable(b,5.6,9.0,ax)
# edges: e0/e2 long sides, e1/e3 gable ends
openings(b,0,3,0.9,2.7,w=1.0,arch=True,door_at=1)  # west front entry center
openings(b,0,2,3.7,5.2,w=0.9,arch=True)
openings(b,2,3,0.9,2.7,w=1.0,arch=True,door_at=2)  # rear/kitchen door
openings(b,2,2,3.7,5.2,w=0.9,arch=True)
openings(b,1,2,0.7,2.9,w=1.0,arch=True)  # SE gable end tall arched (photo, looking NW)
openings(b,1,1,4.4,5.8,w=0.55)           # narrow south gable (text) - e1 is SE end
openings(b,3,2,0.7,2.9,w=1.0,arch=True)
openings(b,3,1,4.2,5.6,w=0.8,arch=True)  # half-circle north gable (text) - e3 is NW end
# dormers on west long slope (e0 side): offset perpendicular
perp=[-ax[1],ax[0]]
for s in (-3.2,3.2):
 x=cx+ax[0]*s-perp[0]*3.6; y=cy+ax[1]*s-perp[1]*3.6
 b.box("stone",x,y,5.2,7.2,1.55,1.5,yaw=yaw)  # dormer cheeks/front, cutting eave (photo)
 setpts(b,rect(b,x,y,1.85,1.8,yaw=yaw)); gable(b,7.2,8.05,[-perp[0],-perp[1]],over=0.12); setpts(b,main)
 b.box("glass",x-perp[0]*0.78,y-perp[1]*0.78,5.65,7.0,0.85,0.12,yaw=yaw)
b.chimney(1.5,0.5,h=9.7)
finish(b,5.6,9.7,["Text: 32x42ft granite, 37deg wood-shingle gable, brick eyebrow trim, 2 west dormers, half-circle N gable, narrow S gable, brick chimney","Photo NW: stone, tall arched gable-end windows, steep roof"],["Dormer exact form simplified","Window count side elevations inferred from plan rooms"],"Footprint 13x6.5m vs text 12.8x9.8m; width scaled toward text (9.0m), orientation/centroid rooted")
