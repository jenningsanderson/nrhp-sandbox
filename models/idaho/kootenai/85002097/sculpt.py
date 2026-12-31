#!/usr/bin/env python3
"""Lane School II (85002097), Lanz Rd., Lane, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 30x54ft wood-frame school on raised mortared stone basement, 12x30ft gable-roofed front (north) entry wing, hipped main roof metal over shingles, painted clapboard, shingled entry gable, recessed double-leaf entry with sidelights under nested arch, bold Palladian window centered in entry gable, four large window openings over half of east and west first-floor facades. Photo from northeast.
MATCH: top candidate score37.3 dist2.7m area115.1m2; rotated diamond outline does not verify T-plan split, massing fills its extent. Candidate 45c94629-e6ce-4a1a-8dc1-5c6dd207b944 v2 score37.3 dist2.7m area115.1m2.
Anchor = footprint ring vertex-mean [-116.53594192, 47.50687964], never NRHP point. Frame u at -38deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: clear T-plan inset inside diamond outline on low plinth: hipped main bar, 12ft-wide gabled entry stem projecting north with Palladian arch, sidelit arched entry, stone-basement band, four large windows each east/west facade. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002097"; NAME="Lane School II"; GERS="45c94629-e6ce-4a1a-8dc1-5c6dd207b944"
ANG=-38; EAVE=4.2; TOTAL=8.0
WALL=[0.93, 0.93, 0.91, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.53594192,47.50687964)
FOOTPRINTS=[{'gersId': '45c94629-e6ce-4a1a-8dc1-5c6dd207b944', 'version': 2, 'outline': [[-116.5359005, 47.5069284], [-116.5360474, 47.506889], [-116.5360049, 47.5068077], [-116.5358563, 47.5068447], [-116.5359005, 47.5069284]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003e5a9c314c225dc0f1b4a107e3c04740c606c1994e225dc0e0d91ebde1c04740baff7ee74d225dc0356e2013dfc04740c2f638784b225dc052538149e0c047403e5a9c314c225dc0f1b4a107e3c04740",-116.53594192,47.50687964)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=0,-2.5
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

    s.walls(-5.5,5.5,-7,2.1,0,EAVE); s.roof_hip(-5.5,5.5,-7,2.1,EAVE,6.9,3.2,over=0.45)
    s.walls(-1.85,1.85,2.1,6.4,0,4.6); s.roof_gable(-1.85,1.85,2.1,6.4,4.6,TOTAL,axis='v',over=0.4)
    s.win(((-0.95,6.4),(0.95,6.4)),0.5,1.9,1.05,3.7,'arch')
    for u in (-1.45,1.45): s.win(((u-0.28,6.4),(u+0.28,6.4)),0.5,0.5,1.2,3.2)
    s.win(((-0.58,6.4),(0.58,6.4)),0.5,1.15,4.9,6.7,'arch')
    for u in (-1.15,1.15): s.win(((u-0.3,6.4),(u+0.3,6.4)),0.5,0.55,5.0,6.1)
    for v in (-5.5,-3.3,-1.1,1.0):
        s.win(((5.5,v-0.75),(5.5,v+0.75)),0.5,1.15,1.7,3.7)
        s.win(((-5.5,v+0.75),(-5.5,v-0.75)),0.5,1.15,1.7,3.7)
    for u in (-3.8,3.8): s.win(((u-0.7,2.1),(u+0.7,2.1)),0.5,1.15,1.7,3.7)
    for u in (-3,3): s.win(((u+0.7,-7),(u-0.7,-7)),0.5,1.15,1.7,3.7)
    s.band(-5.5,5.5,-7,2.1,0,1.15,mat='roof',off=0.08)
    s.band(-1.85,1.85,2.1,6.4,0,1.15,mat='roof',off=0.08)
    s.band(-5.5,5.5,-7,2.1,3.95,4.2,mat='trim',off=0.07)
    s.steps(((-0.95,6.4),(0.95,6.4)),0.5,w=2.4,top=1.05,n=5)
    s.chimney(3.8,-4,4.2,7.3,w=0.7,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
