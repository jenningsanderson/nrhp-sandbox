#!/usr/bin/env python3
"""Marble House (71000025), Newport, Newport County, RI.
Evidence: 1888-92 Richard Morris Hunt: 'two principal storeys upon an inconspicuous basement, and a third or penthouse storey concealed behind a roof balustrade'; 'U-shape: entrance facade faces west on Bellevue Avenue, indented principal elevation overlooks sea to east'; 'white Tuckahoe marble'; 'entrance pavilion centre of west front has a tetrastyle unpedimented portico using full Roman Corinthian vocabulary'; 'three wide bays each side of portico; five bays deep; rear wings each two bays, four in rear centre'; 'Corinthian order carried fully around, bays separated by colossal fluted pilasters; above ornate entablature, balustrade rims house'; 'round-headed windows first floor, flat-capped second, two flat belt courses between'; paved balustraded terrace east between projections. Photo: west portico four colossal columns, balustrade, arched ground windows.
Match: Confident named: cee25e3d v2 'Marble House' score 59.9, dist 35.1m from parcel point, polygon-overlap 1.00, area 904.8m2; U-plan in frame (west portico projection, east wings, indented east centre) exactly as documented. Tea House candidate is separate garden building, not modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, math, sys
from pathlib import Path
REF="71000025"; NAME="Marble House"; GERS="cee25e3d-0c55-448b-92a0-85bbb00627ee"
ANG=8; EAVE=13.0; TOTAL=15.0
WALL=[0.9, 0.88, 0.84]; ROOF=[0.58, 0.58, 0.57]; ACCENT=[0.14, 0.16, 0.17]; TRIM=[0.95, 0.93, 0.89]; TEXTURE="ashlar"
ANCHOR=(-71.30561023, 41.46208369)
FOOTPRINTS=[
 {'gersId': 'cee25e3d-0c55-448b-92a0-85bbb00627ee', 'version': 2, 'outline': [[-71.3054661, 41.4622879], [-71.3057607, 41.4622571], [-71.3057345, 41.4621164], [-71.305815, 41.4621079], [-71.3057971, 41.4620116], [-71.3057178, 41.4620198], [-71.3056929, 41.461886], [-71.305396, 41.461917], [-71.305414, 41.4620137], [-71.3055225, 41.4620023], [-71.3055568, 41.4621867], [-71.3054494, 41.4621979], [-71.3054661, 41.4622879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000d0000005962afc18cd351c013ebf93f2cbb4440bbb9539591d351c0026c9b3d2bbb444092b06f2791d351c0fe7854a126bb444014e8137992d351c093dc065a26bb44408cedff2d92d351c0b22f343223bb4440863364e190d351c05f8dfd7623bb4440a407f47890d351c0793d98141fbb44401215aa9b8bd351c0b43ba41820bb4440656f29e78bd351c0e8e6d14323bb44404c6c3eae8dd351c0a19630e422bb444082c41b3e8ed351c0b5920cef28bb44404de5a37b8cd351c0d363004d29bb44405962afc18cd351c013ebf93f2cbb4440",-71.30561023,41.46208369)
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


    # u east (west portico u~-17, east terrace/wings u~15), v north (front v-21..21)
    s.walls(-10,6,-21,21,0,13.0)                        # main block
    cap(-10,6,-21,21,13.0,mat="roof")
    s.walls(6,15,11,21,0,13.0); cap(6,15,11,21,13.0,mat="roof")    # NE rear wing
    s.walls(6,15,-21,-10,0,13.0); cap(6,15,-21,-10,13.0,mat="roof") # SE rear wing
    s.walls(-6,4,-16,16,13.0,14.8); cap(-6,4,-16,16,14.8,mat="roof") # penthouse behind balustrade
    s.box(-17,-10,-6,5,0,1.0,mat="trim")                 # portico podium/steps base
    s.box(-17.4,-9.6,-6.6,5.6,12.2,13.0,mat="trim")      # portico entablature (unpedimented)
    s.box(6,17,-10,11,0,0.9,mat="trim")                  # east paved terrace

    for v in (-17.5,-13.5,-9.5,8.5,12.5,16.5):  # west front three bays each side
        winV(-10.05,v,1.9,1.4,6.2,kind="arch"); winV(-10.05,v,1.9,7.6,11.6)
    for v in (-4.5,-1.5,1.5,4.5): s.column(-16.2,v,1.0,12.2,r=0.42)  # tetrastyle Corinthian portico
    winV(-10.05,0,3.2,1.0,6.4,kind="arch")               # glazed entrance screen
    winV(-10.05,0,1.9,7.6,11.6)
    s.steps(((-17.4,-3),(-17.4,3)),0.5,w=5.0,top=1.0,n=4)
    for v in (-17.5,-13.5,12.5,16.5):  # east wing fronts (two bays each)
        winV(15.05,v,1.9,1.4,6.2,kind="arch"); winV(15.05,v,1.9,7.6,11.6)
    for v in (-7.5,-3.5,0.5,4.5,8.5):  # indented east centre, four+ bays
        winV(6.05,v,1.9,1.4,6.2,kind="arch"); winV(6.05,v,1.9,7.6,11.6)
    for u in (-6,-1,4,10):  # ends, five bays deep
        winU(21.05,u,1.9,1.4,6.2,kind="arch"); winU(21.05,u,1.9,7.6,11.6)
        winU(-21.05,u,1.9,1.4,6.2,kind="arch"); winU(-21.05,u,1.9,7.6,11.6)
    for v in range(-9,12,3): s.box(16.55,16.85,v-0.09,v+0.09,0.9,1.85,mat="trim")  # terrace balusters
    s.box(16.5,16.9,-10,11,1.85,2.05,mat="trim")

    s.band(-10,6,-21,21,6.55,7.35,mat="trim",off=0.18)   # two flat belt courses
    s.band(-10,6,-21,21,12.15,13.05,mat="trim",off=0.32) # ornate entablature
    s.band(6,15,11,21,12.15,13.05,mat="trim",off=0.32)
    s.band(6,15,-21,-10,12.15,13.05,mat="trim",off=0.32)
    for v in range(-20,22,4):  # colossal pilasters west + east centre
        s.box(-10.45,-10.05,v-0.38,v+0.38,0.9,12.2,mat="trim")
        s.box(6.0,6.4,v-0.38,v+0.38,0.9,12.2,mat="trim")
    for v in range(-20,22,2): s.box(-10.35,-10.1,v-0.09,v+0.09,13.05,13.95,mat="trim")  # roof balustrade W
    s.box(-10.4,-10.05,-21,21,13.95,14.15,mat="trim")
    for v in range(-20,22,2): s.box(14.9,15.15,v-0.09,v+0.09,13.05,13.95,mat="trim")    # roof balustrade E wings

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two principal storeys + penthouse third behind roof balustrade, colossal Corinthian order; eave/entablature 13m, penthouse 15m; Overture h9.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
