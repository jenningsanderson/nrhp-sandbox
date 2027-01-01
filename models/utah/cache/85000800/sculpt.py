#!/usr/bin/env python3
"""Home Economics/Commons Building (Off US 89, Utah State University, Logan).
Evidence: 1935 Home Economics/Commons, USU: large 2-story flat-roofed Art Deco brick building, rectangular plan, entrance off-center on slightly projecting bay, rhythmic narrow recessed window panels, crenelated parapet, corbelled brick mullions with geometric capitals, stainless doors, zigzag transom tracery, corbelled stepped columns, greenhouse addition at one end (not modelled separately). Photo p.1 viewed (long crenelated facade). Facade taken south (inference).
MATCH: Point-in-footprint named 'Family Life (FL)' (renamed), score 90.0; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="85000800"; NAME='Home Economics/Commons Building'; GERS="1bcf6344-4adb-47d9-9a6f-37b5ddffc16a"
ANG=0; EAVE=8.6; TOTAL=9.6
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-111.81210438, 41.73997566)
FOOTPRINTS=[
 {'gersId': '1bcf6344-4adb-47d9-9a6f-37b5ddffc16a', 'version': 4, 'outline': [[-111.8124283, 41.740061], [-111.8124407, 41.740061], [-111.812454, 41.740061], [-111.8125044, 41.7400611], [-111.8125041, 41.7399968], [-111.8124704, 41.7399967], [-111.8123987, 41.7399966], [-111.8123468, 41.7399965], [-111.8123477, 41.739793], [-111.8121171, 41.7397924], [-111.8121168, 41.7398499], [-111.8120369, 41.7398497], [-111.8120233, 41.7398497], [-111.8120234, 41.7398383], [-111.8120091, 41.7398328], [-111.8119841, 41.7398292], [-111.8119569, 41.7398343], [-111.811949, 41.7398516], [-111.8119329, 41.7398516], [-111.8118486, 41.7398516], [-111.8118486, 41.7399056], [-111.8118107, 41.7399056], [-111.8117572, 41.7399055], [-111.8117571, 41.7399427], [-111.8117473, 41.7399427], [-111.811747, 41.7401146], [-111.8118384, 41.7401147], [-111.8118574, 41.7401147], [-111.8118779, 41.7401147], [-111.812112, 41.7401149], [-111.812112, 41.7401262], [-111.8121947, 41.7401264], [-111.8122335, 41.7401265], [-111.8122686, 41.7401266], [-111.812351, 41.7401267], [-111.8123512, 41.7400608], [-111.8124283, 41.740061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000002500000012b644d3fef35bc0c405a051bade44401e1c4707fff35bc0c405a051bade444048e00f3ffff35bc0c405a051bade4440ca76741200f45bc059c57652bade44406b57321100f45bc084921337b8de4440f43dd983fff35bc0efd23c36b8de444007f41d57fef35bc05a136635b8de4440a8c06e7dfdf35bc0c5538f34b8de4440c61e3581fdf35bc0a5677a89b1de44406e4100baf9f35bc028ea7184b1de44400f22beb8f9f35bc07539ca66b3de44404b299e69f8f35bc04bba1c65b3de4440c3459330f8f35bc04bba1c65b3de44408da5fe30f8f35bc0046a7b05b3de44407b2304f5f7f35bc00a4158d7b2de4440cf97288cf7f35bc01c5025b9b2de4440bdd0121af7f35bc0c27aede3b2de44404641f0f8f6f35bc057f20c75b3de4440f90269b5f6f35bc057f20c75b3de44406b93d453f5f35bc057f20c75b3de44406b93d453f5f35bc04a10093ab5de4440bec2ddb4f4f35bc04a10093ab5de4440b99278d4f3f35bc0b5503239b5de4440ee320dd4f3f35bc0fcb44071b6de44407187f2aaf3f35bc0fcb44071b6de44401268b0a9f3f35bc064254113bcde4440c4680c29f5f35bc0f9e41714bcde4440ff80bd78f5f35bc0f9e41714bcde44401736b9cef5f35bc0f9e41714bcde44401b2c9ca4f9f35bc02364c515bcde44401b2c9ca4f9f35bc0d5f48f74bcde4440039f7afffaf35bc0ff733d76bcde4440cdcd37a2fbf35bc094331477bcde444055247035fcf35bc029f3ea77bcde4440de770c8ffdf35bc0bdb2c178bcde44407237e38ffdf35bc09b86f24fbade444012b644d3fef35bc0c405a051bade4440',-111.81210438,41.73997566)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0

def build():
    if not getattr(Builder,'_ut17_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut17_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def X(f): return U0+f*Wd
    def Y(f): return V0+f*Dp
    def vol(u0,u1,v0,v1,h0,h1,mat='wall'): s.walls(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat)
    def slab(u0,u1,v0,v1,h0,h1,mat='trim'): s.box(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat)
    def flat(u0,u1,v0,v1,h,par=0.45):
        slab(u0,u1,v0,v1,h-0.28,h,mat='roof')
        if par: s.band(X(u0),X(u1),Y(v0),Y(v1),h,h+par,mat='wall',off=0.02)
    def gable(u0,u1,v0,v1,eave,ridge,axis='u',over=0.32):
        s.roof_gable(X(u0),X(u1),Y(v0),Y(v1),eave,ridge,axis=axis,over=over)
    def hip(u0,u1,v0,v1,eave,ridge,inset=2.2,over=0.32):
        s.roof_hip(X(u0),X(u1),Y(v0),Y(v1),eave,ridge,inset,over=over)
    def shed(u0,u1,v0,v1,h0,h1,axis='v'):
        if axis=='v': s.roof_shed_v(X(u0),X(u1),Y(v0),Y(v1),h0,h1)
        else: s.roof_shed_u(X(u0),X(u1),Y(v0),Y(v1),h0,h1)
    def pyr(fu,fv,hu,hv,eave,top,mat='roof'): s.pyramid(X(fu),Y(fv),hu,hv,eave,top,mat=mat)
    def cone(fu,fv,r,h0,h1,seg=10): s.cone(X(fu),Y(fv),r,h0,h1,seg=seg)
    def cyl(fu,fv,r,h0,h1,mat='wall',seg=12): s.cyl(X(fu),Y(fv),r,h0,h1,mat=mat,seg=seg)
    def chim(fu,fv,h0,h1,w=0.75,mat='wall'): s.chimney(X(fu),Y(fv),h0,h1,w=w,mat=mat)
    def band(u0,u1,v0,v1,h0,h1,mat='trim',off=0.07): s.band(X(u0),X(u1),Y(v0),Y(v1),h0,h1,mat=mat,off=off)
    def winS(u0,u1,v,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u0),Y(v)),(X(u1),Y(v))),t,w,h0,h1,kind)
    def winN(u0,u1,v,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u1),Y(v)),(X(u0),Y(v))),t,w,h0,h1,kind)
    def winE(u,v0,v1,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u),Y(v0)),(X(u),Y(v1))),t,w,h0,h1,kind)
    def winW(u,v0,v1,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(((X(u),Y(v1)),(X(u),Y(v0))),t,w,h0,h1,kind)
    def porch(u0,u1,v0,v1,deck,roofh,edge='S',cols=4,roof='flat',rail=True):
        slab(u0,u1,v0,v1,0,deck,mat='trim')
        if roof=='flat': slab(u0-0.01,u1+0.01,v0-0.01,v1+0.01,roofh-0.22,roofh,mat='roof')
        elif roof=='hip': hip(u0,u1,v0,v1,roofh-0.9,roofh,inset=1.4,over=0.25)
        elif roof=='gableS': gable(u0,u1,v0,v1,roofh-0.8,roofh,axis='v',over=0.2)
        elif roof=='shedS': shed(u0,u1,v0,v1,roofh-0.7,roofh,axis='v')
        elif roof=='shedN': shed(u0,u1,v0,v1,roofh,roofh-0.7,axis='v')
        pts=[]
        if edge=='S': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]
        elif edge=='N': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]
        elif edge=='W': pts=[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols)]
        elif edge=='E': pts=[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols)]
        elif edge=='SW': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]+[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(1,cols)]
        elif edge=='SE': pts=[(u0+(u1-u0)*i/(cols-1),v0+0.015) for i in range(cols)]+[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(1,cols)]
        elif edge=='NW': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]+[(u0+0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols-1)]
        elif edge=='NE': pts=[(u0+(u1-u0)*i/(cols-1),v1-0.015) for i in range(cols)]+[(u1-0.015,v0+(v1-v0)*i/(cols-1)) for i in range(cols-1)]
        for fu,fv in pts: s.column(X(fu),Y(fv),deck,roofh-0.22,r=0.11)
        if rail:
            if 'S' in edge: s.rail(((X(u0),Y(v0+0.01)),(X(u1),Y(v0+0.01))),deck,deck+0.85,n=max(5,int(Wd*(u1-u0)/0.45)))
            if 'N' in edge: s.rail(((X(u0),Y(v1-0.01)),(X(u1),Y(v1-0.01))),deck,deck+0.85,n=max(5,int(Wd*(u1-u0)/0.45)))
            if 'W' in edge: s.rail(((X(u0+0.01),Y(v0)),(X(u0+0.01),Y(v1))),deck,deck+0.85,n=max(5,int(Dp*(v1-v0)/0.45)))
            if 'E' in edge: s.rail(((X(u1-0.01),Y(v0)),(X(u1-0.01),Y(v1))),deck,deck+0.85,n=max(5,int(Dp*(v1-v0)/0.45)))
    def stepsS(u0,u1,v,t=0.5,w=2.0,top=0.7): s.steps(((X(u0),Y(v)),(X(u1),Y(v))),t,w=w,top=top,n=4)
    def stepsN(u0,u1,v,t=0.5,w=2.0,top=0.7): s.steps(((X(u1),Y(v)),(X(u0),Y(v))),t,w=w,top=top,n=4)
    def stepsE(u,v0,v1,t=0.5,w=2.0,top=0.7): s.steps(((X(u),Y(v0)),(X(u),Y(v1))),t,w=w,top=top,n=4)
    def stepsW(u,v0,v1,t=0.5,w=2.0,top=0.7): s.steps(((X(u),Y(v1)),(X(u),Y(v0))),t,w=w,top=top,n=4)
    def dormS(fu,v,hb,w=1.0,h=1.4): s.dormer(X(fu),Y(v),'S',hb,w=w,h=h)
    def dormN(fu,v,hb,w=1.0,h=1.4): s.dormer(X(fu),Y(v),'N',hb,w=w,h=h)
    def dormE(u,fv,hb,w=1.0,h=1.4): s.dormer(X(u),Y(fv),'E',hb,w=w,h=h)
    def dormW(u,fv,hb,w=1.0,h=1.4): s.dormer(X(u),Y(fv),'W',hb,w=w,h=h)
    vol(0.03,0.92,0.12,0.95,0,8.6); flat(0.03,0.92,0.12,0.95,8.6,par=0.55)
    # crenelated parapet: merlons along front/back
    for i in range(26):
        fu=0.045+i*0.034
        slab(fu,fu+0.018,0.105,0.135,9.15,9.75,mat='wall')
        slab(fu,fu+0.018,0.935,0.965,9.15,9.75,mat='wall')
    # stepped entrance bay
    vol(0.58,0.72,0.04,0.14,0,9.2); flat(0.58,0.72,0.04,0.14,9.2,par=0.45)
    vol(0.615,0.685,0.01,0.06,0,6.2)
    winS(0.615,0.685,0.01,[0.5],2.4,0.3,4.3,'door')
    winS(0.58,0.72,0.04,[0.5],2.2,4.7,6.0)
    slab(0.60,0.70,0.02,0.05,6.2,6.45,mat='accent')
    # recessed panels: piers with capitals between enlarged narrow windows
    for fu in (0.07,0.15,0.23,0.31,0.39,0.47,0.55,0.75,0.83,0.91):
        slab(fu-0.005,fu+0.005,0.10,0.13,0,8.6,mat='wall')
        slab(fu-0.009,fu+0.009,0.095,0.135,7.9,8.25,mat='trim')
    winS(0.03,0.92,0.12,[0.11,0.19,0.27,0.35,0.43,0.51,0.79,0.87],1.45,1.3,4.3)
    winS(0.03,0.92,0.12,[0.11,0.19,0.27,0.35,0.43,0.51,0.65,0.79,0.87],1.45,5.1,8.1)
    winN(0.03,0.92,0.95,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9],1.45,1.3,4.3)
    winN(0.03,0.92,0.95,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9],1.45,5.1,8.1)
    winW(0.03,0.12,0.95,[0.2,0.45,0.7,0.9],1.4,1.3,4.3)
    winW(0.03,0.12,0.95,[0.2,0.45,0.7,0.9],1.4,5.1,8.1)
    # greenhouse addition at east end (glass accent volume)
    vol(0.92,0.99,0.30,0.75,0,3.4,mat='accent'); shed(0.92,0.99,0.30,0.75,4.4,3.4,axis='u')
    winE(0.99,0.30,0.75,[0.25,0.5,0.75],1.6,0.6,3.1)
    band(0.03,0.92,0.12,0.95,4.55,4.8,mat='wall',off=0.09)
    stepsS(0.58,0.72,0.01,t=0.5,w=3.4,top=0.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 tall stories + crenelated parapet; Overture height 9.01 m ML supports total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
