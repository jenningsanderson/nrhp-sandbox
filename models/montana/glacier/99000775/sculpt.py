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
 {'gersId':'26fb5a96-3571-409b-9c57-c39345aa7c9a','version':1,
  'outline':[[-113.9086562,48.8652724],[-113.908952,48.8652649],[-113.9089432,48.8651131],[-113.9086474,48.8651206],[-113.9086562,48.8652724]]},
]
footprints.use(FOOTPRINTS, name='Kootenai Creek Snowshoe Cabin')


def finish(b,eave,total,evidence,gaps,mismatch=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 Path(__file__).with_name("candidate.gltf").write_bytes((out/"model.gltf").read_bytes())  # own model for county_package legacy lookup
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/glacier/99000775/sculpt.py"}},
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


REF="99000775"; AZ=0
# Evidence: small single-level spruce log cabin, saddle notching square-cut ends, concrete
# daubing, log-framed wood-shingle gable roof extending to shelter large front porch width of
# structure, flagstone porch, stone piers, vertical-plank door, two 6-light windows, dark brown,
# metal stove chimney through roof. Photos: front gable porch w/log posts+beam, door left,
# wood box right, side window, horizontal logs w/protruding ends.
# MAJOR mismatch: footprint 22.3x17.6m/364m2 cannot be this cabin; cabin ~6x4.2m rooted at
# footprint centroid, long axis NW-SE (front SE per photo viewing NW). Flagged prominently.
b=B(REF,wall=(0.32,0.22,0.14),roof=(0.28,0.22,0.16),trim=(0.45,0.32,0.2),accent=(0.15,0.18,0.2))
b.colors["door"]=(0.48,0.35,0.21)  # plank door readable vs dark logs
cx,cy=b.cx,b.cy; yaw=math.radians(-45)  # long axis NW-SE, front (+x local) SE
main=rect(b,cx,cy,6.0,4.2,yaw=yaw); setpts(b,main); b.walls(2.5)
# gable roof EXTENDS over full-width front porch (text/photo): planes run past front
# wall (u=+3) to porch front (u=+5.0); gable infill only at back + front wall, open porch
u=[math.cos(yaw),math.sin(yaw)]; v=[-math.sin(yaw),math.cos(yaw)]
def pt(uu,vv,h): return [cx+u[0]*uu+v[0]*vv,h,-(cy+u[1]*uu+v[1]*vv)]
b.quad("roof",pt(-3.4,-2.5,2.65),pt(5.0,-2.5,2.65),pt(5.0,0,3.9),pt(-3.4,0,3.9))
b.quad("roof",pt(5.0,2.5,2.65),pt(-3.4,2.5,2.65),pt(-3.4,0,3.9),pt(5.0,0,3.9))
for uu in (-3.0,3.0): b.tri("wall",pt(uu,-2.1,2.5),pt(uu,2.1,2.5),pt(uu,0,3.9))
# protruding ridge + purlin log ends at porch front (photo)
for vv,hh in [(0,3.66),(-1.55,2.92),(1.55,2.92)]:
 b.box("trim",cx+u[0]*5.05+v[0]*vv,cy+u[1]*5.05+v[1]*vv,hh,hh+0.24,0.55,0.24,yaw=yaw)
# log courses: horizontal strips on long sides + protruding corner ends
for e in (0,2):
 a,c=b.edges()[e]; n,L=b.outward(a,c)
 for i in range(7):
  h=0.25+i*0.34; x=(a[0]+c[0])/2+n[0]*0.06; y=(a[1]+c[1])/2+n[1]*0.06
  b.box("trim",x,y,h,h+0.1,5.9,0.1,yaw=yaw)
for px,py in main:
 for i in range(6): b.box("trim",px,py,0.2+i*0.42,0.42+i*0.42,0.55,0.3,yaw=yaw+0.78)
openings(b,0,1,1.1,2.0,w=0.75,ts=[0.78]); openings(b,2,1,1.1,2.0,w=0.75,ts=[0.22])  # near front (side photo)
# front gable end (local +x = edge1): door left, wood box right
openings(b,1,1,0.05,2.1,w=0.9,mat="door",ts=[0.32])
a,c=b.edges()[1]; n,L=b.outward(a,c)
wx=a[0]+(c[0]-a[0])*0.72+n[0]*0.45; wy=a[1]+(c[1]-a[1])*0.72+n[1]*0.45
b.box("trim",wx,wy,0,1.15,1.9,0.95,yaw=yaw)
# porch: flagstone deck, log posts + beam under extended gable
px=cx+math.cos(yaw)*3.9; py=cy+math.sin(yaw)*3.9
b.box("stone",px,py,0,0.18,1.9,4.6,yaw=yaw)
perp=[-math.sin(yaw),math.cos(yaw)]
for s in (-1.9,1.9):
 x=px+math.cos(yaw)*0.75+perp[0]*s; y=py+math.sin(yaw)*0.75+perp[1]*s
 b.box("trim",x,y,0,2.45,0.3,0.3)
b.box("trim",px+math.cos(yaw)*0.75,py+math.sin(yaw)*0.75,2.32,2.62,0.32,4.7,yaw=yaw)  # porch beam log
# stone piers + stove pipe
for px2,py2 in main: b.box("stone",px2,py2,0,0.35,0.6,0.6,yaw=yaw)
b.box("accent",cx-0.6,cy+0.6,3.4,4.6,0.22,0.22)
finish(b,2.5,4.6,["Text: spruce log saddle-notch, gable roof extends over full-width front porch, flagstone, stone piers, plank door, two 6-light windows, dark brown, stove chimney","Photos front/side: log posts+beam porch, door left, wood box right, protruding log ends"],["MAJOR footprint mismatch - see below","Cabin dims estimated from photos/text 'small', no dims in nomination","Window positions: one per long side inferred from two windows total"],"MAJOR: footprint 364m2 22.3x17.6m vs small cabin; model 6x4.2m at centroid - footprint likely wrong/other feature, needs re-match review")
