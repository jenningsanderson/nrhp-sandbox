#!/usr/bin/env python3
"""Peery's Egyptian Theatre (2439 Washington Blvd., Ogden).
Evidence: Peery's Egyptian Theatre: 2.5 stories, three facade divisions separated by bundled shafts with lotus capitals, polychromatic terra-cotta tile above marquee, each bay three second-story windows flanked by figure sculpture, cavetto cornice, flared tile shed roof with two massive sculptured figures, central box office/entrance, side store bays. Photo p.1 viewed (Washington Blvd facade, marquee, columns, tile roof).
MATCH: Nearest 1.5 m, score 38.5, but trace 6583 m2 / 94x121 m is merged theatre+conference-center complex - model is theatre sub-volume at SE/Washington frontage only, not full trace; identity_held for merged trace.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="78002714"; NAME="Peery's Egyptian Theatre"; GERS="ea41b922-bea8-4e7f-a3bd-813d97fb27f9"
ANG=0; EAVE=11; TOTAL=13.5
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.52, 0.36, 0.28, 1]; ACCENT=[0.12, 0.14, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.97141647, 41.22227763)
FOOTPRINTS=[
 {'gersId': 'ea41b922-bea8-4e7f-a3bd-813d97fb27f9', 'version': 3, 'outline': [[-111.9714223, 41.2219406], [-111.9714292, 41.2215429], [-111.9712079, 41.2215413], [-111.9712025, 41.2216523], [-111.9708797, 41.2216459], [-111.9708415, 41.2216294], [-111.9707988, 41.2216163], [-111.9707523, 41.2216052], [-111.9707047, 41.2215999], [-111.9707006, 41.2219352], [-111.9706952, 41.2223511], [-111.9711017, 41.2223541], [-111.9711, 41.2224643], [-111.971125, 41.2224645], [-111.9711226, 41.2226293], [-111.9714976, 41.2226348], [-111.9715084, 41.222632], [-111.9715179, 41.2226273], [-111.9715274, 41.2226215], [-111.971536, 41.2226147], [-111.9715436, 41.2226064], [-111.9715496, 41.2225977], [-111.9715539, 41.2225876], [-111.9715557, 41.2225774], [-111.9717284, 41.2225776], [-111.9717294, 41.2224841], [-111.9718184, 41.2224857], [-111.9718181, 41.2224643], [-111.9718159, 41.222451], [-111.9718104, 41.2224389], [-111.9718018, 41.2224268], [-111.9717887, 41.2224168], [-111.9717763, 41.2224085], [-111.9717607, 41.2224027], [-111.9717463, 41.2223988], [-111.9717303, 41.2223983], [-111.9717306, 41.2223695], [-111.9715061, 41.2223679], [-111.9715072, 41.2222868], [-111.9715658, 41.2222871], [-111.9715652, 41.2222636], [-111.971418, 41.2222603], [-111.9714223, 41.2219406]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002b000000ba4670c82bfe5bc0cb53b18c689c4440491861e52bfe5bc09c148b845b9c44407a072e4528fe5bc04e1b1f775b9c4440c8d2872e28fe5bc0a6ca411a5f9c44406bf69be422fe5bc070e591e45e9c44406006634422fe5bc0826a285a5e9c4440bf3f4a9121fe5bc0596144ec5d9c4440134141ce20fe5bc0d04f278f5d9c4440b4249b0620fe5bc000a6b1625d9c444049cd68f51ffe5bc065ea645f689c44409698c2de1ffe5bc0645d3700769c4440c3a5be8726fe5bc0d5d06119769c444052499d8026fe5bc08683ceb5799c4440fed478e926fe5bc0b0027cb7799c444004da67df26fe5bc0d150ed1d7f9c44401f0945042dfe5bc0cb79104c7f9c4440847291312dfe5bc0838593347f9c4440a1fe69592dfe5bc03059260d7f9c4440bf8a42812dfe5bc078f17edc7e9c4440bfb854a52dfe5bc0ef0d74a37e9c4440d72835c52dfe5bc0adf0d35d7e9c4440489c5fde2dfe5bc019d5d8147e9c444048b368f02dfe5bc0603f1fc07d9c4440836ff5f72dfe5bc013ea8e6a7d9c44400ba650cc30fe5bc03d693c6c7d9c4440f36382d030fe5bc0a4b0e65b7a9c4440ab69cd4532fe5bc0f1a952697a9c44404b4a8b4432fe5bc08683ceb5799c4440e60e513b32fe5bc033fb3c46799c4440697a3f2432fe5bc0da6dbce0789c4440694c2d0032fe5bc081e03b7b789c4440d5473bc931fe5bc05d0a5927789c4440c9e1389531fe5bc01cedb8e1779c44407082ca5331fe5bc0648511b1779c444094a0641731fe5bc0b7555a90779c444011c248d430fe5bc0cf97288c779c444070e18ad530fe5bc05e10919a769c444054d7eb272dfe5bc01117258d769c444007f5882c2dfe5bc08f2ad4e4739c44405f3a52222efe5bc04e6958e7739c4440a1fbcd1f2efe5bc0ad8b3622739c4440ba2f67b62bfe5bc07ed98706739c4440ba4670c82bfe5bc0cb53b18c689c4440",-111.97141647,41.22227763)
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
    # Stage 5 re-sculpt: theatre sub-volume at true facade scale on Washington
    # frontage (27.5 m facade x 38 m deep) inside merged trace, articulated on
    # all elevations - not a blank slab filling the trace.
    b=U1-0.8; a=b-38; d=V0+39.5; c=d-27.5
    s.walls(a,b,c,d,0,10.2)  # auditorium
    _orig_box(a-0.2,b+0.2,c-0.2,d+0.2,10.2,10.7,mat='roof')
    s.walls(a,a+10,c,d,0,12.6)  # stage house, taller west end
    _orig_box(a-0.2,a+10.2,c-0.2,d+0.2,12.6,13.0,mat='roof')
    s.box(b-0.8,b+0.6,c-0.4,d+0.4,0,11.2,mat='wall')  # terra-cotta facade
    s.band(b-0.8,b+0.6,c-0.4,d+0.4,10.55,11.2,mat='trim',off=0.22)  # cavetto cornice
    _quad('roof',(b-4.5,c-0.55,12.4),(b-4.5,d+0.55,12.4),(b+0.9,d+0.55,11.15),(b+0.9,c-0.55,11.15))  # flared tile shed roof
    for v in (c+4.5,d-4.5):  # sculptured roof figures
        s.box(b-3.4,b-1.6,v-1.1,v+1.1,11.6,13.0,mat='trim'); s.cyl(b-2.5,v,0.7,13.0,13.5,mat='trim',seg=10)
    for v in (c+1.0,c+9.2,c+18.3,d-1.0):  # bundled shafts + lotus capitals
        for dv in (-0.55,0,0.55): s.cyl(b+0.85,v+dv,0.3,4.4,9.7,mat='trim',seg=8)
        s.box(b+0.35,b+1.35,v-1.0,v+1.0,9.7,10.45,mat='trim')
    fc=(c+d)/2
    s.box(b+0.4,b+3.6,fc-7,fc+7,3.7,4.5,mat='trim')  # marquee
    s.box(b+3.35,b+3.65,fc-7,fc+7,3.7,4.5,mat='accent')
    for v in (fc-6,fc+6): s.cyl(b+3.3,v,0.09,4.5,7.5,mat='accent',seg=6)
    W(((b+0.6,c),(b+0.6,d)),[0.5],6.0,0.3,3.6)  # entrance/box office
    W(((b+0.6,c),(b+0.6,d)),[0.17,0.83],5.2,0.4,3.5)  # store bays
    for t in (0.17,0.5,0.83):
        for dt in (-0.055,0,0.055): W(((b+0.6,c),(b+0.6,d)),[t+dt],1.1,6.3,9.4)
    for t in (0.335,0.665): W(((b+0.6,c),(b+0.6,d)),[t],0.9,6.1,9.3,'disc')  # figure sculpture
    for i in range(6):  # side elevations: regular bays + piers, not blank
        t=0.1+i*0.16
        for h0,h1 in ((2.0,5.0),(6.5,9.5)):
            W(((a,c),(b,c)),[t],1.6,h0,h1); W(((b,d),(a,d)),[1-t],1.6,h0,h1)
        u=a+3.8+i*6.1
        s.box(u-0.35,u+0.35,c-0.3,c+0.1,0,10.2,mat='trim'); s.box(u-0.35,u+0.35,d-0.1,d+0.3,0,10.2,mat='trim')
    W(((a,c),(a,d)),[0.3,0.7],2.0,0.3,4.2,'door'); W(((a,c),(a,d)),[0.5],1.6,6.5,9.5)
    s.band(a,b,c,d,9.7,10.2,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11 m, total 13.5 m from Section 7/photos scale vs footprint; Overture height None floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
