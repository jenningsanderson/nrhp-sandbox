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
from _batch2_builder import B,record,render,ROOT
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,heldReason=None,materials=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 Path(__file__).with_name("candidate.gltf").write_bytes((out/"model.gltf").read_bytes())  # own model for county_package legacy lookup
 meta={"gersId":gers,"held":held,"heldReason":heldReason,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/lake/12000829/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"materials":materials or [],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":{"reviewer":"independent tranche 2, did not sculpt","iteration":3,"gaps":gaps},"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"]}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"held" if held else "publishable")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=16,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts); c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def cone(b,cx,cy,r,h,mat="roof",n=24,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 apex=[cx,h,-cy]
 for i in range(n): b.tri(mat,b.P(pts[i],0),b.P(pts[(i+1)%n],0),apex)
 return pts
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof",yaw=0):
 pts=rect(cx,cy,sx,sy,yaw); hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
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
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 # planar gable in local frame, optionally yaw-rotated about (cx,cy)
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  b.quad("roof",R(x0-over,y0-over,eave),R(x1+over,y0-over,eave),R(x1+over,cy,ridge),R(x0-over,cy,ridge))
  b.quad("roof",R(x1+over,y1+over,eave),R(x0-over,y1+over,eave),R(x0-over,cy,ridge),R(x1+over,cy,ridge))
  for sgn in (-1,1):
   x=cx+sgn*sx/2; b.tri(gable_mat,R(x,y0,eave),R(x,y1,eave),R(x,cy,ridge))
 else:
  b.quad("roof",R(x1+over,y0-over,eave),R(x1+over,y1+over,eave),R(cx,y1+over,ridge),R(cx,y0-over,ridge))
  b.quad("roof",R(x0-over,y1+over,eave),R(x0-over,y0-over,eave),R(cx,y0-over,ridge),R(cx,y1+over,ridge))
  for sgn in (-1,1):
   y=cy+sgn*sy/2; b.tri(gable_mat,R(x0,y,eave),R(x1,y,eave),R(cx,y,ridge))
def hip_prism(b,cx,cy,sx,sy,eave,ridge,over=0.4,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2-over,cx+sx/2+over,cy-sy/2-over,cy+sy/2+over
 rl=max(0.6,(sx-sy)/2) if sx>=sy else 0
 if sx>=sy:
  r1,r2=R(cx-rl,cy,ridge),R(cx+rl,cy,ridge)
  b.quad("roof",R(x0,y0,eave),R(x1,y0,eave),r2,r1); b.quad("roof",R(x1,y1,eave),R(x0,y1,eave),r1,r2)
  b.tri("roof",R(x0,y1,eave),R(x0,y0,eave),r1); b.tri("roof",R(x1,y0,eave),R(x1,y1,eave),r2)
 else:
  rl=max(0.6,(sy-sx)/2); r1,r2=R(cx,cy-rl,ridge),R(cx,cy+rl,ridge)
  b.quad("roof",R(x1,y0,eave),R(x1,y1,eave),r2,r1); b.quad("roof",R(x0,y1,eave),R(x0,y0,eave),r1,r2)
  b.tri("roof",R(x0,y0,eave),R(x1,y0,eave),r1); b.tri("roof",R(x1,y1,eave),R(x0,y1,eave),r2)
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step
def crenellate(b,cx,cy,sx,sy,h,mat="wall",step=0.55):
 x=cx-sx/2
 while x<=cx+sx/2:
  b.box(mat,x,cy-sy/2,h,h+0.42,0.32,0.22); b.box(mat,x,cy+sy/2,h,h+0.42,0.32,0.22); x+=step
 y=cy-sy/2+step
 while y<cy+sy/2:
  b.box(mat,cx-sx/2,y,h,h+0.42,0.22,0.32); b.box(mat,cx+sx/2,y,h,h+0.42,0.22,0.32); y+=step
REF="12000829"; AZ=225
# Evidence: 1912 Dayton State Bank, 1-story poured concrete Egyptian Revival,
# 24x40ft, symmetrical facade (west to C St): monumental square battered columns
# paired w/ round tapered columns at corners, central recessed storefront large
# glass copper casings, band of 4 transom lights, low marble panels, oak/glass
# door, square pedimented tin cornice/entablature w/ stepped ends, lettering.
# N/S single 1/1 window centered, east rear central door+transom, window south
# of it, rubber membrane flat roof. Photos: gray concrete, stepped entablature,
# paired columns, teal door, plain side walls.
# Footprint 9.5x9.4m square (area 89 = text area, proportions distorted).
b=B(REF,wall=(0.62,0.59,0.54),roof=(0.4,0.39,0.37),trim=(0.55,0.56,0.57),accent=(0.45,0.5,0.48))
cx,cy=b.cx,b.cy
b.walls(4.6,mat="wall"); band(b,4.6,4.92,"trim",0.08); b.flat_roof(4.6,mat="roof",overhang=0.12)
# west facade x=cx-4.75: entablature band + stepped pediment blocks
fx=cx-4.85
b.box("trim",fx,cy,3.8,5.0,0.6,9.9)
b.box("door",fx-0.33,cy,4.32,4.72,0.08,5.9)  # lettering strip (text not modeled)
b.box("trim",fx,cy,5.0,5.45,0.65,6.2)
for sy in (-1,1):
 b.box("trim",fx,cy+sy*4.35,4.7,5.5,0.75,1.6)
 b.box("trim",fx,cy+sy*4.35,5.5,5.78,0.75,1.05)
 # square battered column (stacked shrinking) + round tapered column inside
 b.box("wall",fx,cy+sy*4.35,0,1.4,0.95,1.25); b.box("wall",fx,cy+sy*4.35,1.4,3.9,0.8,1.05)
 b.box("trim",fx-0.78,cy+sy*3.25,0.35,2.0,0.72,0.72)
 b.box("trim",fx-0.78,cy+sy*3.25,2.0,3.65,0.6,0.6)
 prism(b,fx-0.78,cy+sy*3.25,0.64,0,0.4,mat="trim",n=14)
 prism(b,fx-0.78,cy+sy*3.25,0.6,3.6,3.95,mat="trim",n=14)
# recessed storefront glass + door + 4 transoms + marble base
b.box("glass",fx+0.25,cy-1.55,0.45,3.15,0.14,2.7)
b.box("glass",fx+0.25,cy+1.55,0.45,3.15,0.14,2.7)
b.box("accent",fx+0.2,cy,0,3.15,0.16,1.2)
for my in (-2.85,-0.65,0.65,2.85): b.box("trim",fx+0.16,cy+my,0.45,3.15,0.12,0.14)  # teal door (photo)
for i in range(4):
 b.box("glass",fx+0.22,cy-2.4+i*1.6,3.25,3.8,0.14,1.35)
b.box("trim",fx+0.2,cy,0,0.45,0.18,6.4)
# side single windows N/S (edges e2 north? pts: e0 south,e1 east,e2 north,e3 west)
panels(b,0,1,1.5,3.2,w=1.0); panels(b,2,1,1.5,3.2,w=1.0)
panels(b,1,2,1.4,3.1,w=1.0,door_at=0)  # east rear door + window
finish(b,4.6,5.78,
 ["Text: 1912 Egyptian Revival poured concrete 24x40ft, battered square+round tapered paired columns, recessed storefront copper casings 4 transoms marble base, pedimented tin entablature, N/S single windows, east rear door+window",
  "Photos viewed: gray concrete, stepped entablature ends, paired columns, large storefront glass teal door, plain sides"],
 ["Lettering THE DAYTON STATE BANK not modeled","Footprint square 9.5x9.4 vs text 7.3x12.2 (area matches 89m2); facade width/depth proportions distorted by ML footprint"],
 "Footprint 9.5x9.4m square vs text 24x40ft rectangle; area exact, proportions off, composed on footprint",
 materials=["poured concrete","tin cornice","copper storefront casings","marble panels","rubber membrane roof"])
