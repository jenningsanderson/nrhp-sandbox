#!/usr/bin/env python3
"""Episcopal Church of the Good Shepherd (2374 Grant Ave., Ogden).
Evidence: Episcopal Church of the Good Shepherd: thick cut-stone walls (Mendon), granite buttresses, Tudor stained-glass windows (11), steep wood-shingle roof, cupola/bell tower on ridge with wrought-iron dove, red double doors. Photo p.1 viewed: stone parish hall foreground, church with spire behind left - trace merges church+hall.
MATCH: Named candidate 3.0 m, score 62.0, margin 54.9; accepted but trace 1291 m2 / 65x38 m merges church and parish hall - model documented church nave + hall sub-volumes, not full trace fill; identity_held for merged trace.
Frame u/v at ANG=0 deg; anchor = footprint ring vertex-mean, never the
NRHP point. No procedural generator; explicit dimensions from evidence above.
Unseen elevations follow the documented bay rhythm; inference labelled above."""
import math, sys
from pathlib import Path
REF="73001864"; NAME='Episcopal Church of the Good Shepherd'; GERS="a0d5bfd7-9b74-41b1-a213-c95bdd266b0b"
ANG=0; EAVE=6.5; TOTAL=16
WALL=[0.62, 0.56, 0.48, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.16, 0.2, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-111.97271093, 41.22311387)
FOOTPRINTS=[
 {'gersId': 'a0d5bfd7-9b74-41b1-a213-c95bdd266b0b', 'version': 1, 'outline': [[-111.9728464, 41.2232447], [-111.9730371, 41.2232457], [-111.973038, 41.2231467], [-111.9729839, 41.2231464], [-111.9729837, 41.2231654], [-111.9728875, 41.2231649], [-111.9728889, 41.2230273], [-111.9730922, 41.2230284], [-111.9730933, 41.2229199], [-111.9727893, 41.2229182], [-111.972789, 41.2229405], [-111.9727522, 41.2229403], [-111.9727509, 41.2230614], [-111.9726861, 41.223061], [-111.9726862, 41.2230473], [-111.9726085, 41.2230468], [-111.9726087, 41.2230312], [-111.9725388, 41.2230308], [-111.9725386, 41.2230485], [-111.9724649, 41.223048], [-111.9724648, 41.2230601], [-111.9723553, 41.2230593], [-111.9723549, 41.2230957], [-111.9723171, 41.2230954], [-111.9723159, 41.2231891], [-111.9724929, 41.2231903], [-111.9724927, 41.2232093], [-111.9726493, 41.2232103], [-111.9726495, 41.2231889], [-111.9727245, 41.2231894], [-111.9727246, 41.2231819], [-111.9727824, 41.2231822], [-111.9727819, 41.223234], [-111.9727887, 41.223234], [-111.9727884, 41.2232579], [-111.9728462, 41.2232582], [-111.9728464, 41.2232447]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002500000001028c1d43fe5bc0afc04648939c4440dc92663d46fe5bc07f3caa50939c4440faf02c4146fe5bc0ec5a3112909c44403682435e45fe5bc02d1cad0f909c4440a1c26c5d45fe5bc0a44c0faf909c4440fbcbeec943fe5bc0bc8eddaa909c44400d09cecf43fe5bc0bece97288c9c444088bf812447fe5bc0230ad2318c9c44403bdd1e2947fe5bc05510a8a3889c444085590d2e42fe5bc073576595889c4440263acb2c42fe5bc0193a7650899c44402c87719241fe5bc0efbac84e899c4440e4a9fd8c41fe5bc0ffffa4468d9c44408631337d40fe5bc0ac014a438d9c444050919e7d40fe5bc0057b5dd08c9c4440f2d3b8373ffe5bc01dbd2bcc8c9c444086938f383ffe5bc06bfe4e498c9c4440d40561133efe5bc01700f4458c9c44403f468a123efe5bc0ff756eda8c9c444082806bdd3cfe5bc017b83cd68c9c4440b72000dd3cfe5bc07045bd3b8d9c4440e865b9113bfe5bc0ca4807358d9c4440bee60b103bfe5bc06ab05f668e9c4440dc7580713afe5bc0ab71db638e9c44405ff8776c3afe5bc06ea9de75919c4440e745dc523dfe5bc068a4ef7f919c4440528605523dfe5bc0dfd4511f929c44408c7ed9e23ffe5bc0af50b527929c4440213eb0e33ffe5bc0442a3174919c444026e1421e41fe5bc02de86278919c4440f140ae1e41fe5bc092c77839919c4440f6871c1142fe5bc05006fd3b919c444002a9030f42fe5bc079ad84ee929c4440c61a892b42fe5bc079ad84ee929c444067fb462a42fe5bc06d8901b7939c44406d42b51c43fe5bc02bc885b9939c444001028c1d43fe5bc0afc04648939c4440",-111.97271093,41.22311387)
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
    # Stage 5 fix: cupola seated on nave ridge centre, stepped buttresses,
    # 11 Tudor windows, church/hall split.
    a,b,c,d = U0+3,U0+27,CV-6,CV+6
    s.box(a-0.5,b+0.5,c-0.5,d+0.5,0,0.7,mat='trim')
    s.walls(a,b,c,d,0.7,6.5)
    s.roof_gable(a,b,c,d,6.5,11.5,axis='u',over=0.6)
    s.walls(a-2.6,a+1.4,CV-2.6,CV+2.6,0.7,10.5)
    s.pyramid(a-0.6,CV,2.3,2.9,10.5,15.6)
    s.cyl(a-0.6,CV,0.09,15.5,16.0,mat='trim',seg=8)
    s.walls(b+1.5,b+4.5,CV-2.5,CV+2.5,0.7,4.6)
    s.walls(b+4.5,b+21,c-1,d+1,0.7,5.2)
    s.roof_gable(b+4.5,b+21,c-1,d+1,5.2,9.2,axis='u',over=0.55)
    for u in (a+4,a+9,a+14,a+19):
        for vv in (c,d):
            sgn=-1 if vv==c else 1
            s.box(u-0.5,u+0.5,min(vv,vv+sgn*1.2),max(vv,vv+sgn*1.2),0.7,3.2,mat='wall')
            s.box(u-0.42,u+0.42,min(vv,vv+sgn*0.85),max(vv,vv+sgn*0.85),3.2,5.6,mat='wall')
    W(((a-2.6,CV-2.6),(a-2.6,CV+2.6)),[0.5],1.9,0.7,3.8,'gothic')
    for t in (0.14,0.32,0.5,0.68,0.86):
        W(((a,c),(b,c)),[t],1.4,2.0,5.8,'gothic'); W(((a,d),(b,d)),[t],1.4,2.0,5.8,'gothic')
    W(((a-2.6,CV-2.6),(a-2.6,CV+2.6)),[0.5],1.2,7.2,9.8,'gothic')
    for h0,h1 in ((1.8,3.6),(3.9,4.9)):
        W(((b+4.5,c-1),(b+21,c-1)),[0.2,0.45,0.7,0.9],1.3,h0,h1)
        W(((b+21,d+1),(b+4.5,d+1)),[0.1,0.3,0.55,0.8],1.3,h0,h1)
    nc=(a+b)/2
    s.box(nc-1.15,nc+1.15,CV-1.15,CV+1.15,10.5,11.6,mat='trim')
    s.cyl(nc,CV,0.9,11.5,12.9,seg=10); s.cone(nc,CV,1.15,12.9,14.6,seg=10)
    s.cyl(nc,CV,0.08,14.6,15.4,mat='trim',seg=8); s.box(nc-0.35,nc+0.35,CV-0.07,CV+0.07,15.05,15.2,mat='trim')
    s.band(a,b,c,d,6.1,6.5,mat='trim',off=0.12)
    s.steps(((a-2.6,CV-2.6),(a-2.6,CV+2.6)),0.5,w=2.6,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5 m, total 16 m from Section 7/photos scale vs footprint; Overture height None floors None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
