#!/usr/bin/env python3
"""Prairie School II (85002100), Prairie Ave., Coeur d'Alene, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 18x36ft rectangular gable-roofed wood-frame school, gable entry wing extending from center toward road (north) perpendicular to lateral dimension, metal over wood shingle, narrow clapboard, chimney straddling ridge offset right, entry stoop shed roof on figure-four brackets, projecting verges with figure-four brackets, open eaves exposed rafters, small semicircular window in east and west gable ends, window panels along south facade. Photo from northeast.
MATCH: chosen ee3d3999 score30.8 dist9.2m area151.9m2 T-ish outline over top-scored 834b9119 (300.3m2, too large for 18x36ft+entry wing) by size/shape convergence. Candidate ee3d3999-8698-4bb5-9dd1-f2e6e6e42e6c v4 score30.8 dist9.2m area151.9m2.
Anchor = footprint ring vertex-mean [-116.8587639, 47.744002585714284], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: inset documented 18x36ft (5.5x11m) main block on low plinth, entry wing shortened to a 4m projecting stem (was stretched to main-block length), stoop shed on brackets, semicircular gable windows, south window panels. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002100"; NAME="Prairie School II"; GERS="ee3d3999-8698-4bb5-9dd1-f2e6e6e42e6c"
ANG=0; EAVE=3.4; TOTAL=5.9
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.8587639,47.744002585714284)
FOOTPRINTS=[{'gersId': 'ee3d3999-8698-4bb5-9dd1-f2e6e6e42e6c', 'version': 4, 'outline': [[-116.8588114, 47.7440288], [-116.8588079, 47.7439088], [-116.8586765, 47.7439106], [-116.8586808, 47.7440566], [-116.85878, 47.7440553], [-116.8587793, 47.7440292], [-116.8588114, 47.7440288]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000a51b17c4f6365dc01da4f1553cdf4740f90269b5f6365dc0729a4f6738df47400056478ef4365dc0e912697638df4740006d50a0f4365dc0bdaf253f3ddf47405e9d6340f6365dc02ef53d343ddf4740d5fe733df6365dc070a24c593cdf4740a51b17c4f6365dc01da4f1553cdf4740",-116.8587639,47.744002585714284)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=1.5,-6.25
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

    s.walls(-4,7,-9,-3.5,0,EAVE); s.roof_gable(-4,7,-9,-3.5,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(0.2,3.4,-3.5,0.5,0,3.2); s.roof_gable(0.2,3.4,-3.5,0.5,3.2,5.2,axis='v',over=0.4)
    for u in (-2.8,-0.7,1.4,3.5,5.6): s.win(((u-0.65,-9),(u+0.65,-9)),0.5,1.05,1.0,2.9)
    s.win(((1.25,0.5),(2.35,0.5)),0.5,1.05,0.25,2.5,'door')
    s.win(((7,-6.65),(7,-5.85)),0.5,0.75,4.15,4.9,'disc')
    s.win(((-4,-5.85),(-4,-6.65)),0.5,0.75,4.15,4.9,'disc')
    for v in (-2.2,-0.8):
        s.win(((3.4,v-0.55),(3.4,v+0.55)),0.5,0.9,1.0,2.7)
        s.win(((0.2,v+0.55),(0.2,v-0.55)),0.5,0.9,1.0,2.7)
    for u in (-2,5.5): s.win(((u-0.6,-3.5),(u+0.6,-3.5)),0.5,1.0,1.0,2.9)
    s.box(0.5,3.1,0.5,1.7,2.75,2.92,mat='roof')
    for u in (0.7,2.9): s.box(u-0.09,u+0.09,1.42,1.64,2.28,2.78,mat='trim')
    s.chimney(4.6,-6.25,3.4,6.4,w=0.65,mat='roof')
    s.brackets(((6.8,-9.25),(-3.8,-9.25)),3.35,n=9)
    s.steps(((1.25,0.5),(2.35,0.5)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
