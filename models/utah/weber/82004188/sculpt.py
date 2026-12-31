#!/usr/bin/env python3
"""Madison Elementary School (2418 Madison Ave., Ogden).
Evidence: Madison Elementary School: 2.5-story brick Victorian/Romanesque, broad hip+gable roof eaves close to wall, gabled wall dormer on facade, simulated corner buttresses, round-arch second-story windows with archivolts, transomed first-floor band, rusticated stone basement, 1914 projecting flat-roof front bay with four doors (tower removed), rear addition with square-top band windows, paneled brick band. Photo p.1 viewed (gabled facade left, flat bay center).
MATCH: Named 'Madison Manor' (converted school) 4.6 m, score 49.9, margin 35.7, 1655 m2 long trace incl. additions; accepted, model follows long trace with front bay.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="82004188"; NAME='Madison Elementary School'; GERS="be138686-34dc-44e5-90f8-add8c649b2cc"
ANG=0; EAVE=9.5; TOTAL=13
WALL=[0.68, 0.44, 0.34, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.96139010, 41.22179235)
FOOTPRINTS=[
 {'gersId': 'be138686-34dc-44e5-90f8-add8c649b2cc', 'version': 1, 'outline': [[-111.961657, 41.221894], [-111.9617754, 41.2218952], [-111.9617766, 41.2218292], [-111.9617994, 41.2218295], [-111.9618006, 41.2217633], [-111.9617681, 41.221763], [-111.9617696, 41.2216795], [-111.9615232, 41.221677], [-111.961523, 41.2216894], [-111.9614012, 41.2216882], [-111.9614013, 41.221678], [-111.9612619, 41.2216767], [-111.961261, 41.2217292], [-111.9611325, 41.221728], [-111.9611328, 41.2217142], [-111.960765, 41.2217106], [-111.9607624, 41.2218584], [-111.961069, 41.2218615], [-111.9610696, 41.2218282], [-111.961237, 41.2218299], [-111.9612368, 41.221842], [-111.9612705, 41.2218423], [-111.9612697, 41.2218894], [-111.9614113, 41.2218908], [-111.9614111, 41.2219056], [-111.9616567, 41.221908], [-111.961657, 41.221894]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000000c3ecdc98bfd5bc0dd96c805679c44403a4668ba8dfd5bc0d791d90f679c4440b7c370bf8dfd5bc020a633e6649c4440ff13121f8efd5bc0dee4b7e8649c44407c911a248efd5bc0fd7964bd629c444082f5c99b8dfd5bc03f3be0ba629c44405e9214a28dfd5bc0c9586dfe5f9c444019969a9889fd5bc040a374e95f9c444084d6c39789fd5bc0586f7951609c44407315e69887fd5bc05e746847609c44403e75519987fd5bc0101fd8f15f9c444003d9a15085fd5bc08264f0e65f9c4440e57adb4c85fd5bc0bc48579f619c4440dba7e33183fd5bc0c24d4695619c44403ac7253383fd5bc087078321619c44400d897b2c7dfd5bc099165003619c44407ece93217dfd5bc0e42b26db659c4440c30c8d2782fd5bc0ea5e27f5659c4440824b112a82fd5bc04f2ad0dd649c444021ad31e884fd5bc032e312ec649c44408ced5ae784fd5bc08b709351659c44400307b47485fd5bc049af1754659c4440b008597185fd5bc01f2a32df669c44404fe042c387fd5bc042a4f0ea669c4440bb206cc287fd5bc04e661767679c4440ad1e8bc88bfd5bc0425c397b679c44400c3ecdc98bfd5bc0dd96c805679c4440",-111.96139010,41.22179235)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut12_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut12_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,axis="v"):
        # two-slope gambrel: steep lower planes + shallow upper planes, gable ends
        if axis=="v":
            um=(u0+u1)/2; iu=(u1-u0)*0.22
            for (ua,ub,ha,hb) in ((u0,u0+iu,eave,mid),(u0+iu,um,mid,ridge),(um,u1-iu,ridge,mid),(u1-iu,u1,mid,eave)):
                s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),hb),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),ha)) if False else None
                # panelized along v
                n=max(1,int((v1-v0)/2.2))
                for i in range(n):
                    va=v0-0.4+(v1-v0+0.8)*i/n; vb=v0-0.4+(v1-v0+0.8)*(i+1)/n
                    s.B.roof_quad("roof",(s.T(ua,va),ha),(s.T(ua,vb),ha),(s.T(ub,vb),hb),(s.T(ub,va),hb))
            for v in (v0,v1):
                from sculpt_lib import P as _P
                s.B.g.triangle("wall",_P(s.T(u0,v),eave),_P(s.T(u1,v),eave),_P(s.T(um,v),ridge))
        else:
            raise ValueError(axis)
    def mansard(u0,u1,v0,v1,eave,top):
        s.roof_hip(u0,u1,v0,v1,eave,top,inset=min(u1-u0,v1-v0)*0.30,over=0.45)
        s.box(u0+(u1-u0)*0.30,u1-(u1-u0)*0.30,v0+(v1-v0)*0.30,v1-(v1-v0)*0.30,top-0.18,top+0.12,mat='roof')

    # panelized large roof planes (identical geometry, subdivided for painter sorting)
    from sculpt_lib import P as _P
    def _quad(mat,a,b,c,d):
        n=max(1,int(max(math.dist(a,b),math.dist(d,c))/2.4)); m=max(1,int(max(math.dist(a,d),math.dist(b,c))/2.4))
        def mix(i,j):
            p=[a[k]*(1-i/n)*(1-j/m)+b[k]*(i/n)*(1-j/m)+c[k]*(i/n)*(j/m)+d[k]*(1-i/n)*(j/m) for k in range(3)]
            x,y=T(p[0],p[1]); return [x,p[2],-y]
        for i in range(n):
            for j in range(m): s.B.g.quad(mat,mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1),u=3,v=2)
    def _tri(mat,a,b,c):
        n=max(1,int(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/2.4))
        def mix(i,j):
            p=[(a[k]*(n-i-j)+b[k]*i+c[k]*j)/n for k in range(3)]; x,y=T(p[0],p[1]); return [x,p[2],-y]
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat,mix(i,j),mix(i+1,j),mix(i,j+1))
                if i+j<n-1: s.B.g.triangle(mat,mix(i+1,j),mix(i+1,j+1),mix(i,j+1))
    def _gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if axis=="u":
            vm=(v0+v1)/2
            _quad(mat,(u0,v0,eave),(u1,v0,eave),(u1,vm,ridge),(u0,vm,ridge))
            _quad(mat,(u1,v1,eave),(u0,v1,eave),(u0,vm,ridge),(u1,vm,ridge))
            for u in (u0+over,u1-over): _tri(gable,(u,v0+over,eave),(u,v1-over,eave),(u,vm,ridge))
        else:
            um=(u0+u1)/2
            _quad(mat,(u1,v0,eave),(u1,v1,eave),(um,v1,ridge),(um,v0,ridge))
            _quad(mat,(u0,v1,eave),(u0,v0,eave),(um,v0,ridge),(um,v1,ridge))
            for v in (v0+over,v1-over): _tri(gable,(u0+over,v,eave),(u1-over,v,eave),(um,v,ridge))
    def _hip(u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat="roof"):
        u0-=over; u1+=over; v0-=over; v1+=over
        if (u1-u0)>=(v1-v0):
            vm=(v0+v1)/2; a,b=u0+inset,u1-inset
            _quad(mat,(u0,v0,eave),(u1,v0,eave),(b,vm,ridge),(a,vm,ridge))
            _quad(mat,(u1,v1,eave),(u0,v1,eave),(a,vm,ridge),(b,vm,ridge))
            _tri(mat,(u1,v0,eave),(u1,v1,eave),(b,vm,ridge)); _tri(mat,(u0,v1,eave),(u0,v0,eave),(a,vm,ridge))
        else:
            um=(u0+u1)/2; a,b=v0+inset,v1-inset
            _quad(mat,(u1,v0,eave),(u1,v1,eave),(um,b,ridge),(um,a,ridge))
            _quad(mat,(u0,v1,eave),(u0,v0,eave),(um,a,ridge),(um,b,ridge))
            _tri(mat,(u0,v1,eave),(u1,v1,eave),(um,b,ridge)); _tri(mat,(u1,v0,eave),(u0,v0,eave),(um,a,ridge))
    _orig_box=s.box
    def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
        if mat=="roof" and max(abs(u1-u0),abs(v1-v0))>7:
            nu=max(1,int(abs(u1-u0)/4)); nv=max(1,int(abs(v1-v0)/4))
            for i in range(nu):
                for j in range(nv):
                    _orig_box(u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,h0,h1,mat=mat)
        else: _orig_box(u0,u1,v0,v1,h0,h1,mat=mat)
    s.roof_gable=_gable; s.roof_hip=_hip; s.box=_box
    # Stage 5 fix: documented school block (west) modelled at full height,
    # east addition lower/flat-roof, facade gable dormer, buttresses, arched
    # windows, 1914 front bay, single-slab roofs.
    a,b,c,d = U0+0.6,U0+44.0,V0+0.8,V1-0.8
    s.box(a-0.4,U1-0.2,c-0.4,d+0.4,0,1.4,mat='trim')  # rusticated basement
    s.walls(a,b,c,d,1.4,9.5)
    s.roof_hip(a,b,c,d,9.5,12.8,inset=6.0,over=0.5)
    s.walls(a+8,a+22,c-1.2,c+6,1.4,10.2)  # gabled facade block, south
    s.roof_gable(a+8,a+22,c-1.2,c+6,10.2,13.0,axis='v',over=0.5)
    W(((a+8,c-1.2),(a+22,c-1.2)),[0.35,0.5,0.65],1.1,10.5,12.1,'arch')
    s.walls(CU-20,CU-2,c-2.4,c+0.6,1.4,7.6)  # 1914 projecting flat-roof bay
    _orig_box(CU-20.4,CU-1.6,c-2.8,c+0.9,7.6,8.15,mat='roof')
    W(((CU-20,c-2.4),(CU-2,c-2.4)),[0.18,0.4,0.6,0.82],1.5,1.4,4.2,'door')
    s.walls(b+0.5,U1-0.6,c+3.5,d-5.0,1.4,7.0)  # rear/east addition, lower
    _orig_box(b+0.2,U1-0.3,c+3.2,d-4.7,7.0,7.5,mat='roof')
    for u,v in ((a+0.6,c+0.4),(b-0.6,c+0.4),(a+0.6,d-0.4),(b-0.6,d-0.4)):
        s.box(u-0.6,u+0.6,v-0.6,v+0.6,1.4,6.0,mat='wall'); s.box(u-0.48,u+0.48,v-0.48,v+0.48,6.0,9.8,mat='wall')
    for i in range(9):
        t=0.07+i*0.1075
        W(((a,c),(b,c)),[t],1.5,5.6,8.9,'arch'); W(((a,c),(b,c)),[t],1.6,2.2,4.9)
        W(((a,d),(b,d)),[t],1.5,5.6,8.9,'arch'); W(((a,d),(b,d)),[t],1.6,2.2,4.9)
    for h0,h1 in ((2.2,4.9),(5.6,8.9)):
        W(((a,c),(a,d)),[0.3,0.7],1.5,h0,h1)
    for fl in range(2):
        h0=2.0+fl*2.8
        W(((b+0.5,c+3.5),(U1-0.6,c+3.5)),[0.12+i*0.19 for i in range(5)],1.7,h0,h0+2.0)
        W(((U1-0.6,d-5.0),(b+0.5,d-5.0)),[0.12+i*0.19 for i in range(5)],1.7,h0,h0+2.0)
    s.band(a,b,c,d,8.95,9.5,mat='trim',off=0.13); s.band(a,b,c,d,5.05,5.4,mat='trim',off=0.1)
    s.chimney(b-8,CV,11.2,13.0,w=0.9)
    s.steps(((CU-20,c-2.4),(CU-2,c-2.4)),0.5,w=10.0,top=1.4,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5 m, total 13 m from Section 7/photos scale vs footprint; Overture height None floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
