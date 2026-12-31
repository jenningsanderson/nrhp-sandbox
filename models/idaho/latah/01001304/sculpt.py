#!/usr/bin/env python3
"""Nu Art Theatre (01001304), 516 S. Main St., Moscow, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 1935 two-story rectangular Art Deco brick theatre facing west between adjoining commercial buildings, ground floor two double glass doors either side of fixed panel, large fixed windows each side with wooden doors outboard, variegated red/tan brick framing, dark-brown brick pilaster ends, shallow metal canopies, rectangular marquee curved corners, yellow/brown vertical neon sign rising above flat roof stepped parapet, recessed light-brown center section above roofline framing sign, dark-brown strips highlighting two vertical windows either side of sign, variegated side sections with decorative quoins and round window low in each, rear red brick doors, chimney NE corner flat roof. Photo 1 of 5.
MATCH: chosen 96e0a4ff named Nuart Theatre-Christ Church score18.3 dist37.6m area490m2 south of Kenworthy, over top-scored Kenworthy footprint 5382cc05 which belongs to 01001305; name/address identity convergence. Candidate 96e0a4ff-1fe8-4bce-89de-198c9a094f21 v2 score18.3 dist37.6m area490.0m2.
Anchor = footprint ring vertex-mean [-117.00091455, 46.73056846666666], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: enlarged marquee (3.4m projection, 8.8m wide, grounded supports, dark fascia band) and tall perpendicular neon blade sign (dark body, pale neon letter bars both faces + west edge strip, seated on marquee, embedded in facade). Stage-5: flat roof rebuilt as roof-coloured slab inside parapet (no brick texture on roof), stepped front parapet with recessed light centre panel, facade glass dark glazing and vertical sign pale trim with dark lettering bars (no flat yellow), marquee on grounded supports. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="01001304"; NAME="Nu Art Theatre"; GERS="96e0a4ff-1fe8-4bce-89de-198c9a094f21"
ANG=0; EAVE=8.2; TOTAL=10.4
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.36, 0.32, 0.30, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.00091455,46.73056846666666)
FOOTPRINTS=[{'gersId': '96e0a4ff-1fe8-4bce-89de-198c9a094f21', 'version': 2, 'outline': [[-117.0008123, 46.7306088], [-117.0012058, 46.7306088], [-117.0012059, 46.7304879], [-117.0007255, 46.7304878], [-117.0007255, 46.7306087], [-117.0008123, 46.7306088]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000006000000d07b084f0d405dc0bc15d396845d474031e47dc113405dc0bc15d396845d4740fc43e9c113405dc0d64fa4a0805d47407db1f7e20b405dc04190cd9f805d47407db1f7e20b405dc02756fc95845d4740d07b084f0d405dc0bc15d396845d4740",-117.00091455,46.73056846666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=-4,-2.2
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
            for m,off,dep,pad in (('trim',.06,.22,.10),('accent',.10,.22,0)):
                if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
        if kind not in ('disc',):
            hm=h0+(h1-h0)*.58
            if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.14-.10,cv+nv*.14+.10,hm-.035,hm+.035,mat='trim')
            else: s.box(cu+nu*.14-.10,cu+nu*.14+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if w>1.45:
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.14-.10,cv+nv*.14+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.14-.10,cu+nu*.14+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
    s.win=_plain

    s.walls(-22.2,14.4,-8.9,4.5,0,EAVE)
    s.box(-22.2,14.4,-8.9,-8.55,EAVE,8.75,mat='wall'); s.box(-22.2,14.4,4.15,4.5,EAVE,8.75,mat='wall')
    s.box(14.05,14.4,-8.9,4.5,EAVE,8.75,mat='wall')
    s.box(-21.9,14.1,-8.6,4.2,8.15,8.4,mat='roof')
    s.box(-22.55,-22.15,-4.6,0.6,EAVE,10.0,mat='wall')
    s.box(-22.5,-22.15,-6.2,-4.6,EAVE,9.2,mat='wall'); s.box(-22.5,-22.15,0.6,2.2,EAVE,9.2,mat='wall')
    s.box(-22.5,-22.15,-8.9,-6.2,EAVE,8.75,mat='wall'); s.box(-22.5,-22.15,2.2,4.5,EAVE,8.75,mat='wall')
    s.box(-22.62,-22.5,-4.2,0.2,8.4,9.8,mat='trim')
    s.win(((-22.2,-3.4),(-22.2,-0.6)),0.5,2.4,0.2,3.6,'door')
    for v in (-6.5,2.5): s.win(((-22.2,v-1.1),(-22.2,v+1.1)),0.5,1.9,0.5,3.5)
    for v in (-8.2,3.9): s.win(((-22.2,v-0.5),(-22.2,v+0.5)),0.5,0.85,0.2,3.2,'door')
    for v in (-3.6,-0.4): s.win(((-22.2,v-0.45),(-22.2,v+0.45)),0.5,0.75,5.6,8.2)
    for v in (-6.8,2.8): s.win(((-22.2,v-0.6),(-22.2,v+0.6)),0.5,1.05,5.2,6.4,'disc')
    s.win(((14.4,-6),(14.4,-4)),0.5,1.1,0.2,3.0,'door')
    s.box(-25.6,-22.2,-6.4,2.4,3.7,4.7,mat='trim')  # enlarged marquee
    s.box(-25.75,-22.1,-6.55,2.55,4.7,4.95,mat='roof')
    s.box(-25.74,-25.56,-6.15,2.15,4.02,4.48,mat='accent')  # dark fascia lettering band
    s.box(-25.6,-22.2,-6.54,-6.38,4.02,4.48,mat='accent'); s.box(-25.6,-22.2,2.38,2.54,4.02,4.48,mat='accent')
    for v in (-5.9,1.9): s.column(-25.2,v,0,3.7,r=0.09,mat='roof')
    s.box(-24.9,-22.0,-2.35,-1.65,4.95,12.6,mat='accent')  # perpendicular neon blade, on marquee
    s.box(-25.05,-21.95,-2.45,-1.55,12.6,12.85,mat='roof')
    s.box(-25.04,-24.88,-2.18,-1.82,5.2,12.4,mat='trim')  # neon west edge
    for z in (5.7,7.15,8.6,10.05,11.5):  # neon letter bars, both broad faces
        s.box(-24.55,-22.75,-2.44,-2.33,z,z+0.78,mat='trim'); s.box(-24.55,-22.75,-1.67,-1.56,z,z+0.78,mat='trim')
    for v in (-8.9,4.5): s.box(-22.55,-21.9,v-0.4,v+0.4,0,8.2,mat='roof')
    s.band(-22.2,14.4,-8.9,4.5,8.0,8.35,mat='roof',off=0.1)
    s.chimney(12.5,3.2,8.4,10.0,w=0.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-6.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
