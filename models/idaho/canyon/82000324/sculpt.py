#!/usr/bin/env python3
"""Idaho State Sanitarium Administration Building (82000324), NE of Nampa on 11th Ave., N., Nampa, Idaho.
Evidence (Section 7 read, Photos viewed): two-story stone, rectangular 124ft8in x 47ft2in, hip-and-ridge roof long lateral ridge, shallow outset front, fifteen bays, middle eleven outset five round-arched windows each side of broader Tudor-arched entrance, monumental portico four Tuscan columns three bays low hipped roof, hip dormers pairs rectangular windows clapboard, modillion eaves, rock-faced stone alternating courses, first floor round-arched, second rectangular bracketed sills, terrace front/sides, very large utilitarian rear addition. Photo view from west.
MATCH: point-in campus merged outline score90 area3917m2; documented 38x14.4m block inset at west/front near NRHP point u22..60, campus additions demoted low slabs.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -131deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000324"; NAME='Idaho State Sanitarium Administration Building'; GERS="537c2f71-aa47-415f-819e-8295c3b7c36d"
ANG=-131; EAVE=8.2; TOTAL=12.0
WALL=[0.56, 0.52, 0.47, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
CENTER=(41, 0)
ANCHOR=(-116.530922321,43.602695410)
FOOTPRINTS=[
 {'gersId': '537c2f71-aa47-415f-819e-8295c3b7c36d', 'version': 2, 'outline': [[-116.5312728, 43.602561], [-116.5313686, 43.6026219], [-116.5315379, 43.6024824], [-116.5311596, 43.6022416], [-116.5309998, 43.6023731], [-116.531117, 43.6024477], [-116.5310244, 43.602524], [-116.5307387, 43.6023421], [-116.5305967, 43.6024591], [-116.530871, 43.6026337], [-116.5307587, 43.6027262], [-116.5306448, 43.6026537], [-116.5305536, 43.6027288], [-116.530446, 43.6026603], [-116.5304618, 43.6026473], [-116.5304223, 43.6026221], [-116.5302564, 43.6027588], [-116.5308483, 43.6031357], [-116.5310591, 43.6029621], [-116.5311455, 43.6030171], [-116.5311809, 43.6029879], [-116.5312019, 43.6029706], [-116.5309779, 43.6028279], [-116.5309134, 43.602881], [-116.5308601, 43.6028471], [-116.5309729, 43.6027542], [-116.5310908, 43.6028292], [-116.5311737, 43.6027609], [-116.5310927, 43.6027094], [-116.5312728, 43.602561]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001e0000004750a15f00225dc02b6c06b820cd4540c3c771f101225dc03c2de4b622cd454069458ab704225dc03235ae241ecd454036bdd584fe215dc03625b44016cd4540afcb95e6fb215dc0bd3ece8f1acd4540605628d2fd215dc0748698011dcd454032d8c34dfc215dc00e87a5811fcd45402ece739ff7215dc08240c28b19cd45406577dc4bf5215dc0bbd639611dcd454045d95bcaf9215dc0d67be01923cd454052a456f3f7215dc09fb8d22126cd4540b8729b15f6215dc01d28a6c123cd45409b311697f4215dc0bd2da23726cd4540d192c7d3f2215dc07c8c03f923cd4540bfb10c16f3215dc0e842f68b23cd45406ce45f70f2215dc065ac91b822cd4540a91f8ab8ef215dc027b04a3327cd4540c8e8256bf9215dc06946f58c33cd454090af4edffc215dc01e1db2dc2dcd4540b9fab149fe215dc0e2b611aa2fcd4540a1702cdefe215dc01e311fb52ecd4540ad044136ff215dc089b9ff232ecd454085d9ba8afb215dc0e5cef17629cd45408680327cfa215dc09c3061342bcd45401510a49cf9215dc0857e01182acd4540fc23c275fb215dc06943b40c27cd4540374d4464fd215dc07489d98129cd4540b37ff9bffe215dc05d67e84427cd45403d693c6cfd215dc0f3fee49425cd45404750a15f00225dc02b6c06b820cd4540",-116.530922321,43.602695410)
T,_th=uv_transform(ANG)
def pediment(s,u0,u1,v,h0,h1):
    s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
        # Plain sash helper: seated dark glazing + trim surround, outward
        # from the model centre (not merged-envelope centroid). No fan
        # triangulation; bars only where the caller documents them.
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if bars>=1 and kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if bars>=2 and kind!='disc':
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    return s
def build_massing(s):
    s.walls(-8,20,-9,9,0,1.1,mat='roof'); s.box(-8.2,20.2,-9.2,9.2,1.1,1.35,mat='roof')  # demoted campus slab, shrunk+lowered
    s.walls(22,60,-7,7,0,EAVE)                                                              # 38x14m block
    s.walls(27,55,-8.2,-7,0,EAVE)                                                           # outset front
    s.roof_hip(22,60,-7,7,EAVE,TOTAL,8.0,over=0.5)
    s.box(35.8,46.2,-11.7,-8.0,6.9,7.4,mat='trim'); s.roof_hip(36,46,-11.5,-8.2,7.4,8.7,3.4,over=0.4)  # open portico entablature+hip
    s.box(22,60,-9.5,8.5,0,0.55,mat='trim')                                                  # terrace
def build_openings(s):
    F=((27,-8.2),(55,-8.2))
    for t in (0.08,0.18,0.28,0.38,0.62,0.72,0.82,0.92):
        s.win(F,t,1.35,1.1,3.9,'arch'); s.win(F,t,1.25,5.0,7.2,'rect',bars=1)
    s.win(((36,-8.2),(46,-8.2)),0.5,2.4,0.55,4.3,'arch')  # Tudor entrance behind open columns
    for seg in (((60,-7),(60,7)),((22,7),(22,-7))):
        for t in (0.3,0.65): s.win(seg,t,1.3,1.1,3.9,'arch'); s.win(seg,t,1.2,5.0,7.2,'rect',bars=1)
def build_refinement(s):
    for uu in (37.2,40.2,43.2,45.2): s.column(uu,-11.2,0.55,7.4,r=0.30)
    for uu in (30,52): s.dormer(uu,-5.4,'S',EAVE+0.7,w=2.6,h=1.7,depth=2.2)
    s.band(22,60,-8.2,7,EAVE-0.5,EAVE-0.08,mat='trim',off=0.16)
    s.steps(((36,-11.5),(46,-11.5)),0.5,w=5.0,top=0.55,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 12.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
