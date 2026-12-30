#!/usr/bin/env python3
"""Footprint-rooted builder for Oregon Multnomah held rematch 2026-12-28 (latest Overture 2026-12-16.0 phase1.json chosen footprint / delineated lobe) manual models.
Each building script is bespoke: it sets form/material/roof/openings from
nomination text+photos it read/viewed, and calls this to extrude the ACTUAL
Overture footprint polygon (phase1 latest-Overture geometry), never a generic rectangle.
Plan: x=east, y=north metres, centroid origin; glTF [x,height,-y]."""
import base64, io, json, math, struct, sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
PHASE1 = json.loads((ROOT/"conflation/oregon-multnomah/phase1.json").read_text())
CHOSEN = {"93000450": "1de3cd1f-eef0-4309-9b70-fa8f9b9f2ff3", "88001312": "4d44339d-72c1-456f-9e03-01c4980e1864", "91000137": "6869fe23-6b15-4d1e-b305-364c193cc6f4", "89000084": "7f050316-3c3a-450f-801c-f079ca0af7ed", "91000145": "c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7", "91000148": "cb1eef5a-dfbe-4f86-b45c-9e6c8a980525", "07001261": "e870f667-9fbe-4f41-822a-970ec7e1b3b9", "90000839": "2a876780-ead0-4dd1-a0f3-55f22163b447", "90000287": "57775086-3672-4f79-8b9a-f2be72b4cd0c", "87000886": "a1acc8e4-61c9-4692-9c2c-af1425eeaa30", "07000842": "6bc212f2-e10b-46c6-8999-618f1735a1f5", "02001484": "6c458e43-a305-4ab0-bbe7-30b36b754d2a", "07001377": "8025ac63-afb6-4b19-a53d-00994736b3af", "05000574": "ab6ab669-f03a-4ba5-adfa-ede7b2c904ee", "78002312": "b734988c-2a24-4513-bc8e-a20421e2eab4", "100011447": "b9a50f00-ad46-475e-9f42-c19e96bc0dc5", "89001970": "9477ef93-4cd7-4efb-9fa3-c39ba3b24705", "80003359": "104a4567-1b14-4837-84b9-653088356322", "00000801": "49367861-e9e4-472c-944b-db85bd119aaf", "86003175": "6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02"}
BY_REF = {}
for _ref,_gers in CHOSEN.items():
    _rec = PHASE1["records"][_ref]
    _c = next(c for c in _rec["candidates"] if c["gers"]==_gers)
    BY_REF[_ref] = {**_rec["queue"], "name": _rec["held"]["name"], "gers": _gers, "geometry": _c["geometry"], "candidate": _c,
                    "match": {"gers": _gers, "distanceM": _c["distanceM"], "areaM2": _c["areaM2"],
                              "heightM": _c["height"], "geometry": _c["geometry"]}}

def record(ref): return BY_REF[ref]

def footprint_pts(ref):
    # UTM10N metres rel polygon centroid; lobe coords in scripts use same frame
    from shapely.geometry import shape as _shape
    from shapely.ops import transform as _tr
    from pyproj import Transformer as _T
    g=_shape(BY_REF[ref]["geometry"])
    gu=_tr(_T.from_crs("EPSG:4326","EPSG:32610",always_xy=True).transform,g)
    ring=list(gu.exterior.coords)[:-1] if gu.geom_type=="Polygon" else list(max(gu.geoms,key=lambda p:p.area).exterior.coords)[:-1]
    cx,cy=gu.centroid.x,gu.centroid.y
    out=[]
    for x,y in ring:
        p=[x-cx,y-cy]
        if not out or math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>0.35: out.append(p)
    return out

def dims(pts):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return max(xs)-min(xs), max(ys)-min(ys)

class B:
    def __init__(self, ref, wall=(0.78,0.72,0.62), roof=(0.32,0.28,0.25), trim=(0.9,0.87,0.8), accent=(0.18,0.22,0.26)):
        self.ref=ref; self.pts=footprint_pts(ref)
        self.cx=sum(p[0] for p in self.pts)/len(self.pts); self.cy=sum(p[1] for p in self.pts)/len(self.pts)
        self.tris={}  # mat -> list of (a,b,c)
        self.colors={"wall":wall,"roof":roof,"trim":trim,"accent":accent,"glass":(0.16,0.24,0.3),"door":(0.3,0.2,0.13),"stone":(0.55,0.53,0.5),"brick":wall}
    def tri(self,mat,a,b,c): self.tris.setdefault(mat,[]).append((a,b,c))
    def quad(self,mat,a,b,c,d): self.tri(mat,a,b,c); self.tri(mat,a,c,d)
    def P(self,p,h): return [p[0],h,-p[1]]
    def outward(self,a,b):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        n=[dy/L,-dx/L]; mid=[(a[0]+b[0])/2,(a[1]+b[1])/2]
        if (mid[0]-self.cx)*n[0]+(mid[1]-self.cy)*n[1]<0: n=[-n[0],-n[1]]
        return n,L
    def edges(self):
        return [(self.pts[i],self.pts[(i+1)%len(self.pts)]) for i in range(len(self.pts))]
    def walls(self,h,h0=0.0,mat="wall",pts=None):
        pts=pts or self.pts
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            if math.hypot(b[0]-a[0],b[1]-a[1])<0.2: continue
            self.quad(mat,self.P(a,h0),self.P(b,h0),self.P(b,h),self.P(a,h))
    def flat_roof(self,h,mat="roof",overhang=0.25):
        # Independent review (tranche9): ear-clip triangulate the actual
        # footprint polygon. The old centroid fan left concave (U/L/H-plan)
        # roofs hollow / crossing the courtyard notch in render and model.
        pts=self._offset(overhang)
        def area2(poly): return sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
        idx=list(range(len(pts)))
        if area2(pts)<0: idx.reverse()
        def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        def in_tri(p,a,b,c):
            return cross(a,b,p)>1e-9 and cross(b,c,p)>1e-9 and cross(c,a,p)>1e-9
        guard=0
        while len(idx)>3 and guard<10000:
            guard+=1; clipped=False
            for k in range(len(idx)):
                ia,ib,ic=idx[k-1],idx[k],idx[(k+1)%len(idx)]
                a,b,c=pts[ia],pts[ib],pts[ic]
                if cross(a,b,c)<=1e-9: continue
                if any(in_tri(pts[j],a,b,c) for j in idx if j not in (ia,ib,ic)): continue
                self.tri(mat,self.P(a,h),self.P(b,h),self.P(c,h)); del idx[k]; clipped=True; break
            if not clipped: break
        if len(idx)==3:
            a,b,c=[pts[i] for i in idx]; self.tri(mat,self.P(a,h),self.P(b,h),self.P(c,h))
        elif len(idx)>3:  # fallback fan (should not happen for simple polygons)
            c=[self.cx,h,-self.cy]
            for i in range(len(pts)):
                a,b=pts[i],pts[(i+1)%len(pts)]; self.tri(mat,c,self.P(b,h),self.P(a,h))
        self.walls(h+0.35,h,mat,pts)  # parapet/fascia
    def _offset(self,d):
        out=[]
        for p in self.pts:
            vx,vy=p[0]-self.cx,p[1]-self.cy; L=math.hypot(vx,vy) or 1
            out.append([p[0]+vx/L*d,p[1]+vy/L*d])
        return out
    def _axis(self):
        # principal axis by covariance
        sxx=sum((p[0]-self.cx)**2 for p in self.pts); syy=sum((p[1]-self.cy)**2 for p in self.pts)
        sxy=sum((p[0]-self.cx)*(p[1]-self.cy) for p in self.pts)
        th=0.5*math.atan2(2*sxy,sxx-syy) if (sxx-syy or sxy) else 0
        return [math.cos(th),math.sin(th)]
    def gable_roof(self,eave,ridge,mat="roof",axis=None,hip=False):
        ax=axis or self._axis(); perp=[-ax[1],ax[0]]
        pts=self._offset(0.3)
        # ridge endpoints: centroid +/- axis * (half extent * (0.55 if hip else 0.92))
        proj=[(p[0]-self.cx)*ax[0]+(p[1]-self.cy)*ax[1] for p in pts]
        half=(max(proj)-min(proj))/2
        rl=half*(0.5 if hip else 0.9)
        r1=[self.cx-ax[0]*rl,self.cy-ax[1]*rl]; r2=[self.cx+ax[0]*rl,self.cy+ax[1]*rl]
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            # assign edge to nearer ridge end segment: quad a-b-r2-r1 may twist; use fan to ridge midpoint segment via two tris to nearest ridge pt
            def near(p): return r1 if math.hypot(p[0]-r1[0],p[1]-r1[1])<math.hypot(p[0]-r2[0],p[1]-r2[1]) else r2
            ra,rb=near(a),near(b)
            if ra is rb:
                self.tri(mat,self.P(a,eave),self.P(b,eave),self.P(ra,ridge))
            else:
                self.quad(mat,self.P(a,eave),self.P(b,eave),self.P(rb,ridge),self.P(ra,ridge))
        # gable infill triangles at ridge ends projected to footprint extremes
        if not hip:
            for r,sgn in [(r1,-1),(r2,1)]:
                end=[self.cx+ax[0]*half*sgn,self.cy+ax[1]*half*sgn]
                side=[perp[0]*half*0.0,perp[1]*half*0.0]
                # width across at end approx from pts near end
                near_pts=[p for p in self.pts if ((p[0]-self.cx)*ax[0]+(p[1]-self.cy)*ax[1])*sgn>half*0.55]
                if len(near_pts)>=2:
                    a=min(near_pts,key=lambda p:(p[0]-self.cx)*perp[0]+(p[1]-self.cy)*perp[1])
                    b=max(near_pts,key=lambda p:(p[0]-self.cx)*perp[0]+(p[1]-self.cy)*perp[1])
                    self.tri("wall",self.P(a,eave),self.P(b,eave),self.P(r,ridge))
    def face_openings(self,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None):
        a,b=self.edges()[edge_idx]; n,L=self.outward(a,b)
        for k in range(count):
            t=(k+1)/(count+1)
            cx=a[0]+(b[0]-a[0])*t+n[0]*0.06; cy=a[1]+(b[1]-a[1])*t+n[1]*0.06
            d=[(b[0]-a[0])/L,(b[1]-a[1])/L]
            m="door" if door_at is not None and k==door_at else mat
            hh0=0.05 if m=="door" else h0
            pts2=[(-w/2,hh0),(w/2,hh0),(w/2,h1)]
            if arch:
                for i in range(1,7):
                    ang=math.pi*i/6; pts2.append((w/2*math.cos(ang),h1+w/2*math.sin(ang)*0.8))
                pts2.append((-w/2,h1))
            else: pts2.append((-w/2,h1))
            # Independent review fix: openings as a single quad (arch: convex fan),
            # proud of the wall, trim expanded in BOTH dims. The old centroid-fan
            # rectangle + width-only trim rendered as bowtie/hourglass openings.
            hmid=(hh0+h1)/2
            for scale,mm,off in [(1.22,"trim",0.10),(1.0,m,0.16)]:
                cx2=a[0]+(b[0]-a[0])*t+n[0]*off; cy2=a[1]+(b[1]-a[1])*t+n[1]*off
                poly=[[cx2+d[0]*u*scale,hmid+(h-hmid)*scale,-(cy2+d[1]*u*scale)] for u,h in pts2]
                if arch:
                    cen=[sum(p[0] for p in poly)/len(poly),sum(p[1] for p in poly)/len(poly),sum(p[2] for p in poly)/len(poly)]
                    for i in range(len(poly)): self.tri(mm,cen,poly[i],poly[(i+1)%len(poly)])
                else:
                    self.quad(mm,poly[0],poly[1],poly[2],poly[3])
    def openings_all(self,stories=1,bays_per_6m=1,arch=False,front_edge=None,front_bays=None,door=True):
        for idx,(a,b) in enumerate(self.edges()):
            L=math.hypot(b[0]-a[0],b[1]-a[1])
            if L<2.2: continue
            count=front_bays if (front_edge==idx and front_bays) else max(1,int(L//(6/max(1,bays_per_6m))))
            for s in range(stories):
                h0=0.9+s*2.9; h1=h0+1.5
                self.face_openings(idx,count,h0,h1,arch=arch,door_at=(count//2 if door and s==0 and idx==front_edge else None))
    def longest_edge(self):
        return max(range(len(self.edges())),key=lambda i: math.hypot(self.edges()[i][1][0]-self.edges()[i][0][0],self.edges()[i][1][1]-self.edges()[i][0][1]))
    def box(self,mat,cx,cy,h0,h,sx,sy,yaw=0):
        cs,sn=math.cos(yaw),math.sin(yaw); corners=[]
        for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
            x,y=xs*sx/2,ys*sy/2; corners.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
        self.walls(h,h0,mat,corners)
        c=[cx,h,-cy]
        for i in range(4): self.tri(mat,c,self.P(corners[(i+1)%4],h),self.P(corners[i],h))
    def chimney(self,x=None,y=None,h=8.0):
        self.box("brick",self.cx+(x or 0),self.cy+(y or 0),h-1.6,h,0.7,0.7)
    def porch(self,edge_idx,width_frac=0.6,h=2.6,depth=1.8):
        a,b=self.edges()[edge_idx]; n,L=self.outward(a,b)
        t0,t1=(1-width_frac)/2,(1+width_frac)/2
        p=lambda t,off:[a[0]+(b[0]-a[0])*t+n[0]*off,a[1]+(b[1]-a[1])*t+n[1]*off]
        c=[p(t0,0),p(t1,0),p(t1,depth),p(t0,depth)]
        # roof slab + posts
        self.quad("roof",self.P(c[0],h),self.P(c[1],h),self.P(c[2],h-0.25),self.P(c[3],h-0.25))
        for pt in [c[2],c[3]]: self.box("trim",pt[0],pt[1],0,h-0.25,0.16,0.16)
        self.quad("stone",self.P(c[0],0.12),self.P(c[1],0.12),self.P(c[2],0.12),self.P(c[3],0.12))
    def tower(self,x,y,size,h,roof_h=None,mat="wall"):
        self.box(mat,self.cx+x,self.cy+y,0,h,size,size)
        if roof_h:
            apex=[self.cx+x,h+roof_h,-(self.cy+y)]
            cs=[[self.cx+x-size/2,self.cy+y-size/2],[self.cx+x+size/2,self.cy+y-size/2],[self.cx+x+size/2,self.cy+y+size/2],[self.cx+x-size/2,self.cy+y+size/2]]
            for i in range(4): self.tri("roof",self.P(cs[i],h),self.P(cs[(i+1)%4],h),apex)
    def write(self,path):
        buf=bytearray(); views=[]; accs=[]; mats=[]; prims=[]; total=0
        def view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data); v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            views.append(v); return len(views)-1
        for name,tris in self.tris.items():
            col=self.colors.get(name,(0.7,0.7,0.7))
            mats.append({"name":name,"pbrMetallicRoughness":{"baseColorFactor":[col[0],col[1],col[2],1],"metallicFactor":0,"roughnessFactor":0.92},"doubleSided":True})
            pos=[]; norm=[]; uv=[]; idx=[]
            for a,b,c in tris:
                ab=[b[i]-a[i] for i in range(3)]; ac=[c[i]-a[i] for i in range(3)]
                n=[ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0]]
                ln=math.sqrt(sum(v*v for v in n)) or 1; n=[v/ln for v in n]
                base=len(pos)//3
                for p in (a,b,c): pos.extend(p); norm.extend(n); uv.extend([0,0])
                idx.extend([base,base+1,base+2]); total+=1
            pv=view(struct.pack(f"<{len(pos)}f",*pos),34962); nv=view(struct.pack(f"<{len(norm)}f",*norm),34962)
            uvv=view(struct.pack(f"<{len(uv)}f",*uv),34962); iv=view(struct.pack(f"<{len(idx)}I",*idx),34963)
            xs,ys,zs=pos[0::3],pos[1::3],pos[2::3]
            accs.extend([{"bufferView":pv,"componentType":5126,"count":len(xs),"type":"VEC3","min":[min(xs),min(ys),min(zs)],"max":[max(xs),max(ys),max(zs)]},
                         {"bufferView":nv,"componentType":5126,"count":len(xs),"type":"VEC3"},
                         {"bufferView":uvv,"componentType":5126,"count":len(xs),"type":"VEC2"},
                         {"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"}])
            prims.append({"attributes":{"POSITION":len(accs)-4,"NORMAL":len(accs)-3,"TEXCOORD_0":len(accs)-2},"indices":len(accs)-1,"material":len(mats)-1})
        rec=BY_REF[self.ref]
        gltf={"asset":{"version":"2.0","generator":"manual bespoke Oregon Multnomah held rematch 2026-12-28, latest Overture 2026-12-16.0 footprint-rooted"},"scene":0,
              "scenes":[{"nodes":[0],"name":rec["name"]}],
              "nodes":[{"mesh":0,"name":rec["name"],"extras":getattr(self,"extras",None) or getattr(self,"held_extras",None) or {"nrhpRef":self.ref,"overtureBuildingId":rec.get("gers")}}],
              "meshes":[{"name":self.ref,"primitives":prims}],"materials":mats,"accessors":accs,"bufferViews":views,
              "buffers":[{"byteLength":len(buf),"uri":"data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()}]}
        path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(gltf,separators=(",",":")))
        return {"bytes":path.stat().st_size,"triangles":total}

# --- delineated-lobe helpers (decisions in each <ref>.py) ---
def volume(b,pts,eave,mat="wall",h0=0.0):
    """Walls for an explicit lobe polygon (UTM rel centroid)."""
    b.walls(eave,h0,mat,[list(p) for p in pts])
def rect_pts(cx,cy,sx,sy,yaw=0.0):
    cs,sn=math.cos(yaw),math.sin(yaw); out=[]
    for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        x,y=xs*sx/2,ys*sy/2; out.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
    return out
def roof_prism(b,cx,cy,sx,sy,eave,ridge,yaw=0.0,hip=False,mat="roof",over=0.4):
    """Gable/hip prism over rectangle; ridge along local x rotated yaw."""
    cs,sn=math.cos(yaw),math.sin(yaw)
    def T(x,y,h): return [cx+x*cs-y*sn,h,-(cy+x*sn+y*cs)]
    hx,hy=sx/2+over,sy/2+over
    rl=hx*(0.55 if hip else 0.92)
    corners=[(-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy)]
    for i in range(4):
        a,c=corners[i],corners[(i+1)%4]
        # ridge end nearer edge midpoint x
        mx=(a[0]+c[0])/2
        if abs(a[0]-c[0])<0.01:  # gable/hip end
            b.tri(mat,T(a[0],a[1],eave),T(c[0],c[1],eave),T(rl if mx>0 else -rl,0,ridge))
        else:
            b.quad(mat,T(a[0],a[1],eave),T(c[0],c[1],eave),T(rl if c[0]>0 else -rl,0,ridge),T(rl if a[0]>0 else -rl,0,ridge))
    if not hip:
        for sgn in (-1,1):
            b.tri("wall",T(sgn*(hx-over),-hy+over,eave),T(sgn*(hx-over),hy-over,eave),T(sgn*rl,0,ridge))
def flat_slab(b,pts,h,mat="roof"):
    # ear-clip via B.flat_roof logic on explicit pts: temporarily swap
    old=b.pts; ocx,ocy=b.cx,b.cy
    b.pts=[list(p) for p in pts]; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
    b.flat_roof(h,mat=mat)
    b.pts=old; b.cx,b.cy=ocx,ocy
def openings_rect(b,cx,cy,sx,sy,yaw,face,count,h0,h1,w=0.95,door_at=None,arch=False):
    """Openings on one face ('S','N','E','W' local) of a rotated rectangle."""
    cs,sn=math.cos(yaw),math.sin(yaw)
    for k in range(count):
        t=(k+1)/(count+1)
        if face in "SN":
            lx=-sx/2+sx*t; ly=(-sy/2 if face=='S' else sy/2); n=(0,-1 if face=='S' else 1); wyaw=yaw
        else:
            ly=-sy/2+sy*t; lx=(-sx/2 if face=='W' else sx/2); n=(-1 if face=='W' else 1,0); wyaw=yaw+math.pi/2
        x=cx+lx*cs-ly*sn+n[0]*cs*0.08-n[1]*sn*0.08; y=cy+lx*sn+ly*cs+n[0]*sn*0.08+n[1]*cs*0.08
        m="door" if door_at is not None and k==door_at else "glass"
        hh0=0.05 if m=="door" else h0
        b.box("trim",x,y,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=wyaw)
        b.box(m,x,y,hh0,h1,w,0.18,yaw=wyaw)
def porch_rect(b,cx,cy,sx,sy,yaw,face,width_frac=0.6,h=2.8,depth=1.9,ncols=4):
    cs,sn=math.cos(yaw),math.sin(yaw)
    # porch slab + columns along face, in local coords via boxes
    if face in "SN":
        s=-1 if face=='S' else 1; ly=s*(sy/2+depth/2); lx=0
        x=cx+lx*cs-ly*sn; y=cy+lx*sn+ly*cs
        b.box("roof",x,y,h-0.18,h,sx*width_frac,depth,yaw=yaw)
        for k in range(ncols):
            t=-width_frac/2+width_frac*(k/(ncols-1) if ncols>1 else 0.5)
            lx2=sx*t; ly2=s*(sy/2+depth-0.15)
            b.box("trim",cx+lx2*cs-ly2*sn,cy+lx2*sn+ly2*cs,0,h-0.18,0.18,0.18,yaw=yaw)
    else:
        s=-1 if face=='W' else 1; lx=s*(sx/2+depth/2); ly=0
        x=cx+lx*cs-ly*sn; y=cy+lx*sn+ly*cs
        b.box("roof",x,y,h-0.18,h,depth,sy*width_frac,yaw=yaw)
        for k in range(ncols):
            t=-width_frac/2+width_frac*(k/(ncols-1) if ncols>1 else 0.5)
            ly2=sy*t; lx2=s*(sx/2+depth-0.15)
            b.box("trim",cx+lx2*cs-ly2*sn,cy+lx2*sn+ly2*cs,0,h-0.18,0.18,0.18,yaw=yaw)
def dormer_rect(b,cx,cy,yaw,face,offset,eave,w=1.4,dist=3.4):
    cs,sn=math.cos(yaw),math.sin(yaw)
    if face in "SN":
        s=-1 if face=='S' else 1; lx,ly=offset,s*dist; wyaw=yaw
    else:
        s=-1 if face=='W' else 1; lx,ly=s*dist,offset; wyaw=yaw+math.pi/2
    x=cx+lx*cs-ly*sn; y=cy+lx*sn+ly*cs
    b.box("wall",x,y,eave-0.4,eave+1.9,w,1.5,yaw=wyaw)
    b.box("glass",x,y,eave-0.1,eave+1.55,w*0.6,1.7,yaw=wyaw)
    b.box("roof",x,y,eave+1.9,eave+2.25,w+0.3,1.8,yaw=wyaw)


def render(path,out,az=35):
    import os
    if os.environ.get("NRHP_NO_RENDER"): return  # previews are slow and the parquet build discards them
    data=json.loads(Path(path).read_text()); buf=base64.b64decode(data["buffers"][0]["uri"].split(",",1)[1])
    tris=[]
    for prim in data["meshes"][0]["primitives"]:
        pa=data["accessors"][prim["attributes"]["POSITION"]]; pv=data["bufferViews"][pa["bufferView"]]
        pos=struct.unpack_from(f"<{pa['count']*3}f",buf,pv.get("byteOffset",0))
        ia=data["accessors"][prim["indices"]]; iv=data["bufferViews"][ia["bufferView"]]
        idx=struct.unpack_from(f"<{ia['count']}I",buf,iv.get("byteOffset",0))
        col=data["materials"][prim["material"]]["pbrMetallicRoughness"].get("baseColorFactor",[0.7,0.7,0.7,1])
        for i in range(0,len(idx),3):
            tris.append(([pos[idx[i+j]*3:idx[i+j]*3+3] for j in range(3)],col))
    th=math.radians(az)
    def proj(p):
        x,y,z=p; xr=x*math.cos(th)-z*math.sin(th); zr=x*math.sin(th)+z*math.cos(th)
        return (xr-zr*0.45, y-zr*0.32, zr)
    pr=[([proj(p) for p in t],c) for t,c in tris]
    xs=[p[0] for t,c in pr for p in t]; ys=[p[1] for t,c in pr for p in t]
    s=min(820/(max(xs)-min(xs) or 1),620/(max(ys)-min(ys) or 1))
    # Independent review (tranche9): true z-buffer rasterizer. Painter sorts
    # (avg- or min-depth) let far parapet/wall triangles paint over flat
    # roofs and openings, making sound models look hollow in render2.
    import numpy as np
    W,H=900,700
    img=np.tile(np.array([238,234,222],dtype=np.uint8),(H,W,1))
    zbuf=np.full((H,W),-1e18)
    for t,c in pr:
        xy=[(40+(p[0]-min(xs))*s,660-(p[1]-min(ys))*s,p[2]) for p in t]
        (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=xy
        minx,maxx=max(0,int(min(x0,x1,x2))),min(W-1,int(max(x0,x1,x2))+1)
        miny,maxy=max(0,int(min(y0,y1,y2))),min(H-1,int(max(y0,y1,y2))+1)
        if maxx<minx or maxy<miny: continue
        gx,gy=np.meshgrid(np.arange(minx,maxx+1),np.arange(miny,maxy+1))
        den=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(den)<1e-9: continue
        a=((y1-y2)*(gx-x2)+(x2-x1)*(gy-y2))/den
        b=((y2-y0)*(gx-x2)+(x0-x2)*(gy-y2))/den
        cc=1-a-b
        inside=(a>=-0.001)&(b>=-0.001)&(cc>=-0.001)
        if not inside.any(): continue
        z=a*z0+b*z1+cc*z2
        sub=zbuf[miny:maxy+1,minx:maxx+1]
        upd=inside&(z>sub)
        if not upd.any(): continue
        sub[upd]=z[upd]
        col=np.array([int(v*255) for v in c[:3]],dtype=np.uint8)
        region=img[miny:maxy+1,minx:maxx+1]; region[upd]=col
    img=Image.fromarray(img)
    Path(out).parent.mkdir(parents=True,exist_ok=True); img.save(out)
    return out


def finish(b, out_path, render_name, az=35):
    """Write glTF to out_path and render to pipeline/manual-review/<render_name>."""
    stats = b.write(out_path)
    render(out_path, ROOT/"pipeline/manual-review"/render_name, az=az)
    print(b.ref, stats, "->", out_path, render_name)
    return stats
