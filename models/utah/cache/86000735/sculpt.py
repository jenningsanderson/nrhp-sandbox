#!/usr/bin/env python3
"""Women's Residence Hall (Utah State University, Logan).
Evidence: 1936-37 Women's Residence Hall, USU, PWA Moderne yellow brick open-V plan, 2-story wings, large 3-story central entrance block at V intersection facing courtyard, flat roof, dark brown concrete coping + geometric railing, long narrow window panels as brown strips with metal spandrels, stepped parapet + round medallions on central block, corbelled corners, half-octagonal upper window heads. Photo p.1 viewed (wing + central block).
MATCH: Point-in-footprint named 'Business Building (BUS)' 5258 m2 score 90; trace is V/courtyard polygon (outer+inner ring) possibly merged with later campus fabric, identity_held. Outer ring embedded; inner courtyard ring dropped from WKB (noted).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm; inference labelled
in README."""
import math, sys
from pathlib import Path
REF="86000735"; NAME="Women's Residence Hall"; GERS="e0dcb19f-8ddb-4740-a804-75a45a582bec"
ANG=0; EAVE=7.6; TOTAL=11.2
WALL=[0.72, 0.58, 0.38, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE='brick'
ANCHOR=(-111.80981901, 41.740957)
FOOTPRINTS=[
 {'gersId': 'e0dcb19f-8ddb-4740-a804-75a45a582bec', 'version': 3, 'outline': [[-111.809768, 41.7413464], [-111.8097676, 41.7413154], [-111.8099305, 41.7413143], [-111.8099685, 41.741314], [-111.8099723, 41.7413633], [-111.8100267, 41.7413639], [-111.8100274, 41.7413393], [-111.8100704, 41.7413402], [-111.810071, 41.7413495], [-111.8102324, 41.7413499], [-111.8102413, 41.7408489], [-111.8102161, 41.7408486], [-111.8102171, 41.7407995], [-111.8102173, 41.740787], [-111.8102041, 41.7407164], [-111.8101758, 41.7406699], [-111.8101685, 41.7406628], [-111.8101406, 41.7406359], [-111.8100983, 41.7406073], [-111.8100375, 41.7405832], [-111.8099748, 41.7405685], [-111.809963, 41.7405677], [-111.8099019, 41.7405638], [-111.8096111, 41.740629], [-111.8095942, 41.7406328], [-111.8094888, 41.7406565], [-111.8094933, 41.7406767], [-111.8094974, 41.7406951], [-111.8091444, 41.7407738], [-111.8092117, 41.7409499], [-111.8094298, 41.7409019], [-111.8094308, 41.7409911], [-111.8093115, 41.7409887], [-111.8093104, 41.7413038], [-111.809371, 41.7413034], [-111.8095087, 41.7413025], [-111.8095093, 41.7413481], [-111.809768, 41.7413464]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000260000003b56293dd3f35bc0f0805770e4de444011d77b3bd3f35bc0b5824b6ce3de44401b62bce6d5f35bc050471163e3de444092921e86d6f35bc092088d60e3de44409eca0e96d6f35bc032fa1bfee4de4440c1583a7ad7f35bc0af772403e5de44404af7297dd7f35bc0a95ec834e4de44404add8431d8f35bc0e51a553ce4de4440081c0934d8f35bc0f6b3588ae4de4440370affd8daf35bc04ab2b38de4de4440965753fedaf35bc088630223d4de4440550ca194daf35bc0c9247e20d4de44403dcad298daf35bc053b29c84d2de4440d289a999daf35bc0a626c11bd2de444073254c62daf35bc030ce84cbcfde4440ae4099ebd9f35bc0d8d07245cede4440f6effaccd9f35bc091aee309cede44405b8af557d9f35bc02c5f3c28cdde4440e5428aa6d8f35bc0e5565238ccde444027c286a7d7f35bc0c8fb276ecbde444063258ba0d6f35bc051f9d7f2cade444015fe0c6fd6f35bc0aafc21eccade4440f85dc76ed5f35bc0fdcc6acbcade4440a13e13abd0f35bc00ebc5aeeccde444001023164d0f35bc0262c3b0ecdde44409c9e1caacef35bc0f0880ad5cdde44403175fcbccef35bc061b47d7ecede44409ccc2ececef35bc05b67d718cfde444075ef9705c9f35bc0e85d06add1de444099c2de1fcaf35bc0bb3c4272d7de44401adaa5b2cdf35bc0aa059bdfd5de44400298d7b6cdf35bc04490decbd8de4440b63176c2cbf35bc0509abcb7d8de44400314d9bdcbf35bc044b3fc0ae3de44402cd505bcccf35bc0f1b4a107e3de4440f51494fdcef35bc0b6f81400e3de4440b4531800cff35bc0d3399a7ee4de44403b56293dd3f35bc0f0805770e4de4440',-111.80981901,41.740957)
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
    # Stage 5: open-V wings (angled prisms inset in merged trace), not parallel slabs.
    # Centre block at V apex (south), wings splay NW and NE; brown window strips.
    def wing(ax,ay,bx,by,half=6.0,h=7.6):
        A=(X(ax),Y(ay)); B=(X(bx),Y(by))
        dx,dy=B[0]-A[0],B[1]-A[1]; L=(dx*dx+dy*dy)**0.5; px,py=-dy/L*half,dx/L*half
        pts=[(A[0]+px,A[1]+py),(B[0]+px,B[1]+py),(B[0]-px,B[1]-py),(A[0]-px,A[1]-py)]
        s.prism(pts,0,h,mat='wall',cap='roof')
        # parapet coping strips along both long edges + brown window strips/spandrels
        for sgn in (1,-1):
            p=(A[0]+sgn*px,A[1]+sgn*py); q=(B[0]+sgn*px,B[1]+sgn*py)
            s.B.strip(s.T(*p),s.T(*q),h-0.35,h+0.25,'accent',0.10)
            s.B.strip(s.T(*p),s.T(*q),4.55,4.85,'accent',0.08)
            for t in (0.14,0.30,0.46,0.62,0.78,0.92):
                s.win((p,q),t,1.5,1.25,4.45)
                s.win((p,q),t,1.5,5.05,7.25)
        # end elevation windows
        p=(B[0]+px,B[1]+py); q=(B[0]-px,B[1]-py)
        for t in (0.3,0.7):
            s.win((p,q),t,1.4,1.25,4.45); s.win((p,q),t,1.4,5.05,7.25)
    wing(0.41,0.22,0.19,0.74,half=5.0)
    wing(0.53,0.22,0.74,0.62,half=5.0)
    # 3-storey central entrance block at apex, stepped parapet, medallions
    vol(0.36,0.58,0.10,0.30,0,10.6); flat(0.36,0.58,0.10,0.30,10.6,par=0.55)
    vol(0.41,0.53,0.10,0.24,10.6,11.2); flat(0.41,0.53,0.10,0.24,11.2,par=0.3)
    winS(0.36,0.58,0.10,[0.5],2.6,0.3,3.9,'door')
    winS(0.36,0.58,0.10,[0.18,0.5,0.82],1.5,4.9,7.3)
    winS(0.36,0.58,0.10,[0.18,0.5,0.82],1.5,7.9,10.3,'arch')
    winS(0.36,0.58,0.10,[0.34,0.66],0.9,9.3,10.2,'disc')
    winN(0.36,0.58,0.30,[0.25,0.5,0.75],1.4,4.9,7.3)
    winN(0.36,0.58,0.30,[0.25,0.5,0.75],1.4,7.9,10.3,'arch')
    band(0.36,0.58,0.10,0.30,7.45,7.65,mat='accent',off=0.09)
    stepsS(0.36,0.58,0.10,t=0.5,w=3.6,top=0.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wings 2 stories, central block 3, from text/photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
