#!/usr/bin/env python3
"""Pleasant Valley School (91000985), 3501 E. 3100 N., Kimberly, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). One-story clapboard school, hipped wood-shingle roof, rock foundation, interior brick chimney centre of north slope, centre north double doors (six lights each, seven-light transom) under front-gabled porch with benches, front-gabled projections at both ends of north wall with shingled pediments, double-banked 2/2 windows flanking entry and in wings, south ten single-pane windows in two sets of five. Photos SW/NE/north porch.
MATCH: nearest 8.1m <=25m assumptive flagged (score 31.9); 22.1x12.7m outline matches school; privies/teacherage not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Both end front-gabled projections and the entry porch now project from the north wall with shingled pediments, porch benches and full double doors with seven-light transom; hip steepened to photo pitch; brick chimney centred on the north slope; rock foundation band; invented end windows removed; north windows plain double-banked 2/2 sash without grid blocks. Stage-6 fix: hip roof reduced (ridge 5.85m, eave overhang 0.32m, lighter shingle) so projecting end gables/porch read clear; brick chimney taller to 7.75m on north slope; white baseColorFactor over light clapboard texture (no double-darkening), plain sash accent.
"""
import math, sys
from pathlib import Path
REF="91000985"; NAME='Pleasant Valley School'; GERS="dd5e5659-8758-4ab5-bda5-fc4fcd6bd8a6"
ANG=0; EAVE=3.6; TOTAL=7.75
MU0=-11; MU1=11; MV0=-6.4; MV1=6.4; W=MU1-MU0; D=MV1-MV0
WALL=[0.90,0.88,0.83,1]; ROOF=[0.44,0.38,0.31,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.3634915,42.446564499999994)
FOOTPRINTS=[{'gersId': 'dd5e5659-8758-4ab5-bda5-fc4fcd6bd8a6', 'version': 4, 'outline': [[-114.363626, 42.446622], [-114.363626, 42.446507], [-114.363357, 42.446507], [-114.363357, 42.446622], [-114.363626, 42.446622]]}]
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


    s.walls(-11,11,-6.4,6.4,0.55,3.6)
    s.band(-11,11,-6.4,6.4,0,0.58,mat='roof',off=0.10)
    for u in range(-10,11,2):
        s.box(u-0.5,u+0.5,-6.58,-6.42,0.08,0.5,mat='trim')
        s.box(u-0.5,u+0.5,6.42,6.58,0.08,0.5,mat='trim')
    s.roof_hip(-11,11,-6.4,6.4,3.6,5.85,5.6,over=0.32)
    for u in (-8.6,8.6):
        s.walls(u-2.3,u+2.3,5.0,7.6,0.55,3.6,sides='NEW')
        s.roof_gable(u-2.3,u+2.3,4.4,7.6,3.6,5.55,axis='v',over=0.32)
        s.box(u-2.05,u+2.05,7.58,7.72,3.62,4.35,mat='roof')
        wins(segN(u-2.3,u+2.3,7.6),[u-0.95,u+0.95],0.92,1.3,3.1,bars=1,vbars=1)
    s.box(-2.15,2.15,6.4,8.55,0.35,0.78,mat='trim')
    for u in (-1.85,1.85):
        s.column(u,8.25,0.78,3.25,0.12)
        s.box(u-0.62,u+0.62,6.75,8.15,0.78,1.22,mat='roof')
    s.roof_gable(-2.15,2.15,6.1,8.55,3.25,4.35,axis='v',over=0.3)
    s.box(-1.85,1.85,8.53,8.67,3.28,3.95,mat='roof')
    F=segN(-11,11,6.4)
    win(F,0,1.95,0.78,3.02,vbars=1,bars=0)
    win(F,0,1.95,3.08,3.52,vbars=6,bars=0)
    wins(F,[-5.7,-4.45,4.45,5.7],0.98,1.3,3.1,bars=1,vbars=1)
    Sb=segS(-11,11,-6.4)
    wins(Sb,[-8.8,-7.6,-6.4,-5.2,-4.0,4.0,5.2,6.4,7.6,8.8],0.9,1.3,3.1,bars=0)
    s.box(-0.42,0.42,2.35,3.15,4.6,7.6,mat='roof')
    s.box(-0.55,0.55,2.22,3.28,7.6,7.75,mat='trim')
    s.band(-11,11,-6.4,6.4,3.38,3.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 7.75m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
