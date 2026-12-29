import sys,json,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _oregon_builder import B,record,render,ROOT

def finish(REF,AZ,b,eave,total,evidence,gaps,mismatch=None,held=None):
 iter_n=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 2  # indep review rerun3 -> iterations=3
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"state":"oregon",
  "nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings"),"certDate":rec.get("certDate")},
  "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"pipeline/manual/{REF}.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
  "bestModel":{"kind":"manual","note":"Manual bespoke model; see provenance." if not held else "HELD for rematch; manual model in packet, do not publish as sited."},
  "provenance":{"method":f"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration x{iter_n}"+(" (independent review iteration 3; reviewer did not sculpt)" if iter_n>=3 else "")+"; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"score":rec.get("score"),"runnerUpScore":rec.get("runnerUpScore"),"confidence":rec.get("confidence"),"distanceM":rec.get("distanceM"),"areaM2":rec.get("areaM2"),"heightM":rec.get("heightM"),"evidence":rec.get("evidence"),"sources":rec.get("sources"),"osmRecordIds":rec.get("osmRecordIds")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":iter_n,"renders":[f"pipeline/manual-review/{REF}-render{i}.png" for i in range(1,iter_n+1)]}}
 if held:
  meta["held"]=True; meta["heldReason"]=held; meta["provenance"]["held"]=True; meta["provenance"]["heldReason"]=held
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"HELD" if held else "publishable")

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
def pyramid(b,cx,cy,sx,sy,h0,h,mat="roof",yaw=0):
 pts=rect(cx,cy,sx,sy,yaw); apex=[cx,h,-cy]
 for i in range(4): b.tri(mat,b.P(pts[i],h0),b.P(pts[(i+1)%4],h0),apex)
def dome(b,cx,cy,r,h0,h,mat="roof"):
 # tiered dome
 prism(b,cx,cy,r,h0,h0+(h-h0)*0.35,mat,14)
 prism(b,cx,cy,r*0.78,h0+(h-h0)*0.3,h0+(h-h0)*0.68,mat,14)
 prism(b,cx,cy,r*0.45,h0+(h-h0)*0.62,h0+(h-h0)*0.9,mat,12)
 b.box(mat,cx,cy,h0+(h-h0)*0.88,h,0.22,0.22)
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
   b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.32,w*0.74,0.16,yaw=yaw)
   b.box(m,x+n[0]*0.11,y+n[1]*0.11,h1,h1+0.22,w*0.56,0.16,yaw=yaw)
def panel_at(b,x,y,yaw,h0,h1,w=0.9,mat="glass",arch=False):
 # panel centred x,y facing outward normal = perp of yaw (caller offsets)
 b.box("trim",x,y,h0-0.09,h1+0.09,w+0.22,0.16,yaw=yaw)
 b.box(mat,x,y,h0,h1,w,0.18,yaw=yaw)
 if arch:
  b.box("trim",x,y,h1,h1+0.32,w*0.74,0.18,yaw=yaw)
  b.box(mat,x,y,h1,h1+0.22,w*0.56,0.20,yaw=yaw)
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 # local frame rotated by yaw; axis x = ridge along local x
 cs,sn=math.cos(yaw),math.sin(yaw)
 def T(x,y,h):
  return [cx+x*cs-y*sn,h,-(cy+x*sn+y*cs)]
 x0,x1,y0,y1=-sx/2,sx/2,-sy/2,sy/2
 if axis=="x":
  b.quad("roof",T(x0-over,y0-over,eave),T(x1+over,y0-over,eave),T(x1+over,0,ridge),T(x0-over,0,ridge))
  b.quad("roof",T(x1+over,y1+over,eave),T(x0-over,y1+over,eave),T(x0-over,0,ridge),T(x1+over,0,ridge))
  for sgn in (-1,1):
   x=sgn*sx/2; b.tri(gable_mat,T(x,y0,eave),T(x,y1,eave),T(x,0,ridge))
 else:
  b.quad("roof",T(x1+over,y0-over,eave),T(x1+over,y1+over,eave),T(0,y1+over,ridge),T(0,y0-over,ridge))
  b.quad("roof",T(x0-over,y1+over,eave),T(x0-over,y0-over,eave),T(0,y0-over,ridge),T(0,y1+over,ridge))
  for sgn in (-1,1):
   y=sgn*sy/2; b.tri(gable_mat,T(x0,y,eave),T(x1,y,eave),T(0,y,ridge))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof"):
 pts=rect(cx,cy,sx,sy); hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.2),b.P(c,hs[(i+1)%4]-0.2),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
def columns(b,x0,y0,x1,y1,count,h,mat="trim",r=0.22):
 for k in range(count):
  t=k/(count-1) if count>1 else 0.5
  b.box(mat,x0+(x1-x0)*t,y0+(y1-y0)*t,0,h,r*2,r*2)

def slab(b,cx,cy,sx,sy,h,mat="roof",yaw=0):
 b.box(mat,cx,cy,h-0.28,h,sx,sy,yaw=yaw)
