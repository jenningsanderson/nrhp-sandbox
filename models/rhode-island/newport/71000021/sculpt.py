#!/usr/bin/env python3
"""Elms, The (71000021), Newport, Newport County, RI.
Evidence: 1899-1901 Horace Trumbauer French neoclassical: 'large, two-storey rectangular structure of beige limestone'; 'three-bay centre portion of the entrance front has a slight projection, and... three-bay, pedimented projection with rounded corners at the centre of the rear elevation... eleven bays wide; five bays in depth'; 'third or penthouse storey... hidden behind a solid parapet of carved stone... statuary groups at its angles'; 'segmental-headed French windows of the first floor and flat-headed ones of the second... wrought iron guard-rails'; entrance projection 'three arched portals... four free-standing Corinthian columns... entablature and balustrade with urns'; quoins, belt cornice. Photo (garden front): parapet statuary, pedimented rounded centre, tall French windows, terrace steps.
Match: Confident named despite parcel point: 99e9faef v3 'The Elms Mansion' score 30.0 polygon-overlap only, dist 79.0m from parcel point, area 1167.3m2; plan 47m (11 bays) x 22m + east entrance projection + west rounded pavilion exactly as documented. Other candidates are tea pavilions/carriage lodges.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, math, sys
from pathlib import Path
REF="71000021"; NAME="Elms, The"; GERS="99e9faef-e930-4f62-86d1-8492b2a9e54d"
ANG=12; EAVE=12.5; TOTAL=14.5
WALL=[0.8, 0.73, 0.6]; ROOF=[0.55, 0.54, 0.52]; ACCENT=[0.13, 0.16, 0.18]; TRIM=[0.88, 0.83, 0.71]; TEXTURE="ashlar"
ANCHOR=(-71.30892581, 41.47780603)
FOOTPRINTS=[
 {'gersId': '99e9faef-e930-4f62-86d1-8492b2a9e54d', 'version': 3, 'outline': [[-71.3087096, 41.4779045], [-71.3087789, 41.4778932], [-71.3088213, 41.4780383], [-71.3090778, 41.4779964], [-71.3090378, 41.477859], [-71.3090549, 41.4778505], [-71.3090675, 41.4778365], [-71.3090721, 41.4778194], [-71.3090555, 41.4777587], [-71.3090475, 41.4777455], [-71.309031, 41.4777336], [-71.3090014, 41.4777287], [-71.3089538, 41.4775757], [-71.3086956, 41.477618], [-71.3087373, 41.4777638], [-71.3086709, 41.4777747], [-71.3087096, 41.4779045]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001100000085fde8e5c1d351c03d0e83f92bbd4440784c9308c3d351c08a7db89a2bbd4440baf369bac3d351c0235ee85b30bd4440dbba40eec7d351c089cd6cfc2ebd4440940e7b46c7d351c0b58cd47b2abd4440ca0a348ec7d351c04af086342abd44406a300dc3c7d351c0e52a16bf29bd4440c96658d6c7d351c07a32a42f29bd44408849b890c7d351c093f0733227bd4440475a2a6fc7d351c0d427b9c326bd4440d09cf529c7d351c0a519e65f26bd4440c4daceadc6d351c0286ecb3626bd444065be28e6c5d351c0a26e563321bd4440d29a30abc1d351c08ffd2c9622bd44408ba3175ac2d351c0391b3c5d27bd4440852e9743c1d351c098adabb827bd444085fde8e5c1d351c03d0e83f92bbd4440",-71.30892581,41.47780603)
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


    # u east (entrance front u~20, garden front u~-12), v north (11 bays v-24..23)
    s.walls(-8,14,-24,23,0,12.5)
    cap(-8,14,-24,23,12.5,mat="roof")
    s.walls(14,20,-8,7,0,12.5); cap(14,20,-8,7,12.5,mat="roof")      # entrance centre projection
    s.cyl(-8.5,-0.5,7.5,0,12.5,mat="wall",seg=16)                    # rear rounded pavilion (west)
    s.walls(-11,-8,-7,6,0,12.5)
    s.walls(-4,10,-20,19,12.5,14.2); cap(-4,10,-20,19,14.2,mat="roof")  # penthouse behind parapet
    s.box(-14.5,-8,-10,9,0,0.9,mat="trim")                           # garden terrace

    bays=[-20.5,-16.5,-12.5,-8.5,8.5,12.5,16.5,20.5]
    for v in bays:  # east entrance front flanks + west garden front
        winV(14.05,v,1.9,1.0,5.6,kind="arch"); winV(14.05,v,1.9,7.0,11.2)
        winV(-8.05,v,1.9,1.0,5.6,kind="arch"); winV(-8.05,v,1.9,7.0,11.2)
    for v in (-4.5,0,4.5):  # three arched portals + windows above, Corinthian columns
        winV(20.05,v-0.5,2.6,0.4,5.8,kind="arch"); winV(20.05,v-0.5,1.9,7.0,11.2)
    for v in (-7,-2.5,2,6.5): s.column(20.9,v,0,6.6,r=0.34)
    s.box(20.3,21.4,-8,7,6.6,7.15,mat="trim")           # entablature
    for v in (-6,-3,0,3,6): s.cyl(20.85,v,0.32,7.15,8.1,mat="trim",seg=8)  # balustrade urns
    for v in (-4.5,0,4.5):  # garden pavilion windows (proud west)
        winV(-15.6,v-0.5,1.9,1.0,5.6,kind="arch"); winV(-15.6,v-0.5,1.9,7.0,11.2)
    for u in (-4,1,6,11):  # five-bay ends
        winU(23.05,u,1.9,1.0,5.6,kind="arch"); winU(23.05,u,1.9,7.0,11.2)
        winU(-24.05,u,1.9,1.0,5.6,kind="arch"); winU(-24.05,u,1.9,7.0,11.2)
    s.steps(((-14.5,-4),(-14.5,3)),0.5,w=6.0,top=0.9,n=4)

    s.band(-8,14,-24,23,6.15,6.65,mat="trim",off=0.20)   # belt cornice
    s.band(-8,14,-24,23,11.9,12.65,mat="trim",off=0.30)  # eaves cornice + parapet
    s.band(14,20,-8,7,11.9,12.65,mat="trim",off=0.30)
    s.band(-8,14,-24,23,0,0.9,mat="trim",off=0.14)
    for (u,v) in ((-8,-24),(14,-24),(-8,23),(14,23),(20,-8),(20,7)):  # angle statuary groups
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,12.65,13.5,mat="trim")
        s.cyl(u,v,0.34,13.5,14.6,mat="trim",seg=8)
    for v in range(-22,24,4): s.box(13.95,14.3,v-0.5,v+0.5,0.7,1.05,mat="accent")  # guard rails E

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two storeys + penthouse third behind parapet; eave/parapet 12.5m, penthouse/statuary 14.5m; Overture h12.1 consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
