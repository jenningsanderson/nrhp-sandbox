#!/usr/bin/env python3
"""Morse, Burton, House (93000992), 136 Tenth Ave. N., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1908 Colonial Revival 1.5-story weatherboard house, gabled front (NE) with flared cornice returns, central classical portico on paired square columns on brick piers, plain entablature flat roof, three brick steps, four-panel door with pilasters, flanking three-sided flat-roof bays each four 4/4 sash, attic arched 4/1 window with keystone, east five grouped sash + square bay four grouped sash, slender rear chimney, north flared exterior chimney + two 1/1 rear, rear door/paired+triple sash, asphalt roof, stucco foundation. Photos NE/east/west.
MATCH: score 90 point-in-footprint, 169.8m2; rotated square outline 14.4x12.0m in frame, house inset, garage (contributing, rear) not in outline/not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 42.4deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Portico restored with paired square columns on brick piers, plain entablature, brick steps and four-panel door; each front three-sided bay carries four 4/4 sash on three faces; east square bay projects with four grouped sash separated from the five grouped sash; brick chimneys at documented size with north exterior flare; roof pitch/eave reduced to photo proportion with flared cornice returns. Stage-6 fix: roof pitch reduced (ridge 6.15m) and eaves narrowed (overhang 0.18m); portico door plain light four-panel (no window grid) between widened paired columns on brick piers; bay sash plain 1x1 bars; white baseColorFactor over light weatherboard texture, plain sash accent.
"""
import math, sys
from pathlib import Path
REF="93000992"; NAME='Morse, Burton, House'; GERS="f0f21b9e-cfb8-4cbf-970b-0791648c29a0"
ANG=42.4; EAVE=3.9; TOTAL=7.2
MU0=-7.2; MU1=7.2; MV0=-6; MV1=6; W=MU1-MU0; D=MV1-MV0
WALL=[0.90,0.88,0.84,1]; ROOF=[0.32,0.29,0.26,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.46214485,42.5626151)
FOOTPRINTS=[{'gersId': 'f0f21b9e-cfb8-4cbf-970b-0791648c29a0', 'version': 1, 'outline': [[-114.4620313, 42.5626191], [-114.4621299, 42.5626981], [-114.4622584, 42.5626111], [-114.4621598, 42.5625321], [-114.4620313, 42.5626191]]}]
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


    s.walls(-6.4,5.6,-4.6,4.6,0.45,3.9)
    s.band(-6.4,5.6,-4.6,4.6,0,0.5,mat='roof',off=0.08)
    s.roof_gable(-6.4,5.6,-4.6,4.6,3.9,6.15,axis='u',over=0.18)
    for v in (-4.82,4.82):
        s.box(4.9,5.95,v-0.15,v+0.15,3.72,4.02,mat='trim')
        s.box(5.55,5.95,v-0.15,v+0.15,3.42,3.72,mat='trim')
    s.box(5.6,7.15,-1.75,1.75,0.45,0.88,mat='trim')
    s.box(5.45,7.35,-1.95,1.95,3.52,3.82,mat='trim')
    s.box(5.45,7.35,-1.95,1.95,3.82,3.96,mat='roof')
    for v in (-1.62,-1.05,1.05,1.62):
        s.box(6.78,7.12,v-0.24,v+0.24,0.45,1.28,mat='roof')
        s.box(6.86,7.04,v-0.13,v+0.13,1.28,3.52,mat='trim')
    for i in range(3):
        s.box(7.15+i*0.3,7.45+i*0.3,-0.95,0.95,0,0.88-(i+1)*0.29,mat='roof')
    F=segE(5.6,-4.6,4.6)
    win(F,0,1.18,0.88,3.25,mat='wall',bars=2,vbars=0)
    for v in (-0.82,0.82):
        s.box(5.58,5.76,v-0.13,v+0.13,0.88,3.35,mat='trim')
    win(F,0,0.85,4.65,6.05,kind='arch',bars=1)
    s.box(5.58,5.78,-0.16,0.16,6.02,6.32,mat='trim')
    for v in (-3.1,3.1):
        s.prism([(5.6,v-1.55),(6.75,v-0.95),(6.75,v+0.95),(5.6,v+1.55)],0.45,3.45,mat='wall',cap='roof')
        win(segE(6.75,v-0.95,v+0.95),v-0.48,0.72,1.25,3.1,bars=1,vbars=1)
        win(segE(6.75,v-0.95,v+0.95),v+0.48,0.72,1.25,3.1,bars=1,vbars=1)
        op(((5.6,v-1.55),(6.75,v-0.95)),0.5,0.72,1.25,3.1,bars=1,vbars=1)
        op(((6.75,v+0.95),(5.6,v+1.55)),0.5,0.72,1.25,3.1,bars=1,vbars=1)
    E=segS(-6.4,5.6,-4.6)
    wins(E,[1.5,2.45,3.4,4.35,5.15],0.78,1.25,3.1,bars=1)
    s.walls(-4.6,-1.4,-5.75,-4.6,0.45,3.45,sides='SEW')
    s.box(-4.78,-1.22,-5.93,-4.42,3.45,3.66,mat='roof')
    wins(segS(-4.6,-1.4,-5.75),[-4.0,-3.05,-2.1,-1.75],0.72,1.35,3.05,bars=1)
    win(segE(-1.4,-5.75,-4.6),-5.18,0.72,1.35,3.05,bars=1)
    win(segW(-4.6,-5.75,-4.6),-5.18,0.72,1.35,3.05,bars=1)
    N=segN(-6.4,5.6,4.6)
    wins(N,[-4.6,-3.4],0.9,1.25,3.1,bars=1); wins(N,[2.2,3.6],0.9,1.25,3.1,bars=1)
    R=segW(-6.4,-4.6,4.6)
    win(R,-2.6,1.05,0.5,2.9,vbars=1,bars=0)
    wins(R,[2.6,3.7],0.85,1.25,3.1,bars=1)
    wins(R,[-0.6,0.3,1.2],0.75,1.45,3.0,bars=1)
    s.box(2.75,3.65,4.6,5.3,0,2.2,mat='roof')
    s.box(2.88,3.52,4.6,5.18,2.2,6.35,mat='roof')
    s.box(2.76,3.64,4.52,5.3,6.35,6.55,mat='trim')
    s.box(-5.95,-5.35,-3.7,-3.1,5.0,7.05,mat='roof')
    s.box(-6.06,-5.24,-3.81,-2.99,7.05,7.2,mat='trim')
    s.band(-6.4,5.6,-4.6,4.6,3.66,3.9,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m/total 7.2m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
