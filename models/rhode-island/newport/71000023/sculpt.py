#!/usr/bin/env python3
"""Griswold, John, House (71000023), Newport, Newport County, RI.
Evidence: 1861-64 Richard Morris Hunt Stick Style: 'large (about 100 feet by 60 feet), irregularly-shaped house, two-and-a-half stories high, with steep-pitched roofs... clapboarding within a pattern of applied half-timbering, painted light gray'; 'projecting bays and balconies carried on diagonal braces'; 'main entrance through a porte-cochere on the north'; 'porch across west side and part of south... square posts with chamfered corners and prominent knee braces'; 'picturesque main roofs, with gables and hips, covered with patterned slates... open eaves with bracketting, bracing, turned drops'; hexagonal sun-room south; east wing + former stable moved/attached NE as exhibition gallery 1920. Later NHL text: central mansard, polychrome diamond slate, three red brick chimneys, wraparound veranda W/S. Photo: half-timbered projecting bay/balcony on braces, steep gables.
Match: Confident complex: top candidate f475b8f5 v3 score 65.7, dist 4.3m, polygon-overlap 1.00, area 832.2m2; frame u-19..34 x v-11..10 = main house (west, ~30x21m vs documented 100x60ft) + east service/gallery wing. South candidate 381cebb1 is separate Cushing gallery block, rejected. Footprint too-big/complex flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged HELD), stage-5 judge fix, stage-9 re-judge fix (candidate; no stage-8, judge gate)."""
import json, math, sys
from pathlib import Path
REF="71000023"; NAME="Griswold, John, House"; GERS="f475b8f5-399a-4285-87fb-c0d1c23885b1"
ANG=6; EAVE=8.5; TOTAL=14.5
WALL=[0.80, 0.79, 0.74]; ROOF=[0.32, 0.34, 0.40]; ACCENT=[0.07, 0.10, 0.14]; TRIM=[0.32, 0.23, 0.17]; TEXTURE="clapboard"  # glazing blue-black distinct from dark timber
EXTRA={"brick":[0.55,0.30,0.24]}  # light-grey clapboard, slate, dark timber, brick chimneys
ANCHOR=(-71.30810540, 41.48573490)
FOOTPRINTS=[
 {'gersId': 'f475b8f5-399a-4285-87fb-c0d1c23885b1', 'version': 3, 'outline': [[-71.3080575, 41.4857823], [-71.3080604, 41.4858032], [-71.3081414, 41.485797], [-71.3081447, 41.4858205], [-71.3082174, 41.4858149], [-71.3082141, 41.4857914], [-71.3082854, 41.4857858], [-71.3082833, 41.4857707], [-71.3083039, 41.4857691], [-71.3083239, 41.4857495], [-71.3083227, 41.4857286], [-71.3083346, 41.4857277], [-71.3083189, 41.4856134], [-71.3081046, 41.4856299], [-71.3081075, 41.4856507], [-71.3080658, 41.4856539], [-71.3080634, 41.4856363], [-71.3079846, 41.4856424], [-71.307987, 41.48566], [-71.3079635, 41.4856618], [-71.307969, 41.4857017], [-71.3076987, 41.4857226], [-71.3077157, 41.4858459], [-71.307986, 41.4858249], [-71.307981, 41.4857882], [-71.3080575, 41.4857823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001a00000067f2cd36b7d351c0e2bc491d2ebe444055ccf742b7d351c065259ccc2ebe4440cbe2b496b8d351c059bf99982ebe4440e33b8ca4b8d351c0fa9cbb5d2fbe4440b94379d5b9d351c06bb4c12e2fbe4440a1eaa1c7b9d351c0cad69f692ebe444065b5aff2bad351c03ceea53a2ebe4440cad9e0e9bad351c072edfabb2dbe4440acee4740bbd351c024f48eae2dbe4440d0c42a94bbd351c03046240a2dbe44405347228fbbd351c0aeddd15a2cbe44406ace0bc1bbd351c0722145532cbe4440470f327fbbd351c0ebbf739428be4440d12f5bfcb7d351c0d93add1e29be4440c0098508b8d351c0c7e358cd29be444007019e59b7d351c062d630e829be44400d068d4fb7d351c00f208d5429be4440fc2a0a05b6d351c086c6b88729be4440f6251b0fb6d351c0d97c5c1b2abe444026378aacb5d351c050f5752a2abe4440a3cb9bc3b5d351c0498e2a792bbe44406461e355b1d351c0ccf67c282cbe4440cffd309db1d351c0a6b2cd3230be44400e68e90ab6d351c08e8aa4822fbe444085b2f0f5b5d351c030e4c74e2ebe444067f2cd36b7d351c0e2bc491d2ebe4440",-71.30810540,41.48573490)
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

    # u east (main house u-19..11, east gallery wing u11..34), v north
    s.walls(-18,11,-10,8,0,8.5)
    mansard(-18,11,-10,8,8.5,13.2,3.2)                  # central mansard
    for cu in (-13,2):                                   # cross-gables N/S
        s.walls(cu-4,cu+4,-11,9.5,0,9.2)
        gable(cu-4,cu+4,-11,9.5,9.2,13.6,axis="v",over=0.5)
    s.walls(11,33,-5,9,0,6.8)                            # east gallery wing
    gable(11,33,-5,9,6.8,10.6,axis="u",over=0.45)
    # hexagonal sun-room S: glazed faces, corner posts, hexagonal pyramid roof
    sun=[(-6,-10),(0,-10),(2,-13),(-1,-15),(-5,-15),(-8,-13)]
    s.prism(sun,0,5.2,mat="wall",cap="roof")
    for i in range(6):
        p,q=sun[i],sun[(i+1)%6]
        if i==0: continue                                # house wall side
        s.win((p,q),0.5,min(2.3,math.dist(p,q)*0.72),0.75,4.3,"rect")
        s.box(p[0]-0.13,p[0]+0.13,p[1]-0.13,p[1]+0.13,0,5.2,mat="accent")
    s.cone(-3,-12.6,3.7,5.2,7.15,mat="roof",seg=6)
    s.cyl(-3,-12.6,0.10,7.15,7.8,mat="accent",seg=8)
    # wraparound porch west + south, porte-cochere north
    s.box(-21,-18,-10,8,0,0.5,mat="brick"); cap(-21.2,-17.8,-10,8,3.65,mat="roof")
    s.box(-18,8,-13,-10,0,0.5,mat="brick"); cap(-18,8,-13.2,-9.8,3.65,mat="roof")
    s.box(-6,2,8,12.5,0,0.5,mat="brick"); s.roof_hip(-6,2,8,12.5,4.4,6.2,1.8,over=0.35)
    # Signature projecting bay + balcony on diagonal braces (photo): bay
    # carried out over the entrance side, balcony with X-braced balustrade,
    # big diagonal braces from the wall below to the balcony front.
    # Enclosed projecting bay volume (stage-9): solid framed front/side
    # walls with wall piers around narrower glazing, its OWN steep gable
    # roof (bargeboards, ridge cap, gable window, no interior back
    # triangle), carried on LARGE diagonal braces readable face-on and
    # from the side. Balcony is distinct: on the bay's west side, not a
    # railed slab across the bay front.
    s.walls(-17,-10,8,12.6,3.1,8.4)
    gable(-17,-10,8,12.6,8.4,11.9,axis="v",over=0.55,gmat="wall",ends=(False,True))
    from sculpt_lib import P as _P
    for j in range(8):                                 # proud front gable triangle
        va,vb=-17+3.5*j/8,-17+3.5*(j+1)/8; ha,hb=8.4+3.5*j/8,8.4+3.5*(j+1)/8
        wa,wb=-10-3.5*j/8,-10-3.5*(j+1)/8
        s.B.g.triangle("wall",_P(s.T(va,12.78),ha),_P(s.T(vb,12.78),hb),_P(s.T(-13.5,12.78),11.9))
        s.B.g.triangle("wall",_P(s.T(wa,12.78),ha),_P(s.T(-13.5,12.78),11.9),_P(s.T(wb,12.78),hb))
    braceU(-17.25,8.25,-13.5,12.08,12.94,mat="trim",w=0.36,t=0.12)  # bargeboards
    braceU(-9.75,8.25,-13.5,12.08,12.94,mat="trim",w=0.36,t=0.12)
    s.box(-13.70,-13.30,8.0,13.20,11.84,12.06,mat="trim")           # ridge cap
    panelU(12.90,-13.5,1.15,8.85,10.70,mat="trim")                  # gable window
    panelU(13.02,-13.5,0.92,9.00,10.55,mat="accent")
    for uu in (-17.0,-10.0):                           # corner posts + side eave fascia
        s.box(uu-0.22,uu+0.22,12.42,12.86,3.1,8.4,mat="trim")
        s.box(uu-0.18,uu+0.18,8.0,13.05,8.18,8.48,mat="trim")
    s.box(-17.2,-9.8,12.48,12.86,8.02,8.42,mat="trim")  # front top beam
    s.box(-17.2,-9.8,12.48,12.86,3.02,3.44,mat="trim")  # front bottom beam
    s.box(-13.70,-13.30,12.48,12.84,3.44,8.02,mat="trim")  # centre pier
    for cu in (-15.25,-11.75):                         # narrower paired glazing, piers remain
        panelU(12.72,cu,1.95,4.25,7.75,mat="trim")
        panelU(12.84,cu,1.68,4.40,7.60,mat="accent")
        s.box(cu-0.06,cu+0.06,12.86,12.98,4.40,7.60,mat="trim")
    panelV(-17.18,10.3,2.0,4.25,7.65,mat="trim"); panelV(-17.30,10.3,1.74,4.40,7.50,mat="accent")
    panelV(-9.82,10.3,2.0,4.25,7.65,mat="trim"); panelV(-9.70,10.3,1.74,4.40,7.50,mat="accent")
    for u in (-16.8,-13.5,-10.2):                      # half-timber studs below glazing
        s.box(u-0.16,u+0.16,12.55,12.84,3.44,4.25,mat="trim")
    s.box(-17.35,-9.65,12.60,13.08,2.92,3.28,mat="trim")  # bay sill ledge (not a balcony)
    # Large diagonal braces: face-on pair to a centre post + side pair.
    braceU(-13.5,0.80,-16.85,3.18,v=12.58,mat="trim",w=0.64,t=0.30)
    braceU(-13.5,0.80,-10.15,3.18,v=12.58,mat="trim",w=0.64,t=0.30)
    s.box(-13.78,-13.22,12.32,12.84,0,3.15,mat="trim")     # centre support post
    for uu in (-16.85,-10.15):
        braceV(8.15,0.95,12.50,3.12,u=uu,mat="trim",w=0.88,t=0.34)  # side braces
        s.box(uu-0.30,uu+0.30,12.15,12.82,1.85,3.12,mat="trim")     # bracket drops
    # Distinct side balcony (west of bay, over porch): slab, X balustrade
    # on west+north edges, own diagonal supports.
    for i in range(4):
        s.box(-19.65,-16.95,8.55+4.5*i/4,8.55+4.5*(i+1)/4,3.02,3.42,mat="trim")
    s.box(-19.78,-19.48,8.55,13.05,4.78,5.05,mat="trim")   # west top rail
    s.box(-19.78,-16.95,12.78,13.08,4.78,5.05,mat="trim")  # north top rail
    s.box(-19.78,-19.48,8.55,13.05,3.42,3.64,mat="trim")
    s.box(-19.78,-16.95,12.78,13.08,3.42,3.64,mat="trim")
    for i in range(3):
        v0=8.75+i*1.42
        braceV(v0,3.64,v0+1.34,4.78,u=-19.63,mat="trim",w=0.24,t=0.10)
        braceV(v0,4.78,v0+1.34,3.64,u=-19.63,mat="trim",w=0.24,t=0.10)
    braceU(-19.55,3.64,-17.15,4.78,v=12.93,mat="trim",w=0.24,t=0.10)
    braceU(-19.55,4.78,-17.15,3.64,v=12.93,mat="trim",w=0.24,t=0.10)
    for vv in (9.3,12.3):
        braceU(-16.95,1.05,-19.45,3.05,v=vv,mat="trim",w=0.52,t=0.24)

    for u in range(-16,12,4):
        winU(8.08,u,1.6,1.2,4.0); winU(8.08,u,1.6,5.0,7.9)
        winU(-10.08,u,1.6,1.2,4.0); winU(-10.08,u,1.6,5.0,7.9)
    for v in range(-8,9,4):
        winV(-18.08,v,1.6,1.2,4.0); winV(-18.08,v,1.6,5.0,7.9)
    winU(8.08,-2,1.9,0.5,3.8,kind="door")                # north entrance
    for u in (-5.5,-2,1.5):
        s.column(u,12.1,0.5,4.4,r=0.16)
        braceU(u-0.85,3.55,u,4.4,v=12.1,w=0.16)         # porte-cochere knee braces
        braceU(u+0.85,3.55,u,4.4,v=12.1,w=0.16)
    for v in range(-9,9,3): s.column(-20.7,v,0.5,3.25,r=0.15)
    for u in (-17,-13.75,-10.5,-7.25,-4,-0.75,2.5,5.75,9):
        s.column(u,-12.7,0.5,3.25,r=0.15)
        braceV(-12.7,2.45,-10.3,3.4,u=u,w=0.15)         # porch knee braces S
    for u in (14,18,22,26,30):                           # gallery wing: wide windows, 2 rows
        for (vv,sgn) in ((9,1),(-5,-1)):                 # explicit proud (winU capped width = slits)
            panelU(vv+sgn*0.20,u,2.35,1.15,4.55,mat="trim")
            panelU(vv+sgn*0.32,u,2.10,1.30,4.40,mat="accent")
            panelU(vv+sgn*0.20,u,2.0,4.95,6.45,mat="trim")
            panelU(vv+sgn*0.32,u,1.75,5.08,6.32,mat="accent")
    for u in (12,16,20,24,28,32):                        # gallery half-timbering between windows
        s.box(u-0.14,u+0.14,8.9,9.24,0,6.8,mat="trim")
        s.box(u-0.14,u+0.14,-5.24,-4.9,0,6.8,mat="trim")
    for v in (-2.5,2,6.5):                               # blank east gallery end, fenestrated
        panelV(33.20,v,2.3,1.15,4.55,mat="trim")
        panelV(33.32,v,2.05,1.30,4.40,mat="accent")
        panelV(33.20,v,1.9,4.95,6.45,mat="trim")
        panelV(33.32,v,1.65,5.08,6.32,mat="accent")
    panelV(33.20,2,1.5,7.3,9.6,mat="trim"); panelV(33.32,2,1.25,7.45,9.45,mat="accent")  # gable window
    for v in (-4.8,4.25,8.8):
        s.box(32.9,33.26,v-0.14,v+0.14,0,6.8,mat="trim")
    for u in (-13,2): s.dormer(u,-6.5,"S",9.3,w=1.6,h=2.0,depth=1.7)
    for u in (-9,-1,7): s.dormer(u,5.5,"N",9.3,w=1.5,h=1.9,depth=1.6)
    # patterned slate suggestion: accent courses on the mansard slopes
    rq((-17.5,-9.55,9.35),(10.5,-9.55,9.35),(10.5,-9.05,10.05),(-17.5,-9.05,10.05),mat="accent")
    rq((-17.5,-8.15,11.35),(10.5,-8.15,11.35),(10.5,-7.75,11.95),(-17.5,-7.75,11.95),mat="accent")
    rq((-17.5,7.55,9.35),(10.5,7.55,9.35),(10.5,7.05,10.05),(-17.5,7.05,10.05),mat="accent")
    for u in range(-17,12,4):                            # applied half-timbering
        s.box(u-0.15,u+0.15,7.9,8.25,0,8.5,mat="accent")
        s.box(u-0.15,u+0.15,-10.25,-9.9,0,8.5,mat="accent")
    for v in range(-9,9,4): s.box(-18.25,-17.9,v-0.15,v+0.15,0,8.5,mat="accent")
    s.band(-18,11,-10,8,4.25,4.6,mat="accent",off=0.16)
    s.band(-18,11,-10,8,8.15,8.55,mat="accent",off=0.24)  # bracketed open eaves
    for u in range(-17,12,2):
        s.box(u-0.12,u+0.12,8.0,8.55,7.5,8.2,mat="accent")
        s.box(u-0.12,u+0.12,-10.55,-10.0,7.5,8.2,mat="accent")
    for u in (-12,0,8): s.chimney(u,-1,12.0,15.2,w=1.3,mat="brick")  # brick chimneys
    s.band(11,33,-5,9,6.45,6.85,mat="accent",off=0.18)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 storeys, steep pitched/mansarded roofs; eave 8.5m, ridge/chimneys 14.5m; Overture h7.3 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
