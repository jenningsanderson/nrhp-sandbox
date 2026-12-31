#!/usr/bin/env python3
"""US Post Office--Buhl Main (89000130), 830 Main, Buhl, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1940 one-story buff-brick post office on raised basement, SE front five flat-arched bays (centre recessed double-door entry, two tall window bays each side), granite steps flanked by square buttresses with bronze lanterns, sandstone frieze/cornice, hipped copper roof over front portion topped by square copper-and-glass cupola, flat tar roof rear, NE/SW sides four window bays (SW one bricked-in with small lights), rear loading platform. Photos front + both corners.
MATCH: score 39.3 (>=34), dist 0.7m, area 354m2; square 19.4x18.4m outline matches photo massing.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 44.8deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Tall glazed cupola seated on the front hip ridge with copper cap; hip confined to the front portion and rear roof flat dark tar inside a brick parapet; plain tall sash and recessed double door with two-panel transom (no grids); deepened sandstone frieze/cornice and distinguished raised basement; rear loading platform kept, floating canopy removed so nothing crosses rear windows; buff brick paler/less orange. Stage-6 fix: cupola rebuilt tall/slender/glazed (1.5m square, glazed 7.5-10.0m, copper cap to 10.75m) per photos; front/side sash narrowed to tall 1.15-1.2m; wall texture carries buff brick with white baseColorFactor (no double-darkening), plain sash accent [0.10,0.14,0.18].
"""
import math, sys
from pathlib import Path
REF="89000130"; NAME='US Post Office--Buhl Main'; GERS="7bdbe93c-1175-48e9-9577-466261b6ad58"
ANG=44.8; EAVE=5.6; TOTAL=10.75
MU0=-9.7; MU1=9.7; MV0=-9.2; MV1=9.2; W=MU1-MU0; D=MV1-MV0
WALL=[0.83,0.71,0.53,1]; ROOF=[0.28,0.45,0.40,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-114.75877,42.600032999999996)
FOOTPRINTS=[{'gersId': '7bdbe93c-1175-48e9-9577-466261b6ad58', 'version': 4, 'outline': [[-114.758933, 42.60003], [-114.758774, 42.599913], [-114.758607, 42.600036], [-114.758766, 42.600153], [-114.758933, 42.60003]]}]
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


    s.walls(-9.7,9.7,-9.2,9.2,0,5.6)
    s.band(-9.7,9.7,-9.2,9.2,0,1.15,mat='wall',off=0.10)
    s.band(-9.7,9.7,-9.2,9.2,1.15,1.32,mat='trim',off=0.12)
    s.roof_hip(-9.7,9.7,-9.2,-0.5,5.6,7.45,3.0,over=0.35)
    s.box(-9.55,9.55,-0.5,9.05,5.52,5.72,mat='accent')
    s.walls(-9.7,9.7,-0.5,9.2,5.6,6.05,sides='EWN')
    s.band(-9.7,9.7,-0.5,9.2,6.05,6.18,mat='trim',off=0.08)
    s.box(-0.95,0.95,-5.8,-3.9,7.2,7.5,mat='roof')
    s.box(-0.75,0.75,-5.6,-4.1,7.5,10.0,mat='accent')
    for u in (-0.75,0.75):
        for v in (-5.6,-4.1): s.box(u-0.09,u+0.09,v-0.09,v+0.09,7.45,10.05,mat='roof')
    s.box(-0.05,0.05,-5.67,-5.53,7.5,10.0,mat='roof')
    s.box(-0.05,0.05,-4.17,-4.03,7.5,10.0,mat='roof')
    s.box(-0.82,-0.68,-4.9,-4.8,7.5,10.0,mat='roof')
    s.box(0.68,0.82,-4.9,-4.8,7.5,10.0,mat='roof')
    for h in (8.3,9.15):
        s.box(-0.82,0.82,-5.67,-5.53,h,h+0.09,mat='roof')
        s.box(-0.82,0.82,-4.17,-4.03,h,h+0.09,mat='roof')
        s.box(-0.82,-0.68,-5.67,-4.03,h,h+0.09,mat='roof')
        s.box(0.68,0.82,-5.67,-4.03,h,h+0.09,mat='roof')
    s.box(-0.92,0.92,-5.77,-3.93,10.0,10.18,mat='roof')
    s.pyramid(0,-4.85,0.98,0.98,10.18,10.75)
    F=segS(-9.7,9.7,-9.2)
    wins(F,[-7.8,-3.9,3.9,7.8],1.15,1.65,4.95,bars=1)
    win(F,0,2.0,0.95,3.65,vbars=1,bars=0)
    win(F,0,2.0,3.82,4.95,vbars=1,bars=0)
    wins(segE(9.7,-9.2,9.2),[-6.5,-2.2,2.6,6.8],1.2,1.65,4.95,bars=1)
    wins(segW(-9.7,-9.2,9.2),[-6.5,2.6,6.8],1.2,1.65,4.95,bars=1)
    wins(segW(-9.7,-9.2,9.2),[-3.6,-0.8],0.6,2.7,4.2,bars=0)
    wins(segN(-9.7,9.7,9.2),[-5.5,5.5],1.2,1.65,4.95,bars=1)
    win(segN(-9.7,9.7,9.2),0.8,2.4,1.15,3.5,vbars=1,bars=0)
    for u in (-2.0,2.0):
        s.box(u-0.48,u+0.48,-10.7,-9.2,0,1.75,mat='wall')
        s.box(u-0.56,u+0.56,-10.78,-9.12,1.75,1.92,mat='trim')
        s.cyl(u,-9.95,0.17,1.92,2.55,mat='accent',seg=8)
    s.box(-1.55,1.55,-11.0,-9.2,0,0.92,mat='trim')
    s.box(-1.25,1.25,-10.55,-9.2,0.92,1.08,mat='trim')
    s.box(-4.5,5.5,9.2,11.0,0,1.12,mat='trim')
    s.box(5.5,6.6,9.2,11.0,0,0.55,mat='trim')
    s.band(-9.7,9.7,-9.2,9.2,4.98,5.48,mat='trim',off=0.13)
    s.band(-9.7,9.7,-9.2,9.2,5.48,5.68,mat='trim',off=0.20)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 10.75m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
