#!/usr/bin/env python3
"""Gray, John P. and Stella, House (88000272), 521 S. Thirteenth St., Coeur d'Alene, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 2.5-story Tudor Revival wood-frame house, long rectangular plan 120ft horizontal axis, projecting gabled pavilions, tall central cross gable above main ridge, dark vertical half-timbering against white plaster, entrance pavilion offset west of central cross gable with leaded sidelights and bellcast roof on carved brackets, large leaded window panel second story, second small cross gable west forming T wing attached at second story only over open porte-cochere, east wing shorter, timbering upper third of facades, wood-shingle roof, leaded lights. Photo from north.
MATCH: nearest candidate score20.9 dist19.1m area297.6m2 bbox22.7x13.8m is shorter than documented 36.6m axis (porte-cochere/open wing likely unfootprinted); identity assumptive, flagged unsure-match. Candidate e6cec4d1-9fef-4beb-984b-454dea242df0 v4 score20.9 dist19.1m area297.6m2.
Anchor = footprint ring vertex-mean [-116.76823542, 47.66896168], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: roof pavilions simplified to documented forms on the assumptive (unsure-match) footprint: one long main gable, one projecting central cross gable, lower hipped entrance pavilion west of it with leaded panel, west T wing at second story only over open porte-cochere on grounded columns, regular half-timbering upper front. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="88000272"; NAME="Gray, John P. and Stella, House"; GERS="e6cec4d1-9fef-4beb-984b-454dea242df0"
ANG=0; EAVE=6.4; TOTAL=10.0
WALL=[0.94, 0.94, 0.92, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-116.76823542,47.66896168)
FOOTPRINTS=[{'gersId': 'e6cec4d1-9fef-4beb-984b-454dea242df0', 'version': 4, 'outline': [[-116.7683533, 47.6690116], [-116.7683575, 47.6688915], [-116.7680586, 47.6688868], [-116.7680544, 47.6690069], [-116.7683533, 47.6690116]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000084d151b32c315dc083520f2ca2d54740b988efc42c315dc04489963c9ed54740571a42df27315dc0f15c29159ed547402163a4cd27315dc03026a204a2d5474084d151b32c315dc083520f2ca2d54740",-116.76823542,47.66896168)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=2,-1.5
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

    s.walls(-3,12.5,-6,3,0,EAVE); s.roof_gable(-3,12.5,-6,3,EAVE,9.2,axis='u',over=0.45)
    s.walls(-9,-3,-4.5,2.5,3.1,6.2); s.roof_gable(-9,-3,-4.5,2.5,6.2,8.6,axis='v',over=0.45)
    s.box(-9,-3,-4.5,2.5,2.95,3.15,mat='trim')
    for (u,v) in ((-8.6,2.1),(-8.6,-4.1),(-3.4,2.1),(-3.4,-4.1)): s.column(u,v,0,3.1,r=0.22)
    s.walls(2,7,3,4.4,0,7.2); s.roof_gable(2,7,3,4.4,7.2,TOTAL,axis='v',over=0.4)
    s.walls(-2.2,1.4,3,4.8,0,6.0); s.roof_hip(-2.2,1.4,3,4.8,6.0,7.3,1.4,over=0.35)
    s.win(((-1.05,4.8),(0.25,4.8)),0.5,1.25,0.25,3.0,'door')
    for u in (-1.65,0.85): s.win(((u-0.25,4.8),(u+0.25,4.8)),0.5,0.45,0.6,2.9)
    s.win(((-1.35,4.8),(0.55,4.8)),0.5,1.9,3.9,5.6)
    s.win(((3.8,4.4),(5.2,4.4)),0.5,1.4,1.1,3.1)
    s.win(((3.8,4.4),(5.2,4.4)),0.5,1.4,4.0,6.4)
    for u in (9,11.5):
        s.win(((u-0.55,3),(u+0.55,3)),0.5,0.9,1.1,3.1)
        s.win(((u-0.55,3),(u+0.55,3)),0.5,0.9,4.0,5.9)
    for u in (0,4,8,11.5):
        s.win(((u+0.55,-6),(u-0.55,-6)),0.5,0.9,1.1,3.1)
        s.win(((u+0.55,-6),(u-0.55,-6)),0.5,0.9,4.0,5.9)
    for v in (-3,0.5):
        s.win(((12.5,v-0.55),(12.5,v+0.55)),0.5,0.9,1.1,3.1)
        s.win(((12.5,v-0.55),(12.5,v+0.55)),0.5,0.9,4.0,5.9)
    for u in (-7.5,-5): s.win(((u-0.5,2.5),(u+0.5,2.5)),0.5,0.85,3.9,5.7)
    s.win(((-9,-1.5),(-9,-0.5)),0.5,0.85,3.9,5.7)
    for u in range(-2,13,2): s.box(u-0.11,u+0.11,3.0,3.18,4.1,6.4,mat='roof')
    s.band(-3,12.5,-6,3,4.05,4.3,mat='roof',off=0.08)
    s.band(-3,12.5,-6,3,6.15,6.4,mat='roof',off=0.08)
    s.chimney(9,-1.5,6.0,9.8,w=0.85,mat='roof')
    s.steps(((-1.05,4.8),(0.25,4.8)),0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
