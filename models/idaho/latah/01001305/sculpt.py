#!/usr/bin/env python3
"""Kenworthy Theatre (01001305), 508 S. Main St., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). Two-story Modern Movement theatre facing west between adjoining buildings, 1949 facade square terra-cotta tiles light green lower third and light upper two-thirds separated by double row narrow rounded tiles also on parapet above rounded roof, glass/metal lobby entrance double entry and two double exit doors with transoms, poster windows flanking, ticket booth south with concave tiles, triangular marquee white with deep-green trim bulb rows and large neon K on narrow column, rectangular neon sign above parapet, two windows each side of marquee center, rear red brick arched door loading door windows and large circular window. Photo 1 of 8.
MATCH: top candidate score49.5 dist15.5m area649.3m2 named Kenworthy Theatre; outline includes adjoining depth, facade width verified by name. Candidate 5382cc05-23b7-41ec-ad36-699de76de2ca v1 score49.5 dist15.5m area649.3m2.
Anchor = footprint ring vertex-mean [-117.0009023, 46.73073088333333], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: historic theatre block inset at west/front of 649.3m2 merged outline with rear remainder demoted to low slab (facade no longer dwarfed), flat roof roof-coloured behind parapet, green terra-cotta band on front facade only (no wrap), enlarged triangular marquee with K column/sign and rectangular sign above parapet. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="01001305"; NAME="Kenworthy Theatre"; GERS="5382cc05-23b7-41ec-ad36-699de76de2ca"
ANG=0; EAVE=8.0; TOTAL=9.7
WALL=[0.84, 0.84, 0.8, 1]; ROOF=[0.22, 0.42, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-117.0009023,46.73073088333333)
FOOTPRINTS=[{'gersId': '5382cc05-23b7-41ec-ad36-699de76de2ca', 'version': 1, 'outline': [[-117.00073, 46.7308118], [-117.0012058, 46.7308118], [-117.0012058, 46.73065], [-117.0008122, 46.73065], [-117.00073, 46.7306499], [-117.00073, 46.7308118]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000060000001288d7f50b405dc0f443b63d8b5d474031e47dc113405dc0f443b63d8b5d474031e47dc113405dc044696ff0855d4740051c9d4e0d405dc044696ff0855d47401288d7f50b405dc0b0a998ef855d47401288d7f50b405dc0f443b63d8b5d4740",-117.0009023,46.73073088333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=-10,0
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

    s.walls(-23.2,2,-8.9,8.9,0,EAVE)
    s.box(-23.5,-23.15,-8.9,8.9,EAVE,8.6,mat='wall')
    s.box(-23.2,2,-8.9,-8.55,EAVE,8.6,mat='wall'); s.box(-23.2,2,8.55,8.9,EAVE,8.6,mat='wall')
    s.box(-22.9,1.7,-8.6,8.6,7.95,8.2,mat='trim')  # pale flat roofing, green is facade trim only
    s.walls(2,13.1,-8.9,8.9,0,3.0); s.box(1.8,13.3,-9.1,9.1,3.0,3.3,mat='trim')
    s.box(-23.38,-23.18,-8.9,8.9,0,2.7,mat='roof')
    s.box(-23.42,-23.2,-8.9,8.9,2.7,3.0,mat='trim')
    s.box(-23.55,-23.2,-8.9,8.9,8.35,8.6,mat='roof')
    s.win(((-23.2,-1.6),(-23.2,1.6)),0.5,2.7,0.2,3.7,'door')
    for v in (-6.5,-4,4,6.5): s.win(((-23.2,v-0.8),(-23.2,v+0.8)),0.5,1.35,0.7,3.4)
    for v in (-5.5,-3,3,5.5): s.win(((-23.2,v-0.55),(-23.2,v+0.55)),0.5,0.9,5.6,7.5)
    s.prism([(-27.6,-2.2),(-23.2,-5.2),(-23.2,5.2),(-27.6,2.2)],4.0,5.15,mat='trim',cap='roof')
    s.box(-25.2,-24.6,-0.35,0.35,5.15,10.6,mat='roof')
    s.box(-25.45,-25.18,-0.55,-0.32,7.2,10.2,mat='trim')
    s.box(-25.45,-25.18,-0.3,0.45,9.55,9.9,mat='trim')
    s.box(-25.45,-25.18,-0.3,0.25,8.55,8.85,mat='trim')
    s.box(-25.45,-25.18,-0.3,0.5,7.45,7.8,mat='trim')
    s.box(-23.9,-23.3,-3.2,3.2,8.6,9.7,mat='trim')
    s.box(-24.0,-23.2,-3.3,3.3,9.7,9.9,mat='roof')
    s.box(-24.0,-22.7,-7.2,-5.8,0,3.2,mat='roof')
    s.win(((-24.0,-6.9),(-24.0,-6.1)),0.5,0.7,0.8,2.6)
    s.win(((2,-0.95),(2,0.95)),0.5,1.9,4.8,6.7,'disc')
    s.win(((2,4.8),(2,6.2)),0.5,1.4,3.3,5.7,'arch')
    s.win(((2,-5.7),(2,-4.3)),0.5,1.2,4.6,6.6)
    for v in (-5,0,5): s.win(((13.1,v-0.6),(13.1,v+0.6)),0.5,1.0,0.8,2.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
