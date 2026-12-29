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
 meta["model"]={"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","city":rec["city"],"county":rec["county"],"address":rec.get("address"),"lon":rec.get("lon"),"lat":rec.get("lat"),"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/klamath/06000938/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}}
 prov=meta.get("provenance",{}); prov.update({"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration (2 renders); Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"score":rec.get("score"),"runnerUpScore":rec.get("runnerUpScore"),"confidence":rec.get("confidence"),"distanceM":rec.get("distanceM"),"areaM2":rec.get("areaM2"),"heightM":rec.get("heightM"),"floors":rec.get("floors"),"evidence":rec.get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":2,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png"]})
 meta["provenance"]=prov
 meta["bestModel"]={"kind":"held" if held else "manual","path":f"models/oregon/by-gers/{gers}/model.gltf","script":f"models/oregon/klamath/06000938/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md","iterations":2,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"held":held,"note":("HELD: footprint/building mismatch, do not publish as sited. "+str(mismatch)) if held else "Manual bespoke model rooted in Overture footprint; see review for evidence, gaps and footprint mismatch notes."}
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

REF="06000938"; AZ=35
# 1926 Bisbee Hotel: 2-story two-part brick commercial 90x68ft, SW principal
# facade storefronts segmental arch hotel door, 6 tripartite 1/1 windows above,
# bracketed metal box cornice wrapping SE, Flemish wire-brushed brick, SE
# utilitarian banks/garage/fire door, flat tar roof, lightwell U plan inside.
# Photos: brick block, patterned upper brick, deep cornice, storefront awnings.
b=B(REF,wall=(0.58,0.38,0.3),roof=(0.32,0.3,0.28),trim=(0.82,0.72,0.6),accent=(0.3,0.28,0.26))
b.walls(8.2,mat="wall"); band(b,4.25,4.55,"trim",0.14)
band(b,8.2,8.9,"accent",0.28); b.box("roof",-4.8,-3.3,8.85,9.05,27.0,21.0,yaw=math.radians(-38))
# SW front e4 (28.2m), SE e5 (26.3m), NE rear e3+e0, NW e2 (indep: sculptor had SW on e0/e2)
panels(b,4,3,0.35,3.7,w=3.2,door_at=1); panels(b,4,6,5.1,7.5,w=1.7)
panels(b,5,5,0.35,3.7,w=2.2,door_at=4); panels(b,5,8,5.1,7.5,w=1.1)
panels(b,3,5,0.9,3.4,w=1.2); panels(b,3,5,5.1,7.5,w=1.2)
panels(b,0,3,0.9,3.4,w=1.2); panels(b,2,2,5.1,7.5,w=1.2)
fire_escape(b,5,1,h_start=4.4,step=3.0,width=3.0)
finish(b,8.2,9.2,["Text: 2-story brick 90x68ft, SW storefronts+segmental-arch hotel door, 6 tripartite upper windows, bracketed metal box cornice wrapping SE, patterned Flemish brick, flat roof","Photos viewed: 2-story brick block, textured upper brick band, projecting bracketed cornice, storefronts/awnings, SE fire escape"],
["Render1 fix: flat-roof fan replaced with slab; wire-brushed brick pattern, bead-and-reel arch and awnings simplified; interior lightwell not modeled","Height from 2-story proportions/photos; Overture ML heightM 6.69 low"],
"HELD footprint: 790m2 irregular hexagon vs text 90x68ft=568m2 (+39%), stepped NE/NW edges suggest merged adjacent mass (boundary excludes NW 1-story bldg); model stretched to wrong envelope, do not publish as sited",True)
