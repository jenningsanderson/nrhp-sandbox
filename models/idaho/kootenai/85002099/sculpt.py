#!/usr/bin/env python3
"""Pleasant View School II (85002099), Pleasant View Rd., Pleasant View, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). Two-story 35x60ft school, concrete block/red brick/stucco/poured concrete, low hipped main and porch roofs metal-covered, enclosed cupola-like belfry with flagpole at center, covered enclosed front (south) porch at upper level center, windows in groups of three, red brick trim like rusticated quoins, projecting string course, lower+upper classrooms. Photo from northwest.
MATCH: point-in-footprint score90 area259.3m2 vs documented ~195m2; diagonal merged outline, massing fills extent, porch/belfry placement from text/photo. Candidate 896fbbd3-22fa-4b01-874f-96461d313d4c v4 score90.0 dist0.0m area259.3m2.
Anchor = footprint ring vertex-mean [-117.00242785555555, 47.69072277777778], never NRHP point. Frame u at 35deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: inset documented 35x60ft two-story block (17x10.7m) inside merged outline on low plinth, enclosed upper porch with open dark arch framed by trim jambs/stepped arch (no sash glazing), belfry given arched openings on four faces under pyramid cap and flagpole, window groups of three. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002099"; NAME="Pleasant View School II"; GERS="896fbbd3-22fa-4b01-874f-96461d313d4c"
ANG=35; EAVE=7.0; TOTAL=10.6
WALL=[0.88, 0.87, 0.84, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-117.00242785555555,47.69072277777778)
FOOTPRINTS=[{'gersId': '896fbbd3-22fa-4b01-874f-96461d313d4c', 'version': 4, 'outline': [[-117.0022659, 47.6907467], [-117.0024204, 47.6908039], [-117.0024577, 47.6907581], [-117.0024907, 47.6907703], [-117.0025337, 47.6907176], [-117.0024966, 47.6907039], [-117.0025351, 47.6906567], [-117.0023847, 47.6906011], [-117.0022659, 47.6907467]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005899df1f25405dc0f3284b636ad84740f8b5e4a727405dc081391f436cd84740e547574428405dc03a79ecc26ad84740d3c2c0ce28405dc028c643296bd84740d3a81b8329405dc0c4622f6f69d847407ad67fe728405dc01edc42fc68d84740e5e5fa8829405dc0b3a1517067d84740b020281227405dc0738ae99d65d847405899df1f25405dc0f3284b636ad84740",-117.00242785555555,47.69072277777778)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=0,0.35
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

    s.walls(-8.5,8.5,-5,5.7,0,EAVE); s.roof_hip(-8.5,8.5,-5,5.7,EAVE,9.0,4.2,over=0.5)
    s.walls(-2,2,-7.2,-5,3.2,6.6); s.roof_hip(-2,2,-7.2,-5,6.6,7.8,1.2,over=0.35)
    s.box(-2.3,2.3,-7.4,-4.9,0,3.2,mat='wall')
    s.box(-0.9,0.9,-7.34,-7.18,3.35,6.15,mat='accent')  # open arch recess, unglazed
    for u in (-1.03,1.03): s.box(u-0.13,u+0.13,-7.44,-7.18,3.35,5.6,mat='trim')
    s.box(-1.16,1.16,-7.44,-7.18,5.6,5.9,mat='trim')
    s.box(-0.85,0.85,-7.44,-7.18,5.9,6.18,mat='trim')
    s.box(-0.45,0.45,-7.44,-7.18,6.18,6.38,mat='trim')
    s.win(((-0.6,-7.4),(0.6,-7.4)),0.5,1.2,0.3,2.6,'door')
    for cx in (-5.2,5.2):
        for dx in (-1.4,0,1.4):
            s.win(((cx+dx-0.45,-5),(cx+dx+0.45,-5)),0.5,0.85,4.3,6.2)
            s.win(((cx+dx-0.45,-5),(cx+dx+0.45,-5)),0.5,0.85,0.9,2.7)
            s.win(((cx+dx+0.45,5.7),(cx+dx-0.45,5.7)),0.5,0.85,4.3,6.2)
            s.win(((cx+dx+0.45,5.7),(cx+dx-0.45,5.7)),0.5,0.85,0.9,2.7)
    for v in (-2.5,0.5,3.5):
        s.win(((8.5,v-0.6),(8.5,v+0.6)),0.5,1.0,4.3,6.2)
        s.win(((-8.5,v+0.6),(-8.5,v-0.6)),0.5,1.0,4.3,6.2)
    s.box(-1.1,1.1,-0.75,1.45,8.55,9.85,mat='wall')
    s.win(((-0.4,-0.75),(0.4,-0.75)),0.5,0.8,8.8,9.65,'arch')
    s.win(((0.4,1.45),(-0.4,1.45)),0.5,0.8,8.8,9.65,'arch')
    s.win(((1.1,-0.05),(1.1,0.75)),0.5,0.8,8.8,9.65,'arch')
    s.win(((-1.1,0.75),(-1.1,-0.05)),0.5,0.8,8.8,9.65,'arch')
    s.pyramid(0,0.35,1.35,1.35,9.85,10.6,mat='roof')
    s.box(-0.05,0.05,0.3,0.4,10.6,12.0,mat='trim')
    s.band(-8.5,8.5,-5,5.7,3.35,3.65,mat='roof',off=0.09)
    for u in (-8.5,8.5):
        for v in (-5,5.7): s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,7.0,mat='roof')
    s.steps(((-0.6,-7.4),(0.6,-7.4)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
