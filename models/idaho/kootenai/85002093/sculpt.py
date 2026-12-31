#!/usr/bin/env python3
"""Cedar Mountain School (85002093), Parks and Lewellyn Creek Rd., Athol, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 18x24ft one-room wood-frame school, gable roof corrugated metal, narrow shiplap, brick chimney west half of front interior wall, bank of large double-hung windows across two-thirds of east wall, open front porch with plain railing and 3-tread stair, no belfry or porch roof. Photo from southeast.
MATCH: top candidate score38.1 dist1.9m area159m2; outline 14.9x11.1m is far larger than documented 5.5x7.3m school, so massing fills outline extent and scale is flagged too-big rather than inset. Candidate b40f1c55-6d4b-488e-b4c4-3f617203bf6a v4 score38.1 dist1.9m area159.0m2.
Anchor = footprint ring vertex-mean [-116.63626814, 47.925882560000005], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: inset documented 18x24ft (5.5x7.3m) school inside 159m2 outline on low footprint plinth, steeper 43-degree gable, open porch deck/rail with no porch roof or floating columns, east window bank on inset face. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002093"; NAME="Cedar Mountain School"; GERS="b40f1c55-6d4b-488e-b4c4-3f617203bf6a"
ANG=0; EAVE=3.4; TOTAL=6.0
WALL=[0.93, 0.93, 0.91, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.63626814,47.925882560000005)
FOOTPRINTS=[{'gersId': 'b40f1c55-6d4b-488e-b4c4-3f617203bf6a', 'version': 4, 'outline': [[-116.636348, 47.9258444], [-116.6361511, 47.9258419], [-116.6361483, 47.9259398], [-116.6363453, 47.9259423], [-116.636348, 47.9258444]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000038f6ecb9285dc0a697bd1182f6474020741ab3b6285dc01de2c4fc81f64740fcf95ba7b6285dc04b88033285f64740a71da3e1b9285dc0d43dfc4685f647400038f6ecb9285dc0a697bd1182f64740",-116.63626814,47.925882560000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=1.45,1.05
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

    s.walls(-1.3,4.2,-2.6,4.7,0,EAVE); s.roof_gable(-1.3,4.2,-2.6,4.7,EAVE,TOTAL,axis='v',over=0.45)
    s.box(-1.0,3.9,-4.4,-2.6,0,0.45,mat='trim')
    for v in (-1.6,0.2,2.0,3.6): s.win(((4.2,v-0.7),(4.2,v+0.7)),0.5,1.1,1.0,2.9)
    s.win(((-0.6,-2.6),(0.8,-2.6)),0.5,1.05,0.45,2.6,'door')
    s.win(((1.8,-2.6),(3.4,-2.6)),0.5,1.1,1.0,2.9)
    s.win(((0.7,4.7),(2.3,4.7)),0.5,1.1,1.0,2.9)
    for v in (0.5,3.0): s.win(((-1.3,v+0.6),(-1.3,v-0.6)),0.5,0.95,1.0,2.9)
    s.rail(((-1.0,-4.3),(3.9,-4.3)),0.45,1.3,n=11)
    s.rail(((-1.0,-4.3),(-1.0,-2.7)),0.45,1.3,n=4)
    s.steps(((-0.6,-4.4),(0.8,-4.4)),0.5,w=1.6,top=0.45,n=3)
    s.chimney(-0.4,-1.6,2.8,6.3,w=0.6,mat='roof')
    s.band(-1.3,4.2,-2.6,4.7,0,0.4,mat='roof',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
