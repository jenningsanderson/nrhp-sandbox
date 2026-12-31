#!/usr/bin/env python3
"""Baldwin, Charles H., House (71000018), Newport, Newport County, RI.
Evidence: 1877-78 Potter & Robinson Queen Anne/shingle: 'large, irregularly rectangular house, about eighty by sixty feet, two-and-one-half storeys high under steep, many-gabled roofs'; 'faced with brick, clapboards and shingles, in that order from the ground floor upwards'; 'towering, pilastered chimneys'; 'long and deep porch, with turned columns on brick pedestals, which stretches across the front... breaks forward into a porte-cochere'; half-timbered/panelled walls, window mullioning. Photo: steep cross-gables, projecting bay, porch across front, tall chimney.
Match: Confident: top candidate 3dc71e24 v3 score 90.0 point-in-footprint, area 410.7m2 (24x24m incl. porch/service wing vs documented 80x60ft=24.4x18.3m main), margin over next (24.7).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 89 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged HELD), stage-5 judge fix, stage-9 re-judge fix, stage-10 final fix (candidate)."""
import json, math, sys
from pathlib import Path
REF="71000018"; NAME="Baldwin, Charles H., House"; GERS="3dc71e24-5de1-4135-9c43-8891a7906bb4"
ANG=89; EAVE=8.0; TOTAL=13.5
WALL=[0.66, 0.55, 0.41]; ROOF=[0.29, 0.26, 0.24]; ACCENT=[0.10, 0.11, 0.12]; TRIM=[0.85, 0.78, 0.66]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.28,0.20],"shingle":[0.47,0.39,0.30]}  # brick tier/chimneys, shingled gables/upper tier distinct from roof
ANCHOR=(-71.30789868, 41.47896816)
FOOTPRINTS=[
 {'gersId': '3dc71e24-5de1-4135-9c43-8891a7906bb4', 'version': 3, 'outline': [[-71.3078207, 41.4788674], [-71.3078204, 41.4788753], [-71.3077861, 41.478875], [-71.3077857, 41.4789008], [-71.30782, 41.4789011], [-71.3078199, 41.4789071], [-71.3078412, 41.4789072], [-71.3078407, 41.4789381], [-71.3077703, 41.4789375], [-71.307769, 41.4790239], [-71.3078146, 41.4790243], [-71.3078141, 41.4790539], [-71.3078844, 41.4790545], [-71.307884, 41.4790852], [-71.3079976, 41.4790862], [-71.3079979, 41.4790696], [-71.3080064, 41.4790697], [-71.3080072, 41.4790201], [-71.308061, 41.4790206], [-71.308062, 41.4789578], [-71.3080074, 41.4789573], [-71.308008, 41.4789173], [-71.3079745, 41.478917], [-71.3079752, 41.4788689], [-71.3078207, 41.4788674]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001900000009e29755b3d351c06e0fe7864bbd4440aac25554b3d351c05c2e2cc94bbd4440756a78c4b2d351c09eefa7c64bbd44404bebcac2b2d351c09d03159f4cbd44408143a852b3d351c05c4299a14cbd4440b6e33c52b3d351c03e29eed34cbd4440219793abb3d351c0d3e8c4d44cbd44402db87aa9b3d351c07927fad74dbd4440874b3382b2d351c0fca9f1d24dbd44403f6ebf7cb2d351c04e40b8a750bd4440ce0e023cb3d351c0a13e13ab50bd4440da2fe939b3d351c0b8c260a351bd4440b63cc560b4d351c0354069a851bd44408cbd175fb4d351c0b2fff0a952bd4440c6cf903bb6d351c0827b54b252bd444026efd23cb6d351c00041142752bd44405bbd7960b6d351c09400eb2752bd4440afbbd463b6d351c036d0d78750bd4440130b7c45b7d351c01e8e098c50bd4440fcc8ad49b7d351c002953b7d4ebd4440437bab64b6d351c019d709794ebd444002ba2f67b6d351c08b7e7e294dbd44402060addab5d351c0cd3ffa264dbd4440a9fe9cddb5d351c027497c934bbd444009e29755b3d351c06e0fe7864bbd4440",-71.30789868,41.47896816)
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
    def tri_fill(mat,a,b,c):
        # REAL filled triangle a/b/c in (u,v,h), barycentric-grid panelized
        # (~0.9m panels). Stage-10: the old gable-end fans joined slope-edge
        # points to the apex -- collinear slivers that left the gable
        # interior open (white see-through hole beside the chimneys,
        # sash floating over background, valley flashing floating).
        from sculpt_lib import P as _P
        n=max(2,int(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/0.9))
        def pt(i,j):
            return _P(s.T(a[0]+(b[0]-a[0])*i/n+(c[0]-a[0])*j/n,
                          a[1]+(b[1]-a[1])*i/n+(c[1]-a[1])*j/n),
                      a[2]+(b[2]-a[2])*i/n+(c[2]-a[2])*j/n)
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat,pt(i,j),pt(i+1,j),pt(i,j+1))
                if i+j<n-1:
                    s.B.g.triangle(mat,pt(i+1,j),pt(i+1,j+1),pt(i,j+1))
    def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,gmat="wall",ends=(True,True)):
        # panelized gable roof: slopes segmented both directions for painter sorting
        from sculpt_lib import P as _P
        if axis=="u":
            vm=(v0+v1)/2; nu=max(2,int((u1-u0)/1.0)); nv=10
            for i in range(nu):
                x0,x1=u0-over+(u1-u0+2*over)*i/nu,u0-over+(u1-u0+2*over)*(i+1)/nu
                for j in range(nv):
                    va,vb=v0-over+(vm-v0+over)*j/nv,v0-over+(vm-v0+over)*(j+1)/nv
                    ha,hb=eave+(ridge-eave)*j/nv,eave+(ridge-eave)*(j+1)/nv
                    s.B.roof_quad("roof",(s.T(x0,va),ha),(s.T(x1,va),ha),(s.T(x1,vb),hb),(s.T(x0,vb),hb))
                    wa,wb=v1+over-(v1+over-vm)*j/nv,v1+over-(v1+over-vm)*(j+1)/nv
                    s.B.roof_quad("roof",(s.T(x1,wa),ha),(s.T(x0,wa),ha),(s.T(x0,wb),hb),(s.T(x1,wb),hb))
            for u,keep in zip((u0,u1),ends):
                if keep: tri_fill(gmat,(u,v0,eave),(u,v1,eave),(u,vm,ridge))
        else:
            um=(u0+u1)/2; nv=max(2,int((v1-v0)/1.0)); nu=10
            for i in range(nv):
                y0,y1=v0-over+(v1-v0+2*over)*i/nv,v0-over+(v1-v0+2*over)*(i+1)/nv
                for j in range(nu):
                    ua,ub=u0-over+(um-u0+over)*j/nu,u0-over+(um-u0+over)*(j+1)/nu
                    ha,hb=eave+(ridge-eave)*j/nu,eave+(ridge-eave)*(j+1)/nu
                    s.B.roof_quad("roof",(s.T(ua,y1),ha),(s.T(ua,y0),ha),(s.T(ub,y0),hb),(s.T(ub,y1),hb))
                    wa,wb=u1+over-(u1+over-um)*j/nu,u1+over-(u1+over-um)*(j+1)/nu
                    s.B.roof_quad("roof",(s.T(wa,y0),ha),(s.T(wa,y1),ha),(s.T(wb,y1),hb),(s.T(wb,y0),hb))
            for v,keep in zip((v0,v1),ends):
                if keep: tri_fill(gmat,(u0,v,eave),(u1,v,eave),(um,v,ridge))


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

    # u north, v west (front/porch east v~-11, service rear west v~14)
    s.walls(-10,11,-7,9,0,8.0)                        # main block
    # Main roof as CLIPPED intersecting planes (stage-9): west slope whole,
    # east slope cut by the two cross-gable valleys. Valley lines run from
    # each cross eave corner (cu+-3.4,-7,8) to the ridge point (cu,1,12.6),
    # where cross-slope height equals main-slope height; no overlapping
    # full rectangles, no underlay patch, no interior end triangles.
    for i in range(16):                                # west slope, panelized
        ua,ub=-10.45+21.9*i/16,-10.45+21.9*(i+1)/16
        rq((ua,9.45,7.74),(ub,9.45,7.74),(ub,1,12.6),(ua,1,12.6),mat="roof",n=1)
    def valley_v(u):
        for cu in (-6,5):
            if cu-3.4<=u<cu: return -7+(u-(cu-3.4))*8/3.4
            if cu<=u<=cu+3.4: return 1-(u-cu)*8/3.4
        return -7.0
    breaks=[-10,-9.4,-6,-2.6,1.6,5,8.4,11]
    for a,b in zip(breaks,breaks[1:]):                 # east slope, valley-clipped
        nn=max(1,int((b-a)/0.9))
        for i in range(nn):
            ua,ub=a+(b-a)*i/nn,a+(b-a)*(i+1)/nn
            va,vb=min(valley_v(ua),0.92),min(valley_v(ub),0.92)
            rq((ua,va,8+0.575*(va+7)),(ub,vb,8+0.575*(vb+7)),
               (ub,1,12.6),(ua,1,12.6),mat="roof",n=1)
    from sculpt_lib import P as _P
    for uu in (-10,11):                                # main gable walls, shingled, FILLED
        tri_fill("shingle",(uu,-7,8.0),(uu,9,8.0),(uu,1,12.6))
    s.box(-10.2,11.2,0.82,1.18,12.55,12.80,mat="accent")   # ridge cap
    s.walls(-6,6,9,14,0,6.5)                          # service wing west
    gable(-6,6,7,14,6.5,9.8,axis="v",over=0.4,gmat="shingle",ends=(False,True))
    for cu in (-6,5):                                  # steep front cross-gables
        s.walls(cu-3.4,cu+3.4,-9.5,-6.5,0,8.0)
        # Cross slopes clipped at the valleys (quads ending on the valley
        # lines above), front overhang to v=-9.9; no back triangle at v=1.
        rq((cu-3.4,-9.9,8.0),(cu,-9.9,12.6),(cu,1,12.6),(cu-3.4,-7,8.0),mat="roof",n=6)
        rq((cu,-9.9,12.6),(cu+3.4,-9.9,8.0),(cu+3.4,-7,8.0),(cu,1,12.6),mat="roof",n=6)
        for sgn in (-1,1):                             # dark valley flashing on the intersection
            rq((cu+sgn*3.4-0.11,-7,8.06),(cu+sgn*3.4+0.11,-7,8.06),
               (cu+0.11,1,12.66),(cu-0.11,1,12.66),mat="accent",n=1)
            s.box(cu+sgn*3.4-0.16,cu+sgn*3.4+0.16,-9.9,-7.0,7.72,8.02,mat="accent")  # eave fascia
        # Steep front cross-gable wall, proud shingled triangle + bargeboards.
        tri_fill("shingle",(cu-3.4,-9.66,8.0),(cu+3.4,-9.66,8.0),(cu,-9.66,12.6))
        braceU(cu-3.55,7.95,cu,12.75,-9.78,mat="trim",w=0.30,t=0.10)
        braceU(cu+3.55,7.95,cu,12.75,-9.78,mat="trim",w=0.30,t=0.10)
    s.walls(11,13.2,-1,8,0,7.6)                       # north bay wing
    gable(10.6,13.2,-1,8,7.6,10.8,axis="u",over=0.35,gmat="shingle",ends=(False,True))
    # long deep front porch + porte-cochere breaking forward (south in frame)
    s.box(-11,11,-11.2,-8.6,0,0.55,mat="trim")
    rq((-11.3,-8.35,4.75),(11.3,-8.35,4.75),(11.3,-11.65,3.45),(-11.3,-11.65,3.45),mat="roof",n=16)  # sloped porch roof across front
    s.box(-11.2,11.2,-11.55,-11.3,3.3,3.65,mat="accent")   # porch fascia
    s.box(-13.5,-8.5,-13.2,-8.6,0,0.55,mat="trim")
    s.roof_hip(-13.5,-8.5,-13.2,-8.6,3.6,5.0,1.6,over=0.3)

    # Documented tiers, ground up: brick (trim) / clapboard (wall) / shingle
    # (roof material) -- three distinct tones, not uniform brown.
    for (u0,u1,v0,v1,sh) in ((-10,11,-7,9,6.2),(-9.4,-2.6,-9.5,-6.5,6.2),
                             (1.6,8.4,-9.5,-6.5,6.2),(11,13.2,-1,8,5.9),
                             (-6,6,9,14,5.1)):
        s.band(u0,u1,v0,v1,0,3.1,mat="brick",off=0.12)       # brick ground floor
        s.band(u0,u1,v0,v1,3.1,3.38,mat="accent",off=0.16)   # belt course
        s.band(u0,u1,v0,v1,sh,sh+1.8,mat="shingle",off=0.11)  # shingled upper tier
        s.band(u0,u1,v0,v1,sh-0.22,sh,mat="accent",off=0.15)
    for u in range(-10,12,3):                          # turned porch columns
        s.column(u,-10.9,0.55,3.15,r=0.13)
        s.cyl(u,-10.9,0.20,1.15,1.4,mat="trim",seg=10)  # turning rings
        s.cyl(u,-10.9,0.20,2.25,2.5,mat="trim",seg=10)
    for u in (-13,-11,-9): s.column(u,-12.9,0.55,3.65,r=0.14)
    for u in (-10,-4,2,8): s.box(u-0.5,u+0.5,-11.35,-10.45,0,1.0,mat="brick")  # brick pedestals
    for cu in (-6,5):
        winU(-9.62,cu,2.6,1.0,3.8); winU(-9.62,cu,2.6,4.8,7.8)
        panelU(-9.86,cu,1.55,8.55,11.05,mat="trim")    # gable sash on shingled triangle
        panelU(-9.96,cu,1.30,8.70,10.90,mat="accent")
        s.box(cu-0.05,cu+0.05,-10.02,-9.92,8.7,10.9,mat="trim")
        for du in (-2.6,0,2.6):                        # half-timber studs, front
            s.box(cu+du-0.13,cu+du+0.13,-9.72,-9.45,3.4,6.2,mat="accent")
        braceU(cu-2.6,3.5,cu,6.1,-9.62); braceU(cu+2.6,3.5,cu,6.1,-9.62)
    for u in (-1.5,1.5): winU(-7.18,u,1.5,4.9,7.7)
    winU(-7.18,0,1.7,0.3,3.4,kind="door")
    s.steps(((-2,-7.2),(2,-7.2)),0.5,w=2.2,top=0.55,n=3)
    for v in (-4,1,6):
        winV(13.32,v,1.5,1.2,3.8); winV(13.32,v,1.5,4.9,7.2)
        winV(-10.12,v,1.5,1.2,3.8); winV(-10.12,v,1.5,4.9,7.4)
    panelV(-10.16,1,1.35,8.65,10.95,mat="trim")       # south sash centred on shingle triangle
    panelV(-10.28,1,1.12,8.80,10.80,mat="accent")
    s.box(-10.34,-10.10,0.25,1.75,8.48,8.68,mat="trim")   # sill
    s.box(-10.34,-10.10,0.94,1.06,8.80,10.80,mat="trim")  # centre mullion
    # (north main-gable sash omitted: bay wing roof covers that triangle,
    #  a sash there read as floating in the roof slope)
    for u in (-4,0,4): winU(14.12,u,1.4,1.2,3.6); winU(14.12,u,1.4,4.4,6.2)
    for u in (-9,-3,3,9): s.box(u-0.14,u+0.14,-7.3,-7.0,3.4,6.2,mat="accent")
    # towering pilastered brick chimneys (trim) with dark caps
    for (u,v,h1,w) in ((8.5,2,14.2,1.5),(-8,3,13.8,1.4),(0,11.5,11.5,1.1)):
        s.chimney(u,v,10.0,h1,w=w,mat="brick")
        s.box(u-w/2-0.16,u+w/2+0.16,v-w/2-0.16,v+w/2+0.16,h1-0.05,h1+0.22,mat="accent")
        s.box(u-0.16,u+0.16,v-w/2-0.14,v-w/2+0.05,10.2,h1-0.2,mat="accent")  # pilaster strip

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 storeys under steep many-gabled roofs; eave 8m, gable/chimney tops 13.5m from photo proportions; Overture h6.2 rejected as too low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
    res=write_model(SPEC,geom,HERE,"candidate",stage=10,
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
    d.setdefault("extras",{})["stage"]=10
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
