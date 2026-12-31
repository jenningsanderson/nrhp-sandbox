#!/usr/bin/env python3
"""Crane, Silas W., and Elizabeth, House (99001476), 201 S. Coeur d'Alene Ave., Harrison, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). One-story frame dwelling, Queen Anne remodeled Craftsman, weatherboard/shiplap walls vertical corner boards, intersecting gable roofs corrugated metal, two primary wings (taller west-facing front wing with porch/door, south wing same size lower ridge/eaves) plus south addition dining/shed, front ell paneled door with large window and two pairs of 9/1 sash to right with crown moldings, pair in south ell front, single 9/1 north/east, front porch spanning west end of north wing shed roof on battered columns low shiplap wall steps with handrail at north end, small north side porch similar, rafter ends at cropped eaves, two brick chimneys through gable peaks, concrete piers skirted crawlspace. Photos PDF viewed.
MATCH: top candidate score36.4 dist3.6m area281.9m2 diagonal merged outline incl additions; wings laid to fill extent. Candidate db8ffeab-90fa-44eb-9e2c-202801d4d57d v1 score36.4 dist3.6m area281.9m2.
Anchor = footprint ring vertex-mean [-116.78577715555555, 47.45221544444444], never NRHP point. Frame u at 35deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: two primary wings inset inside 281.9m2 merged outline on low plinth with south addition demoted low; porch shed roof lowered and paired 9/1 windows moved to uncovered north face so porch no longer buries front windows; small north porch added. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="99001476"; NAME="Crane, Silas W., and Elizabeth, House"; GERS="db8ffeab-90fa-44eb-9e2c-202801d4d57d"
ANG=35; EAVE=3.6; TOTAL=6.4
WALL=[0.93, 0.93, 0.91, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.78577715555555,47.45221544444444)
FOOTPRINTS=[{'gersId': 'db8ffeab-90fa-44eb-9e2c-202801d4d57d', 'version': 1, 'outline': [[-116.7856166, 47.4522063], [-116.7856758, 47.4522772], [-116.7857246, 47.4522586], [-116.785765, 47.4523069], [-116.7859442, 47.4522385], [-116.7858866, 47.4521695], [-116.7859035, 47.452163], [-116.7858615, 47.4521127], [-116.7856166, 47.4522063]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000760cd98a47325dc0c8c562e5e1b947408e90268348325dc0fc5c2338e4b94740692ad54f49325dc0d92a1c9ce3b94740da5548f949325dc0a9a04731e5b94740c7dee6e84c325dc0fdbe7ff3e2b9474056574ff74b325dc0d45fafb0e0b94740f793313e4c325dc00abb287ae0b94740df6b088e4b325dc09a4d36d4deb94740760cd98a47325dc0c8c562e5e1b94740",-116.78577715555555,47.45221544444444)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=-3,0.5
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

    s.walls(-8,2,0,7,0,EAVE); s.roof_gable(-8,2,0,7,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-6,4,-6,0,0,3.3); s.roof_gable(-6,4,-6,0,3.3,5.6,axis='u',over=0.4)
    s.walls(4,7.5,-5,0,0,2.4); s.roof_shed_u(4,7.5,-5,0,3.0,2.55,over=0.3)
    s.box(-9.6,-8,0.5,6.5,0,0.85,mat='wall')
    for v in (0.9,3.2,5.9): s.box(-9.55,-9.1,v-0.22,v+0.22,0.85,2.8,mat='wall')
    s.roof_shed_u(-9.8,-8,0.3,6.7,2.8,3.2,over=0.2)
    s.win(((-8,5.05),(-8,6.15)),0.5,1.05,0.85,2.7,'door')
    for u in (-6,-4.8,-2.5,-1.3): s.win(((u+0.45,7),(u-0.45,7)),0.5,0.85,1.3,2.9)
    for v in (-4.5,-3): s.win(((-6,v-0.45),(-6,v+0.45)),0.5,0.85,1.2,2.8)
    for u in (-3,0,3): s.win(((u-0.45,-6),(u+0.45,-6)),0.5,0.85,1.2,2.8)
    s.win(((7.5,-3.05),(7.5,-1.95)),0.5,1.0,0.3,2.4,'door')
    s.box(-2,0.5,7,8.2,0,0.5,mat='trim')
    for u in (-1.7,0.2): s.column(u,7.95,0.5,2.6,r=0.11)
    s.roof_shed_v(-2,0.5,7,8.2,2.95,2.6,over=0.2)
    s.rail(((-9.35,0.9),(-9.35,5.9)),0.85,1.7,n=9)
    s.chimney(-3,3.5,4.5,7.0,w=0.65,mat='roof')
    s.chimney(-1,-3,4.0,6.2,w=0.65,mat='roof')
    s.band(-8,2,0,7,0,0.6,mat='roof',off=0.05)
    s.band(-6,4,-6,0,0,0.6,mat='roof',off=0.05)
    s.steps(((-9.6,5.05),(-9.6,6.15)),0.5,w=1.9,top=0.85,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
