#!/usr/bin/env python3
"""Duquesne, Achille, House (93000990), 710 W. Midway, Filer, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1912 rock-faced cast-concrete-block house, irregular roofline, cast-stone lintels/sills, shingle roof, Gothic Revival surrounds in Queen Anne plan, diamond-shingle dormer surrounds S/E and south bargeboards, slender brick chimney centre of north hip, squared wrap-around flat-roof porch on fluted banded cast-stone columns, east broad plate window between columns + gabled dormer sash, south entry + plate window + gable sash in expanding Gothic bargeboard, shed dormers N/W hips, west plate window + narrow windows. Photos south/east/north.
MATCH: score 37.9 (>=34), dist 2.1m, 12.5x13.3m outline matches house+porch.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Broad plate windows single-pane (no invented grids); south entry widened, south gable 1/1 sash added with expanding Gothic bargeboard and diamond-shingle dormer surrounds; grey rock-faced cast-block wall colour; slender brick chimney centred on north hip; shed dormers embedded into N/W hips with cheeks seated on the slopes. Stage-6 fix: walls back to light rock-faced cast-concrete block (stage-3 colour [0.82,0.78,0.70], stone texture) with white baseColorFactor so rendered colour matches (no texture x factor charcoal double-darkening), plain sash accent.
"""
import math, sys
from pathlib import Path
REF="93000990"; NAME='Duquesne, Achille, House'; GERS="1f216b0c-3aaf-4c1c-8945-46dd52434d8a"
ANG=0; EAVE=4.1; TOTAL=8.6
MU0=-6.3; MU1=6.3; MV0=-6.6; MV1=6.6; W=MU1-MU0; D=MV1-MV0
WALL=[0.82,0.78,0.70,1]; ROOF=[0.34,0.29,0.25,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.6143515,42.571444)
FOOTPRINTS=[{'gersId': '1f216b0c-3aaf-4c1c-8945-46dd52434d8a', 'version': 4, 'outline': [[-114.614275, 42.571384], [-114.614275, 42.571504], [-114.614428, 42.571504], [-114.614428, 42.571384], [-114.614275, 42.571384]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
_ring=FOOTPRINTS[0]['outline'][:-1]
assert abs(sum(q[0] for q in _ring)/len(_ring)-ANCHOR[0])<1e-9
assert abs(sum(q[1] for q in _ring)/len(_ring)-ANCHOR[1])<1e-9
PTS=[[(lon-ANCHOR[0])*111320*math.cos(math.radians(ANCHOR[1])),(lat-ANCHOR[1])*110540] for lon,lat in _ring]
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Plain seated openings: trim surround + dark sash + one sash bar.
    def op(seg,t,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=dv,-du  # outward: right side of segment direction
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),(mat,.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            for i in range(1,bars+1):
                hm=h0+(h1-h0)*i/(bars+1)
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            for i in range(1,vbars+1):
                f=i/(vbars+1)-0.5
                if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),(mat,.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    def segS(u0,u1,v): return ((u0,v),(u1,v))
    def segN(u0,u1,v): return ((u1,v),(u0,v))
    def segE(u,v0,v1): return ((u,v0),(u,v1))
    def segW(u,v0,v1): return ((u,v1),(u,v0))
    def at(seg,pos):  # t for absolute u (horiz seg) or v (vert seg)
        (au,av),(bu,bv)=seg
        return (pos-au)/(bu-au) if abs(bu-au)>=abs(bv-av) else (pos-av)/(bv-av)
    def win(seg,pos,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0): op(seg,at(seg,pos),w,h0,h1,kind,mat,bars,vbars)
    def wins(seg,poss,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        for p in poss: win(seg,p,w,h0,h1,kind,mat,bars,vbars)


    s.walls(-5.2,5.2,-5.4,5.4,0.4,4.1)
    s.band(-5.2,5.2,-5.4,5.4,0,0.45,mat='roof',off=0.08)
    s.roof_hip(-5.2,5.2,-5.4,5.4,4.1,7.35,2.6,over=0.45)
    s.roof_gable(-3.4,0.6,-5.7,0.5,4.1,7.15,axis='v',over=0.35)
    s.roof_gable(-0.5,5.5,-2.8,1.2,4.1,6.75,axis='u',over=0.35)
    s.walls(-6.3,6.3,-6.6,-5.4,0.4,0.8,sides='SEW')
    s.walls(5.2,6.3,-6.6,5.4,0.4,0.8,sides='SEN')
    s.box(-6.5,6.5,-6.8,-5.2,3.35,3.58,mat='roof')
    s.box(5.0,6.5,-6.8,5.6,3.35,3.58,mat='roof')
    for u in (-6.0,-3.0,0.0,3.0,6.0): s.column(u,-6.35,0.8,3.35,0.18)
    for v in (-3.0,0.0,3.0,5.2): s.column(6.05,v,0.8,3.35,0.18)
    F=segS(-5.2,5.2,-5.4)
    win(F,2.6,1.35,0.7,3.15,vbars=1,bars=0)
    win(F,-2.6,2.5,1.05,3.2,bars=0)
    E=segE(5.2,-5.4,5.4); win(E,-0.8,2.7,1.05,3.2,bars=0); win(E,3.4,1.1,1.1,3.1,bars=1)
    win(segN(-5.2,5.2,5.4),0,1.0,1.2,3.1,bars=1)
    W=segW(-5.2,-5.4,5.4); win(W,0,2.3,1.05,3.2,bars=0); wins(W,[-4.2,4.2],0.7,1.2,3.1,bars=1)
    for sgn in (-1,1):
        a=(-1.4+sgn*2.05,-5.78); b=(-1.4,-5.78)
        x0,y0=s.T(*a); x1,y1=s.T(*b)
        s.B.g.quad('roof',[x0,4.05,-y0],[x1,7.2,-y1],[x1,6.85,-y1],[x0,3.78,-y0])
        s.box(-1.4+sgn*2.0-0.14,-1.4+sgn*2.0+0.14,-5.85,-5.65,3.55,4.1,mat='roof')
    s.box(-2.25,-0.55,-5.72,-5.58,4.45,6.55,mat='roof')
    win(segS(-5.2,5.2,-5.72),-1.4,0.95,4.65,6.35,bars=1)
    s.box(5.48,5.62,-1.65,0.05,4.25,6.2,mat='roof')
    win(segE(5.62,-2.8,1.2),-0.8,0.95,4.45,6.0,bars=1)
    s.walls(-1.05,1.05,3.55,5.55,4.35,5.95,sides='NEW')
    s.roof_shed_v(-1.05,1.05,3.55,5.55,6.3,5.9,over=0.16)
    win(segN(-1.05,1.05,5.55),0,0.95,4.7,5.75,bars=1)
    s.walls(-5.55,-3.55,-1.05,1.05,4.35,5.95,sides='SWN')
    s.roof_shed_u(-5.55,-3.55,-1.05,1.05,5.9,6.3,over=0.16)
    win(segW(-5.55,-1.05,1.05),0,0.95,4.7,5.75,bars=1)
    s.box(-0.31,0.31,3.35,3.97,6.2,8.45,mat='roof')
    s.box(-0.43,0.43,3.23,4.09,8.45,8.6,mat='trim')
    s.band(-5.2,5.2,-5.4,5.4,3.82,4.1,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.1m/total 8.6m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
