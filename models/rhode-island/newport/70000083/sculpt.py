#!/usr/bin/env python3
"""Newport Casino (70000083), Newport, Newport County, RI.
Evidence: 1880 McKim, Mead & White: 'smooth brick piers of the first story, between which shops are set, the shingled upper story... corbels out beyond the plane of the piers'; 'side gables... subsidiary gables which corbel out further, and the center gable is hollowed by a deeply shadowed loggia from which a curving balcony projects'; 'courtyard surrounded by piazzas which curve out into an apsidal shape at the rear'; 'fat shingled tower... bright yellow clock face'. Later summary: street front 180x45ft, 9 bays, wings 185x25ft linked by 1-storey curved Horseshoe Piazza; green-shingled complex. Photos: two-storey arcaded piazza wing, lattice screen, theatre interiors.
Match: REASSIGNED provisional: top candidate ce619d62 (score 120, point-in-footprint, 1646m2) REJECTED - it is the east theatre/court-tennis block across the courts where the NRHP parcel point falls, not the documented main building. Chosen named 'Newport Casino' 0071892e v3 score 53.9, dist 116.4m from parcel point, area 1752.6m2, polygon-overlap 0.96: its plan is the horseshoe - long Bellevue store-block front (west), two rear wings and apsidal piazza enclosing the courtyard, matching the documented 180ft front + wings. Identity by name+plan convergence, flagged provisional/complex.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 78 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged HELD), stage-5 judge fix, stage-7 re-judge fix (candidate)."""
import json, math, sys
from pathlib import Path
REF="70000083"; NAME="Newport Casino"; GERS="0071892e-2425-4905-9848-1766100f2abf"
ANG=78; EAVE=8.5; TOTAL=18.0
WALL=[0.37, 0.48, 0.35]; ROOF=[0.15, 0.21, 0.18]; ACCENT=[0.05, 0.07, 0.07]; TRIM=[0.62, 0.63, 0.48]; TEXTURE="clapboard"  # shingle / darker roof / pale piazza trim separated
EXTRA={"clock":[0.98,0.78,0.08],"brick":[0.52,0.28,0.20]}  # yellow clock + brick piers
ANCHOR=(-71.30792442, 41.48272952)
FOOTPRINTS=[
 {'gersId': '0071892e-2425-4905-9848-1766100f2abf', 'version': 3, 'outline': [[-71.3083408, 41.4830411], [-71.3083405, 41.4825218], [-71.3080618, 41.482496], [-71.308056, 41.4825097], [-71.3077303, 41.4824614], [-71.3077127, 41.4825353], [-71.3076978, 41.4825912], [-71.3076968, 41.4825956], [-71.3077709, 41.4826086], [-71.3077955, 41.4825192], [-71.3081162, 41.4825679], [-71.3081144, 41.4825743], [-71.3081835, 41.4825858], [-71.308142, 41.4827342], [-71.3081626, 41.4827371], [-71.3081518, 41.4827789], [-71.3081286, 41.4827829], [-71.3081145, 41.4827942], [-71.3081128, 41.4828088], [-71.30812, 41.4828235], [-71.308107, 41.4828707], [-71.3080801, 41.4828669], [-71.3080764, 41.4828824], [-71.3077691, 41.4828386], [-71.3077676, 41.4828473], [-71.3077128, 41.482839], [-71.3077252, 41.4827926], [-71.3076467, 41.4827794], [-71.3076441, 41.4827884], [-71.3076263, 41.4828501], [-71.3076213, 41.4828676], [-71.3075965, 41.4828658], [-71.3075833, 41.482918], [-71.3083408, 41.4830411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000002200000070010ddbbbd351c0db8f6f4ad4bd444011e2cad9bbd351c0b44d3b46c3bd44406709d748b7d351c0b439ce6dc2bd44408a558330b7d351c05bc0bae0c2bd4440409f6ddab1d351c08b4a8f4bc1bd444016c49b90b1d351c031557ab7c3bd444046031d52b1d351c030ab668cc5bd44405e45eb4db1d351c0c5984fb1c5bd4440458ab784b2d351c059e25c1ec6bd4440c896e5ebb2d351c096d86b30c3bd44408a97022db8d351c0b94cf2c8c4bd44404edb7525b8d351c0ef31a2fec4bd4440ad6a4947b9d351c0cb411a5fc5bd44408a213999b8d351c093d4f83bcabd44406c36a0efb8d351c06f884c54cabd444007cd53c2b8d351c07459f1b2cbbd444096fd0461b8d351c0b5487fd4cbbd4440193be125b8d351c068d94933ccbd4440a8debf1eb8d351c04a1cc3adccbd444096cff23cb8d351c0c11e1329cdbd4440cc2a6c06b8d351c02b5904b5cebd444019839895b7d351c013e92395cebd4440d8aa1386b7d351c031e82917cfbd44400ace2a7db2d351c08b1fbea7cdbd44402e31e076b2d351c0203bb9f0cdbd4440e1230791b1d351c0de1d19abcdbd4440ec8909c5b1d351c01be0dd25ccbd44403bcec87bb0d351c05c1723b7cbbd4440ac13e170b0d351c0af71a202ccbd4440ed783826b0d351c0672f3608cebd444064c33f11b0d351c02526039bcebd44404df73aa9afd351c0aeade98bcebd4440ee92dd71afd351c02a53cc41d0bd444070010ddbbbd351c0db8f6f4ad4bd4440",-71.30792442,41.48272952)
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
    def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,gmat="wall"):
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
            for u in (u0,u1):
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
            for v in (v0,v1):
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
        # panelized quad p-q-r-t, each (u,v,h); painter-sorted panels
        nn=n or max(1,int(max(math.dist(p[:2],q[:2]),math.dist(t[:2],r[:2]))/1.6))
        for i in range(nn):
            def mix(A,B,f): return (A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,A[2]+(B[2]-A[2])*f)
            a,b,c,d=mix(p,q,i/nn),mix(p,q,(i+1)/nn),mix(t,r,(i+1)/nn),mix(t,r,i/nn)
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

    # u north along Bellevue front, v west (front v~20, courtyard east v~-16)
    s.walls(-29,27,11,20,0,8.5)                       # store/club block
    s.walls(-29,27,19.5,21.2,4.6,8.5)                 # corbelled shingled upper
    gable(-29,27,11,20,8.5,12.5,axis="u",over=0.4)
    # Courtyard wings as OPEN two-storey piazzas (photo 1): solid outer/end
    # walls, inner face = columns + spandrels + balcony rail in front of a
    # dark recessed back wall with arch voids -- not a solid blank wall.
    for (uo,ui,ub) in ((-27,-19,-20.4),(20,11,12.4)):  # south wing, north wing
        s.seg((uo,-16),(uo,11),0,7.5)                 # outer wall
        s.seg((uo,-16),(ui,-16),0,7.5)                # east end wall
        s.seg((ub,-15),(ub,10),0,7.5,mat="wall")    # shadowed piazza recess
        s.box(min(uo,ui)-0.1,max(uo,ui)+0.1,-16,11,3.6,4.05,mat="wall")   # gallery floor
        s.box(min(uo,ui)-0.1,max(uo,ui)+0.1,-16,11,7.15,7.55,mat="wall")  # eave spandrel
        for v in [x*3.4-13.6 for x in range(8)]:       # columns, both storeys
            s.column(ui,v,0,3.6,r=0.16,mat="trim")
            s.column(ui,v,4.05,7.15,r=0.15,mat="trim")
        for v in [x*3.4-11.9 for x in range(7)]:       # arch voids between columns
            archV(ub+(0.45 if ub<ui else -0.45),v,2.5,0.35,3.5)
            archV(ub+(0.45 if ub<ui else -0.45),v,2.5,4.35,7.05)
        s.box(ui-0.08,ui+0.08,-14,10,5.0,5.18,mat="trim")        # balcony rail
        for v in [x*1.7-13.6 for x in range(15)]:
            s.box(ui-0.05,ui+0.05,v-0.05,v+0.05,4.05,5.0,mat="trim")
        gable(min(uo,ui),max(uo,ui),-16,11,7.5,10.5,axis="v",over=0.35)
        sgn=-1 if uo<ui else 1                         # outer wing elevation
        for i in range(8):                             # panelized brick ground band + trim courses
            va,vb=-16+27*i/8,-16+27*(i+1)/8
            s.box(min(uo,uo+sgn*0.20),max(uo,uo+sgn*0.20),va,vb,0,3.55,mat="brick")
            s.box(min(uo,uo+sgn*0.30),max(uo,uo+sgn*0.30),va,vb,3.55,3.85,mat="trim")
            s.box(min(uo,uo+sgn*0.32),max(uo,uo+sgn*0.32),va,vb,7.05,7.5,mat="trim")
        for v in (-12.5,-8.5,-4.5,-0.5,3.5,7.5):      # wide arches + paired upper sash, proud
            panelV(uo+sgn*0.34,v,2.1,0.45,3.35,mat="trim",arch=True)
            panelV(uo+sgn*0.42,v,1.85,0.55,3.25,mat="accent",arch=True)
            for dv in (-0.72,0.72):
                panelV(uo+sgn*0.34,v+dv,1.15,4.35,6.95,mat="trim")
                panelV(uo+sgn*0.42,v+dv,0.95,4.5,6.8,mat="accent")
    # Apsidal Horseshoe Piazza link: open colonnade arc, dark back, roof slab
    arc=[(-4+24*math.sin(-1.25+2.5*i/9),-16-7*math.cos(-1.25+2.5*i/9)) for i in range(10)]
    for i in range(9):
        (u0,v0),(u1,v1)=arc[i],arc[i+1]
        s.seg((u0,v0-2.4),(u1,v1-2.4),0,4.2,mat="wall")        # recessed back
        s.win(((u0,v0-2.0),(u1,v1-2.0)),0.5,2.4,0.4,3.8,"arch")  # arch void
        s.win(((u0,v0-2.62),(u1,v1-2.62)),0.5,2.2,0.5,3.7,"arch")  # outer piazza elevation
        s.seg((u0,v0),(u1,v1),1.0,1.18,mat="trim")               # rail
        s.box(min(u0,u1)-0.4,max(u0,u1)+0.4,min(v0,v1)-2.8,max(v0,v1)+0.4,4.2,4.55,mat="roof")
    for (u,v) in arc: s.column(u,v,0,4.2,r=0.15,mat="trim")
    # centre + subsidiary gables corbelling out over the Bellevue front
    for cu,wd,hh in ((-19,13,13.2),(0,15,14.2),(19,13,13.2)):
        s.walls(cu-wd/2,cu+wd/2,18.5,21.2,4.6,9.6)
        gable(cu-wd/2,cu+wd/2,18.5,21.2,9.6,hh,axis="v",over=0.35)
    # fat shingled clock tower bulging by the entrance, courtyard side
    s.cyl(2,12.5,3.4,0,13.5,mat="wall",seg=12)
    s.cone(2,12.5,4.1,13.5,18.0,mat="roof",seg=12)
    s.cyl(2,12.5,3.65,13.1,13.6,mat="trim",seg=12)

    # Bellevue front: brick piers (trim) with shops between, shingle above
    s.band(-29,27,11,20,0,4.6,mat="brick",off=0.10)    # brick ground storey
    for u in (-24,-18,-12,-6,6,12,18,24):
        winU(20.15,u-0.95,1.7,0.5,4.0); winU(20.15,u+0.95,1.7,0.5,4.0)
        s.box(u-2.45,u-1.85,19.9,20.45,0,4.8,mat="brick")
    s.box(1.85,2.45,19.9,20.45,0,4.8,mat="brick")
    archU(20.2,0,4.2,0,3.9,mat="accent")               # flat-arched passageway
    for u in (-24,-18,-12,-6,6,12,18,24): winU(21.25,u,1.7,5.6,8.2)
    for u in (-19,19): archU(21.25,u,2.2,6.0,9.2)
    # centre loggia: deep dark arch, curving balcony, lattice screens (photo 2)
    archU(21.3,0,4.4,5.3,9.5)
    s.cyl(0,21.6,2.6,5.0,5.35,mat="wall",seg=12)
    for u in (-2.4,-1.2,0,1.2,2.4): s.column(u,23.6-abs(u)*0.35,5.35,6.5,r=0.07)
    s.box(-2.8,2.8,23.1,23.45,6.5,6.7,mat="trim")
    for cx in (-5.6,5.6):                              # lattice screen panels
        for du in (-1.2,-0.6,0,0.6,1.2):
            s.box(cx+du-0.05,cx+du+0.05,21.3,21.45,5.4,9.3,mat="accent")
        for h in (5.9,6.7,7.5,8.3,9.1):
            s.box(cx-1.35,cx+1.35,21.3,21.45,h-0.05,h+0.05,mat="accent")
        s.win(((cx-1.5,21.5),(cx+1.5,21.5)),0.5,1.7,6.6,8.3,"disc",mat="accent")
    # Bright yellow clock faces (signature material), explicit proud discs:
    # tower centre (2,12.5) r3.4, so faces sit 0.3-0.5m clear of the drum
    # (the win/disc outward offset buried the courtyard face inside it).
    discU(8.95,2,11.2,1.42,"accent"); discU(8.78,2,11.2,1.24,"clock")   # courtyard face
    s.box(1.90,2.10,8.55,8.72,11.2,12.15,mat="accent")
    s.box(2.0,2.85,8.55,8.72,11.10,11.30,mat="accent")
    discV(5.68,12.5,11.2,1.42,"accent"); discV(5.85,12.5,11.2,1.24,"clock")  # north face
    s.box(5.90,6.07,12.4,12.6,11.2,12.15,mat="accent")
    s.box(5.90,6.07,12.5,13.35,11.10,11.30,mat="accent")
    discV(-1.68,12.5,11.2,1.42,"accent"); discV(-1.85,12.5,11.2,1.24,"clock")  # south face
    s.box(-2.07,-1.90,12.4,12.6,11.2,12.15,mat="accent")
    s.box(-2.07,-1.90,11.65,12.5,11.10,11.30,mat="accent")
    for u in (-23,15.5):                               # wing end windows
        archU(-16.05,u,2.2,0.8,3.6); winU(-16.05,u,2.0,4.6,7.0)
    for u in (-24,-18,-12,-6,6,12,18,24):             # courtyard face of store block
        panelU(10.72,u,2.3,0.4,3.9,mat="trim",arch=True)
        panelU(10.62,u,2.0,0.5,3.8,mat="accent",arch=True)
        panelU(10.72,u,1.5,5.2,8.1,mat="trim")
        panelU(10.62,u,1.3,5.35,7.95,mat="accent")
    s.band(-29,27,11,20,4.45,4.85,mat="trim",off=0.22)  # corbel line
    for u in (-26,-13,13,26): s.chimney(u,15.5,11.0,14.0,w=1.0,mat="brick")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Store block 2.5 storeys, centre gable 46ft/14m to ridge, clock tower about 60ft/18m (nomination-era description); Overture height absent on chosen footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
    res=write_model(SPEC,geom,HERE,"candidate",stage=7,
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
    d.setdefault("extras",{})["stage"]=7
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
