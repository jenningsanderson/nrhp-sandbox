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
 meta["model"]={"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","city":rec["city"],"county":rec["county"],"address":rec.get("address"),"lon":rec.get("lon"),"lat":rec.get("lat"),"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/marion/85001182/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}}
 prov=meta.get("provenance",{}); prov.update({"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration (2 renders); Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"score":rec.get("score"),"runnerUpScore":rec.get("runnerUpScore"),"confidence":rec.get("confidence"),"distanceM":rec.get("distanceM"),"areaM2":rec.get("areaM2"),"heightM":rec.get("heightM"),"floors":rec.get("floors"),"evidence":rec.get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":2,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png"]})
 meta["provenance"]=prov
 meta["bestModel"]={"kind":"held" if held else "manual","path":f"models/oregon/by-gers/{gers}/model.gltf","script":f"models/oregon/marion/85001182/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md","iterations":2,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"held":held,"note":("HELD: footprint/building mismatch, do not publish as sited. "+str(mismatch)) if held else "Manual bespoke model rooted in Overture footprint; see review for evidence, gaps and footprint mismatch notes."}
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

REF="85001182"; AZ=215
# 1891-92 Calvary Lutheran (First Christian) Church: Gothic Revival/Eastlake
# 1.5-story rectangular 26x52ft raised basement, shiplap+shingle, narrow
# pointed-arch side windows traceried, triple pointed-arch front window,
# Eastlake sunburst gable crest scalloped vergeboard, 1927 entry porch gabled
# square columns double doors, elaborate steeple arched openings jigsawn
# panels multi-gable finialed tower, south pulpit addition c1903.
# Parsonage 1926 bungalow west separate. Photos: white church tall steeple.
b=B(REF,wall=(0.92,0.9,0.85),roof=(0.34,0.3,0.27),trim=(0.95,0.94,0.9),accent=(0.55,0.5,0.45))
cx,cy=b.cx,b.cy; yaw=math.radians(-61)  # u = front(north)->rear(south) long axis
nave=rect(cx,cy,16.5,8.6,yaw); setpts(b,nave)
b.walls(1.2,mat="stone"); b.walls(5.8,1.15,mat="wall")
gable_yaw(b,cx,cy,16.5,8.6,5.8,9.2,yaw=yaw,axis="x",over=0.35)
panels(b,0,4,2.2,5.1,w=0.85,arch=True); panels(b,2,4,2.2,5.1,w=0.85,arch=True)
panels(b,3,3,3.9,5.9,w=0.8,arch=True)  # triple front window above porch, front=-u edge e3
panels(b,1,2,2.2,4.6,w=0.85,arch=True)
b.porch(3,width_frac=0.42,h=3.5,depth=1.7)
px,py=XY(cx,cy,yaw,-9.0,0); gable_yaw(b,px,py,2.4,3.8,3.5,4.7,yaw=yaw,axis="x",over=0.25)  # gabled entry porch (text/photos)
# steeple at front gable
tx,ty=XY(cx,cy,yaw,-6.9,0)
b.box("wall",tx,ty,5.6,10.6,1.8,1.8,yaw=yaw); b.box("accent",tx,ty,8.8,10.5,1.95,1.95,yaw=yaw)
fx,fy=XY(cx,cy,yaw,-7.85,0); b.box("glass",fx,fy,9.0,10.3,0.14,0.7,yaw=yaw)
pyramid(b,tx,ty,2.3,2.3,10.6,15.2,yaw=yaw); b.box("accent",tx,ty,15.2,15.9,0.16,0.16)
gx,gy=XY(cx,cy,yaw,-8.35,0); b.box("accent",gx,gy,6.7,7.5,0.12,1.1,yaw=yaw)  # sunburst crest suggestion
# rear pulpit addition
ax,ay=XY(cx,cy,yaw,8.6,0); add=rect(ax,ay,2.6,5.2,yaw); setpts(b,add); b.walls(3.2,mat="wall")
gable_yaw(b,ax,ay,2.6,5.2,3.2,4.6,yaw=yaw,axis="x",over=0.25)
finish(b,5.8,15.9,["Text: Gothic/Eastlake 26x52ft raised basement, shiplap/shingle, pointed-arch side windows, triple front window, sunburst crest/vergeboard, gabled entry porch, elaborate finialed steeple, rear pulpit addition","Photos viewed: white gabled church, triple front arch window, porch+steps, tall multi-stage steeple, shingled rear"],
["Render1 fix: AZ to front/steeple elevation (was rear); jigsawn steeple panels/tracery/vergeboard simplified; steeple multi-gable projections simplified to pyramid spire","1926 parsonage (contributing, west) and pastor study are separate buildings not in this footprint, not modeled"],
"Footprint 9.4x17.5m = church incl porch/steeple (26x52ft=7.9x15.8m nave); parsonage excluded from GERS footprint")
