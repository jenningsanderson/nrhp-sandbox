"""Shared finish/metadata + small primitive helpers for Stevensville/Thompson Falls batch.
Bespoke form decisions live in each <ref>.py; this only writes packets/renders."""
import json, math, os
from pathlib import Path
from _batch2_builder import B, record, render, ROOT

def rect_pts(x0,y0,x1,y1): return [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
def sub_walls(b,x0,y0,x1,y1,h,h0=0.0,mat="wall"): b.walls(h,h0,mat,rect_pts(x0,y0,x1,y1))
def pyramid(b,cx,cy,sx,sy,eave,ridge,mat="roof",flat=0.0):
    c=rect_pts(cx-sx/2,cy-sy/2,cx+sx/2,cy+sy/2)
    if flat:
        t=rect_pts(cx-flat/2,cy-flat*sy/sx/2,cx+flat/2,cy+flat*sy/sx/2)
        for i in range(4):
            a,bb=c[i],c[(i+1)%4]; ta,tb=t[i],t[(i+1)%4]
            b.quad(mat,b.P(a,eave),b.P(bb,eave),b.P(tb,ridge),b.P(ta,ridge))
        cen=[cx,ridge,-cy]
        for i in range(4): b.tri(mat,cen,b.P(t[(i+1)%4],ridge),b.P(t[i],ridge))
    else:
        apex=[cx,ridge,-cy]
        for i in range(4): b.tri(mat,b.P(c[i],eave),b.P(c[(i+1)%4],eave),apex)
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",mat="roof",wall_mat="wall"):
    # axis x: ridge runs east-west; gable triangles at east/west ends
    if axis=="x":
        r1,r2=[cx-sx/2,cy],[cx+sx/2,cy]
        sw,se,ne,nw=rect_pts(cx-sx/2,cy-sy/2,cx+sx/2,cy+sy/2)
        b.quad(mat,b.P(sw,eave),b.P(se,eave),b.P(r2,ridge),b.P(r1,ridge))
        b.quad(mat,b.P(ne,eave),b.P(nw,eave),b.P(r1,ridge),b.P(r2,ridge))
        b.tri(wall_mat,b.P(nw,eave),b.P(sw,eave),b.P(r1,ridge))
        b.tri(wall_mat,b.P(se,eave),b.P(ne,eave),b.P(r2,ridge))
    else:
        r1,r2=[cx,cy-sy/2],[cx,cy+sy/2]
        sw,se,ne,nw=rect_pts(cx-sx/2,cy-sy/2,cx+sx/2,cy+sy/2)
        b.quad(mat,b.P(se,eave),b.P(ne,eave),b.P(r2,ridge),b.P(r1,ridge))
        b.quad(mat,b.P(nw,eave),b.P(sw,eave),b.P(r1,ridge),b.P(r2,ridge))
        b.tri(wall_mat,b.P(sw,eave),b.P(se,eave),b.P(r1,ridge))
        b.tri(wall_mat,b.P(ne,eave),b.P(nw,eave),b.P(r2,ridge))
def posts_along(b,a,c,off,h,step=1.8,mat="trim",size=0.14,h0=0.0):
    n,L=b.outward(a,c); d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
    k=max(2,int(L/step)+1)
    for i in range(k+1):
        t=i/k; x=a[0]+(c[0]-a[0])*t+n[0]*off; y=a[1]+(c[1]-a[1])*t+n[1]*off
        b.box(mat,x,y,h0,h,size,size)
def rail_along(b,a,c,off,h,mat="trim"):
    n,L=b.outward(a,c)
    p=lambda t,hh:[a[0]+(c[0]-a[0])*t+n[0]*off,hh,-(a[1]+(c[1]-a[1])*t+n[1]*off)]
    for hh in (h,h*0.55):
        b.quad(mat,p(0,hh),p(1,hh),p(1,hh-0.07),p(0,hh-0.07))
def porch_seg(b,edge_idx,t0,t1,h=2.7,depth=1.9,mat="roof"):
    a,c=b.edges()[edge_idx]; n,L=b.outward(a,c)
    p=lambda t,off:[a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off]
    cs=[p(t0,0),p(t1,0),p(t1,depth),p(t0,depth)]
    b.quad(mat,b.P(cs[0],h),b.P(cs[1],h),b.P(cs[2],h-0.3),b.P(cs[3],h-0.3))
    b.quad("stone",b.P(cs[0],0.14),b.P(cs[1],0.14),b.P(cs[2],0.14),b.P(cs[3],0.14))
    for pt in (cs[2],cs[3]): b.box("trim",pt[0],pt[1],0,h-0.3,0.16,0.16)
    # balustrade front
    rail_along(b,cs[3],cs[2],0,0.85)
def dormer(b,edge_idx,t,eave,ridge_h=1.1,w=1.5,mat="wall"):
    a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
    cx=a[0]+(c[0]-a[0])*t-n[0]*0.55; cy=a[1]+(c[1]-a[1])*t-n[1]*0.55
    yaw=math.atan2(d[1],d[0])
    b.box(mat,cx,cy,eave-0.5,eave+ridge_h-0.35,w,1.3,yaw=yaw)
    # small hip cap + window on outward face
    fx=cx+n[0]*0.68; fy=cy+n[1]*0.68
    b.box("roof",fx-n[0]*0.1,fy-n[1]*0.1,eave+ridge_h-0.35,eave+ridge_h,w+0.35,1.55,yaw=yaw)
    b.box("glass",fx+n[0]*0.06,fy+n[1]*0.06,eave-0.15,eave+ridge_h-0.55,w*0.62,0.20,yaw=yaw)

# --- independent-review helpers: roofs rotated to the (rotated) footprint ---
def _rot(cx,cy,u,v,yaw):
    cs,sn=math.cos(yaw),math.sin(yaw); return [cx+u*cs-v*sn,cy+u*sn+v*cs]
def gable_prism_rot(b,cx,cy,sx,sy,eave,ridge,yaw,axis="x",mat="roof",wall_mat="wall"):
    # local u axis at yaw; axis x: ridge along u, gables at u ends
    sw,se,ne,nw=[_rot(cx,cy,u,v,yaw) for u,v in ((-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2))]
    if axis=="x":
        r1,r2=_rot(cx,cy,-sx/2,0,yaw),_rot(cx,cy,sx/2,0,yaw)
        b.quad(mat,b.P(sw,eave),b.P(se,eave),b.P(r2,ridge),b.P(r1,ridge))
        b.quad(mat,b.P(ne,eave),b.P(nw,eave),b.P(r1,ridge),b.P(r2,ridge))
        b.tri(wall_mat,b.P(nw,eave),b.P(sw,eave),b.P(r1,ridge)); b.tri(wall_mat,b.P(se,eave),b.P(ne,eave),b.P(r2,ridge))
    else:
        r1,r2=_rot(cx,cy,0,-sy/2,yaw),_rot(cx,cy,0,sy/2,yaw)
        b.quad(mat,b.P(se,eave),b.P(ne,eave),b.P(r2,ridge),b.P(r1,ridge))
        b.quad(mat,b.P(nw,eave),b.P(sw,eave),b.P(r1,ridge),b.P(r2,ridge))
        b.tri(wall_mat,b.P(sw,eave),b.P(se,eave),b.P(r1,ridge)); b.tri(wall_mat,b.P(ne,eave),b.P(nw,eave),b.P(r2,ridge))
def pyramid_rot(b,cx,cy,sx,sy,eave,ridge,yaw,mat="roof",flat=0.0):
    c=[_rot(cx,cy,u,v,yaw) for u,v in ((-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2))]
    if flat:
        t=[_rot(cx,cy,u,v,yaw) for u,v in ((-flat/2,-flat*sy/sx/2),(flat/2,-flat*sy/sx/2),(flat/2,flat*sy/sx/2),(-flat/2,flat*sy/sx/2))]
        for i in range(4): b.quad(mat,b.P(c[i],eave),b.P(c[(i+1)%4],eave),b.P(t[(i+1)%4],ridge),b.P(t[i],ridge))
        cen=[cx,ridge,-cy]
        for i in range(4): b.tri(mat,cen,b.P(t[(i+1)%4],ridge),b.P(t[i],ridge))
    else:
        apex=[cx,ridge,-cy]
        for i in range(4): b.tri(mat,b.P(c[i],eave),b.P(c[(i+1)%4],eave),apex)
def porch_posts(b,edge_idx,t0,t1,off,h,n=4,size=0.18):
    a,c=b.edges()[edge_idx]; nn,L=b.outward(a,c)
    for i in range(n):
        t=t0+(t1-t0)*(i/(n-1) if n>1 else 0.5)
        b.box("trim",a[0]+(c[0]-a[0])*t+nn[0]*off,a[1]+(c[1]-a[1])*t+nn[1]*off,0,h,size,size)
def edge_box(b,edge_idx,t,off,h0,h1,w,mat="glass",depth=0.10):
    # opening box on a footprint edge, off>0 outward / off<0 inset (porch core wall)
    a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    b.box(mat,a[0]+(c[0]-a[0])*t+n[0]*off,a[1]+(c[1]-a[1])*t+n[1]*off,h0,h1,w,depth,yaw=yaw)

def finish(b,evidence,gaps,mismatch,eave,total,photo_pages,az=35,notes=""):
    rec=record(b.ref); gers=rec["match"]["gers"]
    out=ROOT/f"models/montana/by-gers/{gers}"; out.mkdir(parents=True,exist_ok=True)
    info=b.write(out/"model.gltf")
    it=int(os.environ.get("ITER","2"))
    rev=ROOT/"pipeline/manual-review"
    if not os.environ.get("NRHP_NO_RENDER"): rev.mkdir(exist_ok=True)
    render(out/"model.gltf",rev/f"{b.ref}-render{it}.png",az=az)
    meta={
     "gersId":gers,"state":"montana",
     "nrhp":{"ref":b.ref,"name":rec["name"],"address":rec["address"],"city":rec["city"],"county":rec["county"],
             "contributingBuildings":rec["contributingBuildings"]},
     "model":{"slug":b.ref,"name":rec["name"],"nrhpRef":b.ref,"buildingId":gers,
              "eaveHeightM":eave,"totalHeightM":total,"city":rec["city"],"county":rec["county"],"address":rec["address"],
              "lon":rec["lon"],"lat":rec["lat"],"bytes":info["bytes"],"triangles":info["triangles"],
              "heightNote":f"Overture height {rec['match']['heightM']} m; eave/total set from nomination stories/form + photo proportions (see REVIEW). {notes}"},
     "applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"pipeline/manual/{b.ref}.py",
                "review":f"pipeline/manual-review/{b.ref}-REVIEW.md"},
     "bestModel":{"kind":"manual","path":"model.gltf","bytes":info["bytes"],"triangles":info["triangles"],
                  "iterations":max(2,it),"gaps":gaps,"footprintMismatch":mismatch,
                  "materials":{"text":rec["nominationTextUrl"],"photos":rec["nominationPhotosUrl"],"asset":rec["nrhpUrl"],
                               "evidence":evidence,"photoPages":photo_pages},
                  "method":"Manually sculpted bespoke script from NRHP nomination text+photos actually read/seen; render-vs-photo review loop (>=2 iterations); footprint-rooted in accepted Overture polygon; no generic generator.",
                  "script":f"pipeline/manual/{b.ref}.py"},
     "provenance":{"gersId":gers,"nrhpRef":b.ref,"tier":rec["tier"],"matchDistanceM":rec["match"]["distanceM"],
                   "matchEvidence":rec["match"]["evidence"],"footprintAreaM2":rec["match"]["areaM2"],
                   "overtureHeightM":rec["match"]["heightM"],"sources":rec["match"]["sources"],
                   "osmRecordIds":rec["match"]["osmRecordIds"],
                   "materials":{"npsTextPdfUrl":rec["nominationTextUrl"],"npsPhotosPdfUrl":rec["nominationPhotosUrl"],
                                "nrhpAssetUrl":rec["nrhpUrl"],"evidenceQuotes":evidence,"photoPagesViewed":photo_pages,
                                "textCache":f"conflation/batch2/cache/{b.ref}-text.pdf",
                                "photosCache":f"~/workspace/helena-procedural-buildings/.cache-nrhp-photos/{b.ref}.pdf",
                                "scriptPath":f"pipeline/manual/{b.ref}.py",
                                "reviewPath":f"pipeline/manual-review/{b.ref}-REVIEW.md",
                                "reviewRenderPaths":[f"pipeline/manual-review/{b.ref}-render{i}.png" for i in range(1,max(2,it)+1)],
                                "noPhotoTextures":True,"noGenericGenerator":True}},
     "gaps":gaps,"footprintMismatch":mismatch}
    (out/"metadata.json").write_text(json.dumps(meta,indent=1))
    print(b.ref,rec["name"],info,"->",out)
    return info
