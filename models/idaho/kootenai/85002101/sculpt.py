#!/usr/bin/env python3
"""Rose Lake School II (85002101), Queen St. and ID 3, Rose Lake, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 54x63ft wood-frame school, front/rear entry wings and attached lunchroom, gently pitched east-west ridged-hip main roof with swept windowless dormers centered on lower north/east/west slopes, second hipped roof over front entry wing, smaller steep gable dormer with paneled fan over front entry, open balustraded belfry offset toward front of gable ridge, brick chimney toward back, shed roof over front porch and hallway to lunchroom, asphalt roll roofing, three-sided bay entry with transom, window banks covering two-thirds of east/west facades, painted clapboard. Photo from southeast.
MATCH: top candidate score27.8 dist12.2m area539.2m2 merged complex outline incl lunchroom; massing fills outline blocks. Candidate 9ca290bb-8d5c-410a-a4e1-e41f8ee1d5fb v2 score27.8 dist12.2m area539.2m2.
Anchor = footprint ring vertex-mean [-116.47373440000001, 47.538621133333336], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: 54x63ft historic school dominant inside 539m2 merged complex on low plinth; lunchroom and rear wing demoted to low masses, swept windowless dormers rebuilt as wall cheeks with thin caps seated in slopes (not solid roof slabs), denser east/west window banks, open balustraded belfry on posts. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002101"; NAME="Rose Lake School II"; GERS="9ca290bb-8d5c-410a-a4e1-e41f8ee1d5fb"
ANG=0; EAVE=4.0; TOTAL=7.6
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.47373440000001,47.538621133333336)
FOOTPRINTS=[{'gersId': '9ca290bb-8d5c-410a-a4e1-e41f8ee1d5fb', 'version': 2, 'outline': [[-116.473777, 47.5386295], [-116.4738836, 47.5386298], [-116.4738841, 47.5385312], [-116.4737527, 47.5385309], [-116.4737525, 47.5385621], [-116.4735036, 47.5385616], [-116.4735027, 47.5387575], [-116.4737764, 47.5387581], [-116.473777, 47.5386295]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000003526c45c521e5dc09694bbcff1c447401607e11b541e5dc055d33fd2f1c447400be6f91d541e5dc015f02197eec447401239d8f6511e5dc056b19d94eec447407d7901f6511e5dc0bb2e579aefc4474073220be24d1e5dc0d3702596efc4474055c444de4d1e5dc0c47c7901f6c4474077e73f5a521e5dc041fa8106f6c447403526c45c521e5dc09694bbcff1c44740",-116.47373440000001,47.538621133333336)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=8,4.5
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

    s.walls(0,16,-4,12,0,EAVE); s.roof_hip(0,16,-4,12,EAVE,7.0,5.0,over=0.5)
    s.walls(5,11,-7,-4,0,3.6); s.roof_hip(5,11,-7,-4,3.6,5.4,1.6,over=0.4)
    s.walls(-10,-1,-8,0,0,2.5); s.roof_gable(-10,-1,-8,0,2.5,3.7,axis='u',over=0.35)
    s.walls(6,10,12,14.5,0,2.3); s.roof_hip(6,10,12,14.5,2.3,3.2,1.0,over=0.3)
    for v in (-2.5,-0.3,1.9,4.1,6.3,8.5,10.5):
        s.win(((16,v-0.7),(16,v+0.7)),0.5,1.15,1.1,3.3)
        s.win(((0,v+0.7),(0,v-0.7)),0.5,1.15,1.1,3.3)
    for u in (1.5,3.5,12.5,14.5): s.win(((u-0.6,-4),(u+0.6,-4)),0.5,1.0,1.1,3.3)
    s.win(((7.2,-7),(8.8,-7)),0.5,1.25,0.2,2.9,'door')
    s.win(((7.3,-7),(8.7,-7)),0.5,1.3,3.0,3.45)
    for u in (-8.5,-5.5,-2.5): s.win(((u-0.6,-8),(u+0.6,-8)),0.5,1.0,0.8,2.3)
    for v in (-6,-3): s.win(((-10,v+0.6),(-10,v-0.6)),0.5,1.0,0.8,2.3)
    s.dormer(8,-7.2,'S',4.0,w=2.2,h=1.4,depth=1.6)
    s.box(14.8,16.4,2.6,5.4,4.2,5.3,mat='wall'); s.box(14.7,16.5,2.5,5.5,5.3,5.55,mat='roof')
    s.box(-0.4,1.2,2.6,5.4,4.2,5.3,mat='wall'); s.box(-0.5,1.3,2.5,5.5,5.3,5.55,mat='roof')
    s.box(6.6,9.4,10.8,12.4,4.2,5.3,mat='wall'); s.box(6.5,9.5,10.7,12.5,5.3,5.55,mat='roof')
    s.box(7.2,8.8,-6.1,-4.7,5.2,5.45,mat='trim')
    for u in (7.4,8.6):
        for v in (-5.9,-4.9): s.column(u,v,5.45,6.5,r=0.09)
    s.box(7.3,8.7,-6.0,-5.85,5.8,6.1,mat='trim'); s.box(7.3,8.7,-4.95,-4.8,5.8,6.1,mat='trim')
    s.pyramid(8,-5.4,0.95,0.95,6.5,7.6,mat='roof')
    s.chimney(8,8,5.0,7.9,w=0.75,mat='roof')
    s.box(-1,5,-7.2,-4,2.9,3.12,mat='roof')
    for u in (0,2,4): s.column(u,-6.9,0,2.9,r=0.1)
    s.steps(((7.2,-7),(8.8,-7)),0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 7.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
