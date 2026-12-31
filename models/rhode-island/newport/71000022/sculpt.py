#!/usr/bin/env python3
"""Gale, Levi H., House (71000022), Newport, Newport County, RI.
Evidence: c.1833-35 Russell Warren Greek Revival: 'frame building, fifty feet square... two-and-one-half storeys high with a hipped monitor roof. (The monitor is actually cruciform in plan... three-bay panelled and windowed attics... at the eaves-line of each facade)'; 'horizontal boarding with deeply grooved joints'; 'rusticated pilasters at the corners; five-bay facades on two adjoining sides (north and east)... four Corinthian pilasters on each'; 'deep entablature'; 'centred one-storey entrance porch with Corinthian columns' on each principal facade; moved 1925 onto 'much higher foundation'. Photos: white clapboard cube, pilastered fronts, monitor attic, raised dark basement, porches.
Match: REASSIGNED provisional: top candidates 78c1cfbd (38.6, 470.5m2 merged/other) and a70db198 (37.8) REJECTED - neither is the documented 50ft-square cube. Chosen named 'Levi H. Gale House' e19eadf8 v3 score 36.1, dist 21.5m, area 240.3m2, 15.8x15.6m square incl. porches (50ft=15.2m), at Division/Touro corner opposite Touro Synagogue, published coords 41.48944,-71.31222. NRHP point falls NE among neighbouring buildings.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, math, sys
from pathlib import Path
REF="71000022"; NAME="Gale, Levi H., House"; GERS="e19eadf8-92eb-4a02-883c-a64af0e7c019"
ANG=80; EAVE=10.5; TOTAL=14.0
WALL=[0.86, 0.82, 0.74]; ROOF=[0.4, 0.4, 0.42]; ACCENT=[0.14, 0.16, 0.17]; TRIM=[0.93, 0.9, 0.83]; TEXTURE="clapboard"
ANCHOR=(-71.31212360, 41.48914555)
FOOTPRINTS=[
 {'gersId': 'e19eadf8-92eb-4a02-883c-a64af0e7c019', 'version': 3, 'outline': [[-71.312048, 41.4890635], [-71.3120164, 41.4892023], [-71.3121982, 41.4892287], [-71.3122318, 41.4890877], [-71.312048, 41.4890635]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000010b22c98f8d351c06a15fda199be44403474a213f8d351c062d0532e9ebe4440afb7280efbd351c0de61c90b9fbe44405c71169bfbd351c01c30fe6c9abe444010b22c98f8d351c06a15fda199be4440",-71.31212360,41.48914555)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.8])  # ~1.8m wall/opening panels, openings proud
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
    def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3):
        # panelized gable roof: slopes segmented both directions for painter sorting
        from sculpt_lib import P as _P
        if axis=="u":
            vm=(v0+v1)/2; nu=max(2,int((u1-u0)/1.6)); nv=4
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
                    s.B.g.triangle("wall",_P(s.T(u,va),ha),_P(s.T(u,vb),hb),_P(s.T(u,vm),ridge))
                    wa,wb=v1-(v1-vm)*j/nv,v1-(v1-vm)*(j+1)/nv
                    s.B.g.triangle("wall",_P(s.T(u,wa),ha),_P(s.T(u,vm),ridge),_P(s.T(u,wb),hb))
        else:
            um=(u0+u1)/2; nv=max(2,int((v1-v0)/1.6)); nu=4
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
                    s.B.g.triangle("wall",_P(s.T(ua,v),ha),_P(s.T(um,v),ridge),_P(s.T(ub,v),hb))
                    wa,wb=u1-(u1-um)*j/nu,u1-(u1-um)*(j+1)/nu
                    s.B.g.triangle("wall",_P(s.T(wa,v),ha),_P(s.T(wb,v),hb),_P(s.T(um,v),ridge))


    # u north, v west (principal facades north u~8 and east v~-8)
    s.walls(-7.6,7.6,-7.6,7.6,0,10.5)
    hip(-7.6,7.6,-7.6,7.6,10.5,12.3,2.6)                # hipped roof to monitor
    s.walls(-3.6,3.6,-3.6,3.6,11.4,13.6)                # cruciform monitor centre
    cap(-3.6,3.6,-3.6,3.6,13.6,mat="roof")
    for (a,b,c,d) in ((-7.4,-3.6,-2.6,2.6),(3.6,7.4,-2.6,2.6),(-2.6,2.6,-7.4,-3.6),(-2.6,2.6,3.6,7.4)):
        s.walls(a,b,c,d,10.2,12.2); cap(a,b,c,d,12.2,mat="roof")  # monitor arms to each eave
    s.box(-1.9,1.9,-9.6,-7.6,0,0.8,mat="trim")          # east entrance porch
    s.box(-1.9,1.9,-9.9,-7.4,4.3,4.65,mat="trim")
    s.box(7.6,9.6,-1.9,1.9,0,0.8,mat="trim")            # north entrance porch
    s.box(7.4,9.9,-1.9,1.9,4.3,4.65,mat="trim")

    for u in (-6,-3,3,6):  # east five-bay facade (centre porch)
        winU(-7.65,u,1.5,3.0,6.0); winU(-7.65,u,1.5,7.2,9.9)
    for v in (-6,-3,3,6):  # north five-bay facade
        winV(7.65,v,1.5,3.0,6.0); winV(7.65,v,1.5,7.2,9.9)
    for u in (-4.5,0,4.5): winU(7.65,u,1.5,3.0,6.0); winU(7.65,u,1.5,7.2,9.9)   # west
    for v in (-4.5,0,4.5): winV(-7.65,v,1.5,3.0,6.0); winV(-7.65,v,1.5,7.2,9.9) # south
    winU(-7.65,0,1.8,0.8,4.1,kind="door"); winV(7.65,0,1.8,0.8,4.1,kind="door")
    for u in (-1.6,1.6): s.column(u,-9.3,0.8,4.3,r=0.20)   # Corinthian porch columns
    for v in (-1.6,1.6): s.column(9.3,v,0.8,4.3,r=0.20)
    s.steps(((-2,-9.8),(2,-9.8)),0.5,w=2.4,top=0.8,n=3)
    for t in (-1.7,0,1.7):  # monitor attic windows, each arm
        winU(-7.45,t,1.1,10.6,11.9); winU(7.45,t,1.1,10.6,11.9)
        winV(7.45,t,1.1,10.6,11.9); winV(-7.45,t,1.1,10.6,11.9)

    s.band(-7.6,7.6,-7.6,7.6,0,1.7,mat="roof",off=0.13)  # high foundation (dark)
    s.band(-7.6,7.6,-7.6,7.6,9.9,10.55,mat="trim",off=0.26) # deep entablature
    for t in (-6.8,-3.4,3.4,6.8):  # Corinthian pilasters E + N, rusticated corners
        s.box(t-0.32,t+0.32,-7.95,-7.55,2.2,9.9,mat="trim")
        s.box(7.55,7.95,t-0.32,t+0.32,2.2,9.9,mat="trim")
    for (u,v) in ((-7.6,-7.6),(7.6,-7.6),(-7.6,7.6),(7.6,7.6)):
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,10.5,mat="trim")
    s.box(-5.0,-4.0,4.0,5.0,11.5,14.4,mat="roof"); s.box(4.0,5.0,-5.0,-4.0,11.5,14.4,mat="roof")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 storeys on high foundation (moved 1925, slope of Touro St) + cruciform monitor attic; eave 10.5m, monitor top 14m; Overture h6.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # explicit baseColorFactor on every material (texture alone renders beige)
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
