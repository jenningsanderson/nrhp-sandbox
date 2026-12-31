#!/usr/bin/env python3
"""Upper Twin Lakes School (85002102), Twin Lakes Rd., Silver Sands Beach, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). Square 28x28ft one-story school on raised basement, 10x16ft wing from north end of west facade, pyramidal hipped roof with hipped dormer with two multi-light windows midway down front (south) slope, open hip-roofed porch over two-thirds of south facade on four clapboard piers, nine-tread stair, balustrade, seven 9/9 windows nearly covering east facade, five on west, multi-light window each side of nine-light glass-paneled front door with transom. Photo from southeast.
MATCH: top candidate score30.0 dist10.0m area263.6m2 vs documented ~90m2+wing; merged outline, massing fills extent with porch/wing to edges. Candidate 84298943-4533-464a-a44d-29af14b1cde0 v4 score30.0 dist10.0m area263.6m2.
Anchor = footprint ring vertex-mean [-116.91148809999999, 47.89457311111111], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: inset documented 28x28ft (8.5m square) school plus 10x16ft wing inside 263.6m2 outline on low plinth, pyramidal roof lowered to 7.0m, hip-roofed porch over two-thirds of south facade on clapboard piers, seven east windows, front dormer seated in slope. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002102"; NAME="Upper Twin Lakes School"; GERS="84298943-4533-464a-a44d-29af14b1cde0"
ANG=0; EAVE=4.6; TOTAL=7.0
WALL=[0.93, 0.93, 0.91, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.91148809999999,47.89457311111111)
FOOTPRINTS=[{'gersId': '84298943-4533-464a-a44d-29af14b1cde0', 'version': 4, 'outline': [[-116.9115191, 47.8946052], [-116.9115915, 47.8946047], [-116.911589, 47.8944644], [-116.9113664, 47.8944662], [-116.9113694, 47.8946388], [-116.9114606, 47.8946381], [-116.9114594, 47.8945679], [-116.9115184, 47.8945675], [-116.9115191, 47.8946052]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000007b0b3554563a5dc0706a566c82f24740f1f3df83573a5dc088ac246882f247402d996379573a5dc0d7b738cf7df2474017abbcd3533a5dc04e3052de7df24740cfe451e0533a5dc0c9dd318683f24740ec25d75e553a5dc0b7a0528083f247406fa8ce59553a5dc09446713381f24740f26c4551563a5dc04148163081f247407b0b3554563a5dc0706a566c82f24740",-116.91148809999999,47.89457311111111)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=1.75,-1.75
    def _plain(seg,t,w,h0,h1,kind='rect',mat=None):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        horiz=abs(du)>=abs(dv)
        for fw,r0,r1 in rows:
            ww=w*fw
            for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
        if kind not in ('disc',):
            hm=h0+(h1-h0)*.58
            if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
            else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if w>1.45:
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
    s.win=_plain
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    s.prism(_fp,0,0.35,mat='trim',cap='trim')  # stage-5: merged/oversize remainder demoted to low plinth

    s.walls(-2.5,6,-6,2.5,0,EAVE); s.pyramid(1.75,-1.75,4.6,4.6,EAVE,TOTAL,mat='roof')
    s.walls(-5.5,-2.5,-0.5,4.4,0,3.6); s.roof_hip(-5.5,-2.5,-0.5,4.4,3.6,5.0,1.3,over=0.35)
    s.box(-2,3.7,-8.2,-6,0,1.5,mat='wall')
    for u in (-1.7,0.1,1.9,3.4): s.box(u-0.28,u+0.28,-8.0,-7.55,1.5,3.85,mat='wall')
    s.roof_hip(-2.2,3.9,-8.4,-5.9,3.85,4.85,1.6,over=0.3)
    for i in range(7):
        v=-5.2+i*1.18; s.win(((6,v-0.55),(6,v+0.55)),0.5,0.8,2.0,4.1)
    for v in (-5.2,-3.9,-2.6,-1.3): s.win(((-2.5,v+0.55),(-2.5,v-0.55)),0.5,0.8,2.0,4.1)
    for v in (1.0,3.0): s.win(((-5.5,v+0.55),(-5.5,v-0.55)),0.5,0.85,1.6,3.3)
    s.win(((-4.6,4.4),(-3.4,4.4)),0.5,0.9,1.6,3.3)
    s.win(((0.2,-6),(1.4,-6)),0.5,1.15,1.5,3.9,'door')
    for u in (-0.9,2.5,4.8): s.win(((u-0.55,-6),(u+0.55,-6)),0.5,0.9,2.0,4.1)
    for u in (0,3.5): s.win(((u+0.55,2.5),(u-0.55,2.5)),0.5,0.9,2.0,4.1)
    s.dormer(1.75,-5.5,'S',4.6,w=2.4,h=1.1,depth=1.5)
    s.box(1.68,1.82,-5.72,-5.5,4.9,5.55,mat='trim')
    s.band(-2.5,6,-6,2.5,0,1.5,mat='roof',off=0.07)
    s.band(-5.5,-2.5,-0.5,4.4,0,1.2,mat='roof',off=0.07)
    s.rail(((-1.9,-8.05),(3.6,-8.05)),1.5,2.45,n=11)
    s.steps(((0.2,-8.2),(1.4,-8.2)),0.5,w=2.0,top=1.5,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
