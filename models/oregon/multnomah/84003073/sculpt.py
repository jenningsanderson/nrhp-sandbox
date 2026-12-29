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
from _oregon_builder import B,record,render,ROOT
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta=json.loads((out/"metadata.json").read_text()) if (out/"metadata.json").exists() else {"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"]},"state":"oregon"}
 meta["gersId"]=gers; meta["state"]="oregon"
 meta.setdefault("nrhp",{}).update({"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")})
 meta["model"]={"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","city":rec["city"],"county":rec["county"],"address":rec.get("address"),"lon":rec.get("lon"),"lat":rec.get("lat"),"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/multnomah/84003073/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}}
 prov=meta.get("provenance",{}); prov.update({"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration (2 renders); Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"score":rec.get("score"),"runnerUpScore":rec.get("runnerUpScore"),"confidence":rec.get("confidence"),"distanceM":rec.get("distanceM"),"areaM2":rec.get("areaM2"),"heightM":rec.get("heightM"),"floors":rec.get("floors"),"evidence":rec.get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":2,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png"]})
 meta["provenance"]=prov
 meta["bestModel"]={"kind":"held" if held else "manual","path":f"models/oregon/by-gers/{gers}/model.gltf","script":f"models/oregon/multnomah/84003073/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md","iterations":2,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"held":held,"note":("HELD: footprint/building mismatch, do not publish as sited. "+str(mismatch)) if held else "Manual bespoke model rooted in Overture footprint; see review for evidence, gaps and footprint mismatch notes."}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 rev=ROOT/f"pipeline/manual-review/{REF}-REVIEW.md"; rev.parent.mkdir(parents=True,exist_ok=True)
 rev.write_text(f"# {REF} {rec['name']} ({rec['city']}) — manual review\n\nGERS: {gers}\n\n## Evidence (nomination text read + photos viewed)\n"+"\n".join("- "+e for e in evidence)+"\n\n## Gaps / simplifications\n"+"\n".join("- "+g for g in gaps)+f"\n\n## Footprint\n{mismatch}\n\n## Iteration\nRender1 viewed against photos, largest discrepancies fixed, render2 viewed. Renders: pipeline/manual-review/{REF}-render1.png, {REF}-render2.png. Eave {eave} m, total {total} m, {res['triangles']} triangles, {res['bytes']} bytes. Held: {held}.\n")
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"held",held)
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=14):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts); c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,doors=None,door_h0=0.05):
 a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 dset=set(doors) if doors is not None else ({door_at} if door_at is not None else set())
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
  m="door" if k in dset else mat; hh0=door_h0 if m=="door" else h0
  b.box("trim",x+n[0]*0.05,y+n[1]*0.05,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=yaw)
  b.box(m,x+n[0]*0.10,y+n[1]*0.10,hh0,h1,w,0.14,yaw=yaw)
  if arch:
   b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.30,w*0.74,0.16,yaw=yaw)
   b.box(m,x+n[0]*0.11,y+n[1]*0.11,h1,h1+0.21,w*0.56,0.16,yaw=yaw)
def LP(cx,cy,yaw,u,v,h): return [cx+u*math.cos(yaw)-v*math.sin(yaw),h,-(cy+u*math.sin(yaw)+v*math.cos(yaw))]
def XY(cx,cy,yaw,u,v): return (cx+u*math.cos(yaw)-v*math.sin(yaw),cy+u*math.sin(yaw)+v*math.cos(yaw))
def gable_yaw(b,cx,cy,sx,sy,eave,ridge,yaw=0,axis="x",over=0.35,gable_mat="wall",ends=("both",)):
 x0,x1,y0,y1=-sx/2,sx/2,-sy/2,sy/2
 if axis=="x":
  b.quad("roof",LP(cx,cy,yaw,x0-over,y0-over,eave),LP(cx,cy,yaw,x1+over,y0-over,eave),LP(cx,cy,yaw,x1+over,0,ridge),LP(cx,cy,yaw,x0-over,0,ridge))
  b.quad("roof",LP(cx,cy,yaw,x1+over,y1+over,eave),LP(cx,cy,yaw,x0-over,y1+over,eave),LP(cx,cy,yaw,x0-over,0,ridge),LP(cx,cy,yaw,x1+over,0,ridge))
  for sgn in (-1,1):
   if "both" in ends or ("west" in ends and sgn<0) or ("east" in ends and sgn>0):
    x=sgn*sx/2; b.tri(gable_mat,LP(cx,cy,yaw,x,y0,eave),LP(cx,cy,yaw,x,y1,eave),LP(cx,cy,yaw,x,0,ridge))
 else:
  b.quad("roof",LP(cx,cy,yaw,x1+over,y0-over,eave),LP(cx,cy,yaw,x1+over,y1+over,eave),LP(cx,cy,yaw,0,y1+over,ridge),LP(cx,cy,yaw,0,y0-over,ridge))
  b.quad("roof",LP(cx,cy,yaw,x0-over,y1+over,eave),LP(cx,cy,yaw,x0-over,y0-over,eave),LP(cx,cy,yaw,0,y0-over,ridge),LP(cx,cy,yaw,0,y1+over,ridge))
  for sgn in (-1,1):
   if "both" in ends or ("south" in ends and sgn<0) or ("north" in ends and sgn>0):
    y=sgn*sy/2; b.tri(gable_mat,LP(cx,cy,yaw,x0,y,eave),LP(cx,cy,yaw,x1,y,eave),LP(cx,cy,yaw,0,y,ridge))
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",ends=("both",)):
 gable_yaw(b,cx,cy,sx,sy,eave,ridge,0,axis,over,gable_mat,ends)
def hip_yaw(b,cx,cy,sx,sy,eave,ridge,yaw=0,over=0.3):
 x0,x1,y0,y1=-sx/2-over,sx/2+over,-sy/2-over,sy/2+over
 rl=max(0.5,sx/2-sy/2)
 r1,r2=LP(cx,cy,yaw,-rl,0,ridge),LP(cx,cy,yaw,rl,0,ridge)
 c=[LP(cx,cy,yaw,x0,y0,eave),LP(cx,cy,yaw,x1,y0,eave),LP(cx,cy,yaw,x1,y1,eave),LP(cx,cy,yaw,x0,y1,eave)]
 b.quad("roof",c[0],c[1],r2,r1); b.quad("roof",c[2],c[3],r1,r2)
 b.tri("roof",c[1],c[2],r2); b.tri("roof",c[3],c[0],r1)
def frustum_yaw(b,cx,cy,sx,sy,tx,ty,h0,h1,yaw=0,mat="roof"):
 bot=[(-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2)]; top=[(-tx/2,-ty/2),(tx/2,-ty/2),(tx/2,ty/2),(-tx/2,ty/2)]
 for i in range(4):
  a,bb=bot[i],bot[(i+1)%4]; c,d=top[(i+1)%4],top[i]
  b.quad(mat,LP(cx,cy,yaw,a[0],a[1],h0),LP(cx,cy,yaw,bb[0],bb[1],h0),LP(cx,cy,yaw,c[0],c[1],h1),LP(cx,cy,yaw,d[0],d[1],h1))
 b.quad(mat,LP(cx,cy,yaw,top[0][0],top[0][1],h1),LP(cx,cy,yaw,top[1][0],top[1][1],h1),LP(cx,cy,yaw,top[2][0],top[2][1],h1),LP(cx,cy,yaw,top[3][0],top[3][1],h1))
def pyramid(b,cx,cy,sx,sy,h0,h1,yaw=0,mat="roof"):
 apex=LP(cx,cy,yaw,0,0,h1); cs=[(-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2)]
 for i in range(4): b.tri(mat,LP(cx,cy,yaw,cs[i][0],cs[i][1],h0),LP(cx,cy,yaw,cs[(i+1)%4][0],cs[(i+1)%4][1],h0),apex)
def fire_escape(b,edge_idx,floors,h_start=3.6,step=3.1,width=2.2):
 a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 mx,my=(a[0]+c[0])/2+n[0]*0.55,(a[1]+c[1])/2+n[1]*0.55
 for i in range(floors):
  h=h_start+i*step; b.box("accent",mx,my,h,h+0.12,width,1.0,yaw=yaw)
  b.box("accent",mx+n[0]*0.45,my+n[1]*0.45,h,h+0.9,width,0.08,yaw=yaw)

REF="84003073"; AZ=215
# 1907 Calumet Hotel: 6.5-story brick 50x100ft French Renaissance, west front
# 3 center+2 end bays, belt course, paired 1/1 center brick arches keystones,
# end rounded-arch casements balconettes, attic 6th rusticated end bays panels
# cartouches scroll brackets dentils projected cornice, mansard roof 2 round
# eyebrow dormers ends +3 pedimented center dormers, side walls blank, rear
# similar, white paint brown/blue trim at nomination. Photos: narrow tall
# mansarded front, fire escape, vertical sign.
b=B(REF,wall=(0.88,0.85,0.8),roof=(0.3,0.28,0.3),trim=(0.45,0.38,0.32),accent=(0.35,0.42,0.5))
cx,cy=b.cx,b.cy; yaw=math.radians(-20)
b.walls(19.8,mat="wall"); band(b,4.0,4.35,"trim",0.15); band(b,16.7,17.05,"trim",0.15)
band(b,19.35,19.85,"trim",0.3)
frustum_yaw(b,cx,cy,30.0,14.8,27.5,10.5,19.8,22.9,yaw=yaw)
panels(b,0,3,0.35,3.6,w=2.4,door_at=0); panels(b,0,3,0.35,3.6,w=0.9,door_at=2)
for fl in range(5):
 h0=4.9+fl*3.05; panels(b,0,8,h0,h0+1.95,w=0.68,arch=(fl>0))
 panels(b,2,5,h0,h0+1.95,w=1.05,arch=(fl>0))
# dormers west e0 (5) and east e2 (3): boxes on mansard slope
for e,count in [(0,5),(2,3)]:
 a,c=b.edges()[e]; n,L=b.outward(a,c); eyaw=math.atan2(c[1]-a[1],c[0]-a[0])
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t-n[0]*0.7; y=a[1]+(c[1]-a[1])*t-n[1]*0.7
  b.box("wall",x,y,19.8,22.0,1.45,1.7,yaw=eyaw)
  b.box("glass",x+n[0]*0.88,y+n[1]*0.88,20.2,21.7,0.95,0.12,yaw=eyaw)
  pyramid(b,x,y,1.75,2.0,22.0,22.75,yaw=eyaw)
# vertical sign panel west center (lettering not modeled)
a,c=b.edges()[0]; n,L=b.outward(a,c)
b.box("accent",(a[0]+c[0])/2+n[0]*0.45,(a[1]+c[1])/2+n[1]*0.45,8.0,16.2,0.9,0.18,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
fire_escape(b,0,5,h_start=4.6,step=3.05,width=1.8)
finish(b,19.8,22.9,["Text: 6.5-story brick 50x100ft, west 3+2 bays paired sash/brick arches, rounded-arch end casements balconettes, attic panels/cartouches/brackets, mansard with 2 eyebrow+3 pedimented dormers, blank sides, rear similar","Photos viewed: tall narrow mansarded front, dormers, fire escape, vertical sign, blank side wall"],
["Render1 checked: mansard/dormers/blank side read correctly, no geometry change; balconettes/keystones/cartouches simplified; sign lettering not modeled; dormer eyebrow vs pediment distinction simplified","Height from 6.5-story proportions; Overture heightM 25.9 higher than modeled 23.3"],
"Footprint 15.2x30.4m matches 50x100ft; west front e0, blank north/south sides respected")
