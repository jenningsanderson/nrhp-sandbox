#!/usr/bin/env python3
"""Finch, John A., Caretakers House (87001562), 2160 Finch Rd., Hayden Lake, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). One-story Swiss Chalet wood-frame caretaker house, L plan: ca1903-04 east-west wing approx25x42ft moderately pitched asphalt-shingle gable, projecting verges exposing rafters on decoratively sawed consoles, entry door on east gable flanked/above by ornamentally trimmed windows under shed-roofed porch cover, similar west gable without porch, horizontal shiplap rustic siding, false double-notched corner timbering, north facade four ornamentally trimmed windows under gable dormer breaking north slope. Photo from northwest in snow.
MATCH: top candidate score36.3 dist3.7m area336.8m2 L-ish outline larger than documented wing; both wings laid to outline, split inferred. Candidate 8a214df4-d4bd-4c51-b6d1-cd093f714ce3 v4 score36.3 dist3.7m area336.8m2.
Anchor = footprint ring vertex-mean [-116.7574305, 47.75830217272728], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: documented 25x42ft (7.6x12.8m) east-west chalet wing dominant inside 336.8m2 outline on low plinth, L wing shortened/lowered with windows (no long blank invented wing), east-gable entry under bracketed shed cover, north dormer breaking slope, corner timbering and eave brackets. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="87001562"; NAME="Finch, John A., Caretakers House"; GERS="8a214df4-d4bd-4c51-b6d1-cd093f714ce3"
ANG=0; EAVE=3.8; TOTAL=7.0
WALL=[0.45, 0.36, 0.27, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.7574305,47.75830217272728)
FOOTPRINTS=[{'gersId': '8a214df4-d4bd-4c51-b6d1-cd093f714ce3', 'version': 4, 'outline': [[-116.7573265, 47.7583436], [-116.7573747, 47.7583435], [-116.7573748, 47.7584021], [-116.7576014, 47.7584019], [-116.7576011, 47.7581784], [-116.7575005, 47.7581784], [-116.7575007, 47.7582695], [-116.7574014, 47.7582696], [-116.7574015, 47.7582966], [-116.7573264, 47.7582967], [-116.7573265, 47.7583436]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000003a79910978305dc0c290306711e1474057d4bbd378305dc02dd1596611e14740213427d478305dc0de5bec5113e14740d819958a7c305dc0b5dc3e5013e1474079fa52897c305dc04d4464fd0be14740098d60e37a305dc04d4464fd0be147409d4c37e47a305dc0f20698f90ee1474075bcb84379305dc087c66efa0ee147403f1c244479305dc081d5ecdc0fe147406f19260978305dc01695c3dd0fe147403a79910978305dc0c290306711e14740",-116.7574305,47.75830217272728)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=-2.6,6.8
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

    s.walls(-9,3.8,3,10.6,0,EAVE); s.roof_gable(-9,3.8,3,10.6,EAVE,TOTAL,axis='u',over=0.65)
    s.walls(-9,-3.5,-4,3,0,3.4); s.roof_gable(-9,-3.5,-4,3,3.4,5.8,axis='v',over=0.5)
    for u in (-7,-4.5,-2,0.5): s.win(((u-0.55,10.6),(u+0.55,10.6)),0.5,0.9,1.2,3.1)
    for u in (-1,1.5): s.win(((u-0.55,3),(u+0.55,3)),0.5,0.9,1.2,3.1)
    s.win(((3.8,6.25),(3.8,7.35)),0.5,1.1,0.2,2.8,'door')
    for v in (4.9,8.7): s.win(((3.8,v-0.45),(3.8,v+0.45)),0.5,0.75,1.3,2.9)
    s.win(((3.8,6.35),(3.8,7.25)),0.5,0.9,4.2,5.4)
    for v in (5.5,8.2): s.win(((-9,v+0.55),(-9,v-0.55)),0.5,0.9,1.2,3.1)
    for v in (-2,0.5):
        s.win(((-9,v+0.55),(-9,v-0.55)),0.5,0.9,1.1,2.9)
        s.win(((-3.5,v-0.55),(-3.5,v+0.55)),0.5,0.9,1.1,2.9)
    for u in (-7.5,-5): s.win(((u-0.55,-4),(u+0.55,-4)),0.5,0.9,1.1,2.9)
    s.dormer(-2.5,10.3,'N',4.1,w=3.2,h=1.7,depth=1.8)
    s.box(3.8,5.0,5.2,8.4,3.05,3.28,mat='roof')
    for v in (5.5,7.9): s.box(4.55,4.8,v-0.12,v+0.12,2.5,3.08,mat='trim')
    s.brackets(((3.6,10.85),(-8.8,10.85)),3.7,n=10)
    s.brackets(((-8.8,2.75),(3.6,2.75)),3.7,n=10)
    for (u,v) in ((-9,10.6),(3.8,10.6),(-9,3),(3.8,3),(-9,-4),(-3.5,-4)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,3.8,mat='roof')
    s.chimney(-6,6.8,4.5,7.5,w=0.7,mat='roof')
    s.steps(((3.8,6.0),(3.8,7.6)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
