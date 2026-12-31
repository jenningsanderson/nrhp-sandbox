#!/usr/bin/env python3
"""Breakers, The (71000019), Newport, Newport County, RI.
Evidence: 1893-95 Richard Morris Hunt: 'large rectangular structure (about 250 by 150 feet), steel-framed and faced with limestone, of three apparent storeys (and a fourth masked below the cornice) beneath a high decked hipped roof of tile'; 'columns, pilasters, rustication, arcades, an elaborate bracketted cornice, heavily-capped chimneys'; 'one-storey porte-cochere on the west front; slight projection of the south front has a two-storey semi-circular bay; two arms extend east... arcaded loggias at first- and second-floor levels and a balustraded, unroofed gallery at third-floor level; low kitchen wing northern extension'; balustraded grassed podium. Photo: east front loggia arches, balustrade terrace, tile hip, tall chimneys.
Match: Confident named: 39b46c7a v3 score 136.7 point-in-footprint, name 'The Breakers', area 2015.0m2; footprint in frame u-26..29 x v-19..23 includes east loggia arms and west porte-cochere, main block inset documented 250x150ft. Footprint too-big/complex flagged, main documented building modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 50 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged HELD), stage-5 judge fix, stage-9 re-judge fix (candidate; no stage-8, judge gate)."""
import json, math, sys
from pathlib import Path
REF="71000019"; NAME="Breakers, The"; GERS="39b46c7a-370b-4d67-a635-779d1f324052"
ANG=50; EAVE=15.5; TOTAL=24.1
WALL=[0.82, 0.78, 0.68]; ROOF=[0.58, 0.34, 0.26]; ACCENT=[0.10, 0.13, 0.15]; TRIM=[0.92, 0.88, 0.78]; TEXTURE="ashlar"
EXTRA={"shadow":[0.24,0.22,0.19]}  # limestone=wall/trim, tile=roof, glazing=accent, loggia shadow back wall
ANCHOR=(-71.29818680, 41.46974528)
FOOTPRINTS=[
 {'gersId': '39b46c7a-370b-4d67-a635-779d1f324052', 'version': 3, 'outline': [[-71.2978883, 41.4698975], [-71.2980484, 41.4699968], [-71.2981176, 41.469939], [-71.2982275, 41.4700109], [-71.2983094, 41.4699368], [-71.2983248, 41.4699464], [-71.2983563, 41.4699179], [-71.2984214, 41.4698589], [-71.2984738, 41.4698114], [-71.2984585, 41.4698019], [-71.2985675, 41.4697033], [-71.2984657, 41.4696402], [-71.2984837, 41.4696239], [-71.2983122, 41.4695175], [-71.2982942, 41.4695337], [-71.298204, 41.4694778], [-71.2981844, 41.4694955], [-71.2981715, 41.4694875], [-71.2980658, 41.4695831], [-71.2980787, 41.4695911], [-71.2979742, 41.4696857], [-71.2979604, 41.4696771], [-71.2978563, 41.4697713], [-71.2978702, 41.4697799], [-71.2978271, 41.4698188], [-71.297915, 41.4698733], [-71.2978883, 41.4698975]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001b0000001b97169a10d351c0707ced9925bc444002a8983913d351c0c19ceada28bc44402b97d75b14d351c0b60e0ef626bc444024d1cb2816d351c0bb21325129bc4440b8454f8017d351c0ec9799e326bc44407de5e6c017d351c0bc6f213427bc44408ec3054518d351c00a270e4526bc44404c5b125619d351c0059e205624bc44409f6dda311ad351c0dc24abc722bc4440a52daef119d351c0a10cfa7722bc44408109dcba1bd351c06129dc3c1fbc4440931ee10f1ad351c086f1892b1dbc4440e778605b1ad351c0c2f5cda21cbc4440dcbf0d8c17d351c029b3412619bc444089658e4017d351c058ef26ae19bc444054e23ac615d351c059993ad917bc44405a8b057415d351c0410fb56d18bc44405a46ea3d15d351c0be30992a18bc444097c3938213d351c08da08c4c1bbc44409708afb813d351c0107fa88f1bbc44405003610212d351c00e7338a91ebc444032607fc811d351c00e1714611ebc444016dade1310d351c0b90c497721bc4440fedc2b4e10d351c0b9686dbf21bc4440349765990fd351c0e285be0523bc4440397f130a11d351c0be61ecce24bc44401b97169a10d351c0707ced9925bc4440",-71.29818680,41.46974528)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.4])  # ~1.8m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6,shed_v_step=1.6)
    def winU(v,u,w,h0,h1,kind="rect",mat="accent"):
        s.win(((u-1.5,v),(u+1.5,v)),0.5,min(w,1.25),h0,h1,kind,mat=mat)
    def winV(u,v,w,h0,h1,kind="rect",mat="accent"):
        s.win(((u,v-1.5),(u,v+1.5)),0.5,min(w,1.25),h0,h1,kind,mat=mat)
    def cap(u0,u1,v0,v1,h,mat="roof"):
        n=max(1,int((u1-u0)/1.6))
        for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat=mat)
    def hip(u0,u1,v0,v1,eave,ridge,inset):
        # panelized hipped roof: segmented slopes along u, triangular ends
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(2,int((u1-u0)/1.6))
        for i in range(n):
            x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
            r0=a+(b-a)*i/n; r1=a+(b-a)*(i+1)/n
            s.B.roof_quad("roof",(s.T(x0,v0),eave),(s.T(x1,v0),eave),(s.T(r1,vm),ridge),(s.T(r0,vm),ridge))
            s.B.roof_quad("roof",(s.T(x1,v1),eave),(s.T(x0,v1),eave),(s.T(r0,vm),ridge),(s.T(r1,vm),ridge))
        from sculpt_lib import P
        s.B.g.triangle("roof",P(s.T(u1,v0),eave),P(s.T(u1,v1),eave),P(s.T(b,vm),ridge))
        s.B.g.triangle("roof",P(s.T(u0,v1),eave),P(s.T(u0,v0),eave),P(s.T(a,vm),ridge))
    def mansard(u0,u1,v0,v1,eave,top,inset):
        mid=(eave+top)/2; mi=inset*0.45
        for (h0,i0,h1,i1) in ((eave,0.0,mid,mi),(mid,mi,top,inset)):
            # four sloped faces, segmented along their length
            for (p,q,r,t) in (((u0+i0,v0+i0),(u1-i0,v0+i0),(u1-i1,v0+i1),(u0+i1,v0+i1)),
                              ((u1-i0,v1-i0),(u0+i0,v1-i0),(u0+i1,v1-i1),(u1-i1,v1-i1)),
                              ((u1-i0,v0+i0),(u1-i0,v1-i0),(u1-i1,v1-i1),(u1-i1,v0+i1)),
                              ((u0+i0,v1-i0),(u0+i0,v0+i0),(u0+i1,v0+i1),(u0+i1,v1-i1))):
                nn=max(2,int(math.dist(p,q)/1.6))
                for i in range(nn):
                    def mix(A,Bb,f): return (A[0]+(Bb[0]-A[0])*f,A[1]+(Bb[1]-A[1])*f)
                    s.B.roof_quad("roof",(s.T(*mix(p,q,i/nn)),h0),(s.T(*mix(p,q,(i+1)/nn)),h0),
                                  (s.T(*mix(t,r,(i+1)/nn)),h1),(s.T(*mix(t,r,i/nn)),h1))
        cap(u0+inset,u1-inset,v0+inset,v1-inset,top,mat="roof")
    def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,gmat="wall",ends=(True,True)):
        # panelized gable roof: slopes segmented both directions for painter sorting
        from sculpt_lib import P as _P
        if axis=="u":
            vm=(v0+v1)/2; nu=max(2,int((u1-u0)/1.2)); nv=8
            for i in range(nu):
                x0,x1=u0-over+(u1-u0+2*over)*i/nu,u0-over+(u1-u0+2*over)*(i+1)/nu
                for j in range(nv):
                    va,vb=v0-over+(vm-v0+over)*j/nv,v0-over+(vm-v0+over)*(j+1)/nv
                    ha,hb=eave+(ridge-eave)*j/nv,eave+(ridge-eave)*(j+1)/nv
                    s.B.roof_quad("roof",(s.T(x0,va),ha),(s.T(x1,va),ha),(s.T(x1,vb),hb),(s.T(x0,vb),hb))
                    wa,wb=v1+over-(v1+over-vm)*j/nv,v1+over-(v1+over-vm)*(j+1)/nv
                    s.B.roof_quad("roof",(s.T(x1,wa),ha),(s.T(x0,wa),ha),(s.T(x0,wb),hb),(s.T(x1,wb),hb))
            for u,keep in zip((u0,u1),ends):
                if not keep: continue
                for j in range(nv):
                    va,vb=v0+(vm-v0)*j/nv,v0+(vm-v0)*(j+1)/nv
                    ha,hb=eave+(ridge-eave)*j/nv,eave+(ridge-eave)*(j+1)/nv
                    wa,wb=v1-(v1-vm)*j/nv,v1-(v1-vm)*(j+1)/nv
                    if j<nv-1:
                        s.B.g.triangle(gmat,_P(s.T(u,va),ha),_P(s.T(u,vb),hb),_P(s.T(u,vm),ridge))
                        s.B.g.triangle(gmat,_P(s.T(u,wa),ha),_P(s.T(u,vm),ridge),_P(s.T(u,wb),hb))
                    else:
                        s.B.g.triangle(gmat,_P(s.T(u,va),ha),_P(s.T(u,wa),ha),_P(s.T(u,vm),ridge))
        else:
            um=(u0+u1)/2; nv=max(2,int((v1-v0)/1.2)); nu=8
            for i in range(nv):
                y0,y1=v0-over+(v1-v0+2*over)*i/nv,v0-over+(v1-v0+2*over)*(i+1)/nv
                for j in range(nu):
                    ua,ub=u0-over+(um-u0+over)*j/nu,u0-over+(um-u0+over)*(j+1)/nu
                    ha,hb=eave+(ridge-eave)*j/nu,eave+(ridge-eave)*(j+1)/nu
                    s.B.roof_quad("roof",(s.T(ua,y1),ha),(s.T(ua,y0),ha),(s.T(ub,y0),hb),(s.T(ub,y1),hb))
                    wa,wb=u1+over-(u1+over-um)*j/nu,u1+over-(u1+over-um)*(j+1)/nu
                    s.B.roof_quad("roof",(s.T(wa,y0),ha),(s.T(wa,y1),ha),(s.T(wb,y1),hb),(s.T(wb,y0),hb))
            for v,keep in zip((v0,v1),ends):
                if not keep: continue
                for j in range(nu):
                    ua,ub=u0+(um-u0)*j/nu,u0+(um-u0)*(j+1)/nu
                    ha,hb=eave+(ridge-eave)*j/nu,eave+(ridge-eave)*(j+1)/nu
                    wa,wb=u1-(u1-um)*j/nu,u1-(u1-um)*(j+1)/nu
                    if j<nu-1:
                        s.B.g.triangle(gmat,_P(s.T(ua,v),ha),_P(s.T(um,v),ridge),_P(s.T(ub,v),hb))
                        s.B.g.triangle(gmat,_P(s.T(wa,v),ha),_P(s.T(wb,v),hb),_P(s.T(um,v),ridge))
                    else:
                        s.B.g.triangle(gmat,_P(s.T(ua,v),ha),_P(s.T(wa,v),ha),_P(s.T(um,v),ridge))


    def rq(p,q,r,t,mat="roof",n=None):
        # grid-panelized quad p-q-r-t, each (u,v,h); small panels both ways
        nn=n or max(1,int(max(math.dist(p[:2],q[:2]),math.dist(t[:2],r[:2]))/0.9))
        mm=max(1,int(max(math.dist(p[:2],t[:2]),math.dist(q[:2],r[:2]))/0.9))
        def mix(A,B,f): return (A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,A[2]+(B[2]-A[2])*f)
        for i in range(nn):
            for j in range(mm):
                a=mix(mix(p,q,i/nn),mix(t,r,i/nn),j/mm)
                b=mix(mix(p,q,(i+1)/nn),mix(t,r,(i+1)/nn),j/mm)
                c=mix(mix(p,q,(i+1)/nn),mix(t,r,(i+1)/nn),(j+1)/mm)
                d=mix(mix(p,q,i/nn),mix(t,r,i/nn),(j+1)/mm)
                s.B.roof_quad(mat,(s.T(a[0],a[1]),a[2]),(s.T(b[0],b[1]),b[2]),
                              (s.T(c[0],c[1]),c[2]),(s.T(d[0],d[1]),d[2]))
    def braceU(u0,h0,u1,h1,v,mat="accent",w=0.20,t=0.10):
        # diagonal brace strip in the u-h plane at fixed v
        du,dh=u1-u0,h1-h0; L=math.hypot(du,dh) or 1; pu,ph=-dh/L*w/2,du/L*w/2
        for vv in (v-t,v+t):
            rq((u0-pu,vv,h0-ph),(u0+pu,vv,h0+ph),(u1+pu,vv,h1+ph),(u1-pu,vv,h1-ph),mat=mat,n=2)
    def braceV(v0,h0,v1,h1,u,mat="accent",w=0.20,t=0.10):
        # diagonal brace strip in the v-h plane at fixed u
        dv,dh=v1-v0,h1-h0; L=math.hypot(dv,dh) or 1; pv,ph=-dh/L*w/2,dv/L*w/2
        for uu in (u-t,u+t):
            rq((uu,v0-pv,h0-ph),(uu,v0+pv,h0+ph),(uu,v1+pv,h1+ph),(uu,v1-pv,h1-ph),mat=mat,n=2)
    def archU(v,u,w,h0,h1,mat="accent"):
        # wide arch void/glazing on a v=const face, proud of the wall behind
        s.win(((u-w/2-0.6,v),(u+w/2+0.6,v)),0.5,w,h0,h1,"arch",mat=mat)
    def archV(u,v,w,h0,h1,mat="accent"):
        s.win(((u,v-w/2-0.6),(u,v+w/2+0.6)),0.5,w,h0,h1,"arch",mat=mat)

    def panelU(v,u,w,h0,h1,mat="accent",arch=False):
        # Explicit proud panel on a v=const face. (Builder.poly offsets away
        # from the footprint centroid, which buries panels on inner/recessed
        # faces; these fans sit exactly where specified, panelized by fan.)
        from sculpt_lib import P as _P
        if arch:
            r=w/2; spring=h1-r; o=[(u-r,h0),(u+r,h0),(u+r,spring)]
            o+=[(u+r*math.cos(math.pi*i/10),spring+r*math.sin(math.pi*i/10)) for i in range(1,10)]
            o.append((u-r,spring))
        else:
            o=[(u-w/2,h0),(u+w/2,h0),(u+w/2,h1),(u-w/2,h1)]
        cu=sum(q[0] for q in o)/len(o); ch=sum(q[1] for q in o)/len(o)
        for i in range(len(o)):
            a,b=o[i],o[(i+1)%len(o)]
            s.B.g.triangle(mat,_P(s.T(cu,v),ch),_P(s.T(a[0],v),a[1]),_P(s.T(b[0],v),b[1]))
    def panelV(u,v,w,h0,h1,mat="accent",arch=False):
        from sculpt_lib import P as _P
        if arch:
            r=w/2; spring=h1-r; o=[(v-r,h0),(v+r,h0),(v+r,spring)]
            o+=[(v+r*math.cos(math.pi*i/10),spring+r*math.sin(math.pi*i/10)) for i in range(1,10)]
            o.append((v-r,spring))
        else:
            o=[(v-w/2,h0),(v+w/2,h0),(v+w/2,h1),(v-w/2,h1)]
        cv=sum(q[0] for q in o)/len(o); ch=sum(q[1] for q in o)/len(o)
        for i in range(len(o)):
            a,b=o[i],o[(i+1)%len(o)]
            s.B.g.triangle(mat,_P(s.T(u,cv),ch),_P(s.T(u,a[0]),a[1]),_P(s.T(u,b[0]),b[1]))
    def discU(v,u,hc,r,mat):
        from sculpt_lib import P as _P
        for i in range(20):
            a1,a2=2*math.pi*i/20,2*math.pi*(i+1)/20
            s.B.g.triangle(mat,_P(s.T(u,v),hc),
                           _P(s.T(u+r*math.cos(a1),v),hc+r*math.sin(a1)),
                           _P(s.T(u+r*math.cos(a2),v),hc+r*math.sin(a2)))
    def discV(u,v,hc,r,mat):
        from sculpt_lib import P as _P
        for i in range(20):
            a1,a2=2*math.pi*i/20,2*math.pi*(i+1)/20
            s.B.g.triangle(mat,_P(s.T(u,v),hc),
                           _P(s.T(u,v+r*math.cos(a1)),hc+r*math.sin(a1)),
                           _P(s.T(u,v+r*math.cos(a2)),hc+r*math.sin(a2)))

    # u NE along fronts, v NW (west entrance v~21, east loggia arms v~-19)
    # Footprint is too-big (2015m2 incl. arms/porte-cochere); the documented
    # ~250x150ft main block is inset within it, arms/terrace in the remainder.
    s.walls(-25,27,-8,21,0,15.5)                       # main palazzo block (inset)
    hip(-25,27,-8,21,15.5,22.0,10.0)                    # high decked hipped tile roof
    cap(-15,17,2,11,22.0,mat="roof")
    # East arms + centre as OPEN two-storey arcaded loggias: cheek walls and
    # a recessed back wall, columns/spandrels in front, balustraded gallery
    # deck at third-floor level spanning arms and centre -- not solid blocks.
    for cu in (-19,21):
        s.seg((cu-6,-19),(cu-6,-8),0,11.3)             # arm cheek walls
        s.seg((cu+6,-19),(cu+6,-8),0,11.3)
        s.seg((cu-6,-19),(cu+6,-19),10.8,11.3,mat="trim")  # entablature
    s.seg((-25,-13),(27,-13),0,11.3,mat="shadow")       # recessed shadowed loggia back wall
    for u in range(-24,28,4):                           # dark arch voids, explicit proud of back wall
        for (h0,h1) in ((0.85,5.0),(5.85,10.5)):        # (archU outward offset buried them behind it)
            panelU(-13.34,u,3.15,h0-0.12,h1+0.14,mat="trim",arch=True)
            panelU(-13.50,u,2.80,h0,h1,mat="accent",arch=True)
    for u in [x*3.25-24.4 for x in range(17)]:          # loggia columns, 2 levels
        s.column(u,-18.6,0.8,5.2,r=0.30,mat="trim")
        s.column(u,-18.6,5.65,10.8,r=0.27,mat="trim")
    s.box(-25.3,27.3,-19.1,-18.1,5.2,5.65,mat="trim")   # spandrel bands
    s.box(-25.3,27.3,-19.1,-18.1,10.8,11.3,mat="trim")
    # Unroofed balustraded gallery (stage-9): NO pale deck slab. Thin
    # perimeter walkway (east + back strips) and arm-top terraces, set back
    # behind a thin balustrade; the centre between the arms is an open dark
    # void (shadow deck recessed 0.8m below walkway level) so iso reads
    # unroofed gallery, not a roof. Chunky balusters/newels, open gaps.
    for i in range(18):
        ua,ub=-25.2+52.4*i/18,-25.2+52.4*(i+1)/18
        s.box(ua,ub,-18.70,-16.40,11.32,11.50,mat="wall")     # east walkway strip
        s.box(ua,ub,-10.60,-8.10,11.32,11.50,mat="wall")      # back walkway strip
        s.box(ua,ub,-19.00,-18.70,11.05,11.32,mat="accent")   # thin shadow fascia, set back
        s.box(ua,ub,-18.82,-18.44,12.45,12.68,mat="trim")     # thin top rail, set back
        s.box(ua,ub,-18.78,-18.48,11.55,11.75,mat="trim")     # bottom rail
    for (a,b) in ((-25.2,-13.0),(15.0,27.2)):                 # arm-top terraces only
        for i in range(6):
            ua,ub=a+(b-a)*i/6,a+(b-a)*(i+1)/6
            s.box(ua,ub,-16.40,-10.60,11.32,11.50,mat="wall")
        for vv in (-15.2,-13.5,-11.8):                        # deck joints break the slab read
            s.box(a,b,vv-0.07,vv+0.07,11.50,11.56,mat="accent")
    for i in range(14):                                       # recessed dark void floor
        ua,ub=-13.0+28.0*i/14,-13.0+28.0*(i+1)/14
        s.box(ua,ub,-16.40,-10.60,10.45,10.62,mat="shadow")
    s.box(-13.2,15.2,-16.62,-16.38,10.62,11.32,mat="shadow")  # void edge beams
    s.box(-13.2,15.2,-10.62,-10.38,10.62,11.32,mat="shadow")
    for u in [x*1.15-24.8 for x in range(46)]:
        s.box(u-0.11,u+0.11,-18.74,-18.52,11.75,12.45,mat="trim")  # balusters, open gaps
    for u in (-24.8,-18.3,-11.8,-5.3,1.2,7.7,14.2,20.7,26.8):
        s.box(u-0.24,u+0.24,-18.88,-18.38,11.50,12.88,mat="trim")  # newel posts
    for uu in (-25.0,-13.0,15.0,27.0):                        # side + inner-void balustrades
        for i in range(6):
            va,vb=-18.6+10.4*i/6,-18.6+10.4*(i+1)/6
            s.box(uu-0.19,uu+0.19,va,vb,12.45,12.68,mat="trim")
            s.box(uu-0.11,uu+0.11,(va+vb)/2-0.11,(va+vb)/2+0.11,11.75,12.45,mat="trim")
    # Arm end walls fenestrated (stage-9): outer ends + inner cheeks facing
    # the gallery void, explicit proud panels, two levels, arch below.
    for uu,sgn in ((-25.18,-1),(27.18,1),(-12.82,1),(14.82,-1)):
        s.box(uu-0.22,uu+0.22,-19.1,-7.9,10.85,11.35,mat="trim")  # end cornice
        for vv in (-16.2,-13.5,-10.8):
            panelV(uu,vv,2.05,1.05,4.95,mat="trim",arch=True)
            panelV(uu+sgn*0.14,vv,1.78,1.20,4.80,mat="accent",arch=True)
            panelV(uu,vv,1.85,5.95,10.35,mat="trim")
            panelV(uu+sgn*0.14,vv,1.58,6.10,10.20,mat="accent")
    # west porte-cochere: columns, arch void, entablature, balustrade
    s.seg((-6,21),(-6,24.5),0,5.2); s.seg((8,21),(8,24.5),0,5.2)
    archU(23.6,1,3.6,0.6,4.6)
    for u in (-5,-1.7,1.7,5,7.4): s.column(u,24.2,0,5.2,r=0.32,mat="trim")
    s.box(-6.5,8.5,20.8,25.0,5.2,5.6,mat="trim")
    s.box(-6.5,8.5,24.7,24.95,6.25,6.45,mat="trim")
    for u in [x*1.25-6 for x in range(12)]:
        s.box(u-0.06,u+0.06,24.75,24.9,5.6,6.25,mat="trim")
    # south two-storey semicircular bay (u+ end)
    s.cyl(27.5,2,3.2,0,11.3,mat="wall",seg=14)
    s.cyl(27.5,2,3.45,5.2,5.65,mat="trim",seg=14)
    s.cyl(27.5,2,3.45,11.3,11.75,mat="trim",seg=14)
    for a in (-0.85,-0.42,0,0.42,0.85):                 # bay windows on tangents
        cu,cv=27.5+3.35*math.cos(a),2+3.35*math.sin(a)
        du,dv=-math.sin(a),math.cos(a)
        s.win(((cu-du*1.1,cv-dv*1.1),(cu+du*1.1,cv+dv*1.1)),0.5,1.15,1.2,4.6,"arch")
        s.win(((cu-du*1.1,cv-dv*1.1),(cu+du*1.1,cv+dv*1.1)),0.5,1.15,6.0,10.4,"rect")
    s.box(-28,30,-21,24,0,0.8,mat="trim")               # balustraded podium

    bays=[-21,-15,-9,-3,3,9,15,21]
    for u in bays:  # west front: rusticated arch, paired piano-nobile + attic
        archU(21.12,u,2.0,1.2,4.6)
        for du in (-0.55,0.55):
            winU(21.08,u+du,1.0,6.0,10.6); winU(21.08,u+du,0.95,11.8,14.6)
    for u in bays:  # east sea front above the loggia gallery
        for du in (-0.55,0.55):
            winU(-8.08,u+du,1.0,6.0,10.6); winU(-8.08,u+du,0.95,11.8,14.6)
    for v in (-2,5,12,18):  # end elevations
        archV(27.12,v,1.9,1.2,4.6); archV(-25.12,v,1.9,1.2,4.6)
        for dv in (-0.5,0.5):
            winV(27.08,v+dv,0.95,6.0,10.6); winV(-25.08,v+dv,0.95,6.0,10.6)
            winV(27.08,v+dv,0.9,11.8,14.6); winV(-25.08,v+dv,0.9,11.8,14.6)
    # rusticated ground storey: coursed bands + string courses + cornice
    for h in (1.7,2.6,3.5,4.4):
        s.band(-25,27,-8,21,h,h+0.22,mat="trim",off=0.17)
    s.band(-25,27,-8,21,5.2,5.65,mat="trim",off=0.24)
    s.band(-25,27,-8,21,11.0,11.45,mat="trim",off=0.24)
    s.band(-25,27,-8,21,14.9,15.7,mat="trim",off=0.40)  # bracketed cornice
    for u in range(-24,28,2):                           # cornice brackets/dentils
        s.box(u-0.15,u+0.15,20.85,21.5,14.3,14.95,mat="trim")
        s.box(u-0.15,u+0.15,-8.5,-7.85,14.3,14.95,mat="trim")
    for u in (-18,-6,6,18):                             # heavily capped chimneys
        s.box(u-1.0,u+1.0,5.0,7.0,19.5,23.6,mat="wall")
        s.box(u-1.25,u+1.25,4.75,7.25,23.6,24.0,mat="trim")
        s.box(u-0.8,u+0.8,5.2,6.8,24.0,24.35,mat="accent")
    for v in range(-6,21,2):                           # end-front cornice brackets
        s.box(26.85,27.5,v-0.15,v+0.15,14.3,14.95,mat="trim")
        s.box(-25.5,-24.85,v-0.15,v+0.15,14.3,14.95,mat="trim")
    for u in range(-26,30,2): s.box(u-0.09,u+0.09,-20.7,-20.45,0.8,1.75,mat="trim")
    s.box(-27,29,-20.75,-20.4,1.75,1.95,mat="trim")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three apparent storeys + fourth masked below cornice, high decked hipped tile roof; eave 15.5m, ridge 20.5m; Overture h13.7 is below documented 4-storey palazzo scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # Deterministic exact candidate: catch_value_error + set_bm_root stop
    # write_model's out-of-tree path-reporting crash (file already written)
    # from aborting before the explicit palette below is applied, so a
    # rerun reproduces candidate.gltf byte-for-byte, palette included.
    geom=build().B.g
    ranges={}
    if EXTRA:  # signature colours beyond wall/roof/trim/accent (e.g. clock)
        acc=geom.materials.setdefault("accent",{"positions":[],"normals":[],"uvs":[],"indices":[]})
        for name in EXTRA:
            b=geom.materials.pop(name,None)
            if not b: continue
            start=len(acc["indices"])//3; off=len(acc["positions"])//3
            acc["positions"]+=b["positions"]; acc["normals"]+=b["normals"]; acc["uvs"]+=b["uvs"]
            acc["indices"]+=[i+off for i in b["indices"]]
            ranges[name]=(start,len(acc["indices"])//3)
    res=write_model(SPEC,geom,HERE,"candidate",stage=9,
                    texture_from_stage=3,wall_color_from_stage=3,
                    catch_value_error=True,set_bm_root=True)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    if ranges:  # split merged signature triangles into their own material
        import base64,struct
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        acc_idx=[i for i,m in enumerate(d["materials"]) if m["name"]=="accent"][0]
        prim=[pr for pr in d["meshes"][0]["primitives"] if pr["material"]==acc_idx][0]
        ia=d["accessors"][prim["indices"]]; bv=d["bufferViews"][ia["bufferView"]]
        off=bv.get("byteOffset",0)+ia.get("byteOffset",0)
        idx=list(struct.unpack_from(f"<{ia['count']}I",buf,off))
        keep=idx[:]
        for name,(a,b) in sorted(ranges.items(),key=lambda kv:-kv[1][0]):
            del keep[a*3:b*3]
        def add_indices(data):
            while len(buf)%4: buf.append(0)
            o=len(buf); buf.extend(struct.pack(f"<{len(data)}I",*data))
            d["bufferViews"].append({"buffer":0,"byteOffset":o,"byteLength":4*len(data),"target":34963})
            d["accessors"].append({"bufferView":len(d["bufferViews"])-1,"componentType":5125,
                                   "count":len(data),"type":"SCALAR"})
            return len(d["accessors"])-1
        prim["indices"]=add_indices(keep)
        for name,(a,b) in ranges.items():
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name]+[1],
                                        "roughnessFactor":0.6,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append(
                {"attributes":dict(prim["attributes"]),
                 "indices":add_indices(idx[a*3:b*3]),"material":len(d["materials"])-1})
        d["buffers"][0]["byteLength"]=len(buf)
        d["buffers"][0]["uri"]=("data:application/octet-stream;base64,"
                                +base64.b64encode(bytes(buf)).decode())
    d.setdefault("extras",{})["stage"]=9
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
