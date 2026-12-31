#!/usr/bin/env python3
"""Hotel Rietmann (01001302), 525 and 529 S. Main St., Troy, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 1898 two-story flat-roofed brick Commercial/Romanesque hotel filling two 25x100ft lots, rectangular with full-width shed-roofed rear addition, Main Street facade four unequal bays divided by five brick pilasters with corbeled capitals, northern bay recessed storefront with transomed windows, eight large second-floor windows with three-row rowlock arches and continuous header course, rowlock sills, corbeled cornice/parapet, narrow hotel-entrance section with signboard pushing cornice up, Sixth Street facade four larger bays five pilasters many infilled openings, rear section added 1901-05 plainer lower parapet. Photo 1 of 5.
MATCH: point-in-footprint score90 area305.7m2; rotated outline 30.5x15.5m matches two-lot depth, merged rear addition included. Candidate 894ec215-4eed-4634-8e38-93a0c1798db9 v1 score90.0 dist0.0m area305.7m2.
Anchor = footprint ring vertex-mean [-116.76704015555555, 46.7341106], never NRHP point. Frame u at 38deg.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: large rectangular second-floor windows (rowlock header course + sills, proud dark glazing), wider/prouder pilasters with capitals/bases, two-tier corbeled cornice, rear and west-end openings (no blank rear). Stage-5: flat parapeted roof rebuilt as roof-coloured flat slab inside thin parapet walls (was huge sloped brick-textured plane), rear shed addition roof-coloured with lower parapet, facade lightened to light fire-brick, signboard section raised above cornice. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="01001302"; NAME="Hotel Rietmann"; GERS="894ec215-4eed-4634-8e38-93a0c1798db9"
ANG=38; EAVE=7.4; TOTAL=8.6
WALL=[0.78, 0.58, 0.44, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.76704015555555,46.7341106)
FOOTPRINTS=[{'gersId': '894ec215-4eed-4634-8e38-93a0c1798db9', 'version': 1, 'outline': [[-116.7671228, 46.7339826], [-116.7668161, 46.7341566], [-116.7669396, 46.7342589], [-116.7670262, 46.7342098], [-116.7669839, 46.7341747], [-116.7670974, 46.7341104], [-116.767073, 46.7340901], [-116.7671796, 46.7340297], [-116.7671228, 46.7339826]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000005813a8a18315dc0a16a4f24f35d4740f6e2d58313315dc03f92edd7f85d47407800d58915315dc002261532fc5d4740360b0ff516315dc08cb33396fa5d4740bfc3a34316315dc07a06c36ff95d47402f76b11f18315dc0a5d35f54f75d474041295ab917315dc0a0e815aaf65d4740230a777819315dc077e569aff45d474005813a8a18315dc0a16a4f24f35d4740",-116.76704015555555,46.7341106)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=1.5,-0.9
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

    s.walls(-13,16,-6.8,5,0,EAVE)
    s.box(-13,16,-7.0,-6.65,EAVE,8.05,mat='wall'); s.box(-13,16,4.65,5.0,EAVE,8.05,mat='wall')
    s.box(-13,-12.65,-6.8,5,EAVE,8.05,mat='wall'); s.box(15.65,16,-6.8,5,EAVE,8.05,mat='wall')
    s.box(-12.7,15.7,-6.5,4.7,7.35,7.6,mat='roof')
    s.walls(-13,16,5,8.2,0,6.2); s.roof_shed_v(-13,16,5,8.2,6.9,6.2,over=0.2)
    s.box(-13,16,7.9,8.2,6.2,6.55,mat='wall')
    for u in (-10.5,-7,-3.5,0,3.5,7,10.5,14):
        s.win(((u-0.75,-6.8),(u+0.75,-6.8)),0.5,1.45,4.3,6.9)
        s.box(u-0.88,u+0.88,-7.04,-6.72,4.08,4.3,mat='roof')  # rowlock sill
    s.box(-13,16,-7.06,-6.7,6.98,7.24,mat='roof')  # continuous rowlock header course
    for u in (-11,-8.5): s.win(((u-0.9,-6.8),(u+0.9,-6.8)),0.5,1.5,0.5,3.4)
    s.win(((0.8,-6.8),(2.6,-6.8)),0.5,1.6,0.2,3.2,'door')
    for u in (6,10,14): s.win(((u-0.9,-6.8),(u+0.9,-6.8)),0.5,1.5,0.5,3.2)
    for v in (-4,-0.5,3):
        s.win(((16,v-0.75),(16,v+0.75)),0.5,1.45,4.3,6.9)
        s.win(((16,v-0.8),(16,v+0.8)),0.5,1.4,0.6,3.3)
    s.box(15.7,16.28,-6.8,5,6.98,7.24,mat='roof')
    for v in (-6.4,-2.2,1.8,4.7):  # Sixth Street pilasters + capitals
        s.box(15.7,16.38,v-0.5,v+0.5,0,7.4,mat='wall'); s.box(15.7,16.46,v-0.62,v+0.62,6.85,7.25,mat='roof')
    for u in (-9,-3,3,9): s.win(((u-0.7,8.2),(u+0.7,8.2)),0.5,1.35,3.9,5.8)  # rear-section upper windows
    for u in (-10.5,-6.5,6.5,11): s.win(((u-0.65,8.2),(u+0.65,8.2)),0.5,1.25,1.1,3.2)
    s.win((( -0.6,8.2),(0.6,8.2)),0.5,1.1,0.15,3.1,'door')
    for v in (-4,0,3):  # west end, both floors
        s.win(((-13,v-0.7),(-13,v+0.7)),0.5,1.35,4.3,6.8); s.win(((-13,v-0.7),(-13,v+0.7)),0.5,1.3,0.7,3.2)
    for u in (-12.6,-5.2,1.7,8.7,15.6):
        s.box(u-0.5,u+0.5,-7.38,-6.7,0,7.4,mat='wall')
        s.box(u-0.62,u+0.62,-7.46,-6.7,6.85,7.28,mat='roof')  # corbeled capital
        s.box(u-0.58,u+0.58,-7.42,-6.7,0,0.55,mat='roof')
    s.band(-13,16,-6.8,5,7.0,7.55,mat='roof',off=0.30)
    s.band(-13,16,-6.8,5,7.55,7.82,mat='wall',off=0.18)  # two-tier corbeled cornice
    s.band(-13,16,-6.8,5,3.75,4.05,mat='roof',off=0.1)
    s.box(0.4,3.0,-7.15,-6.7,7.4,8.45,mat='wall')
    s.box(0.55,2.85,-7.42,-7.1,7.62,8.28,mat='trim')
    s.chimney(-9,2,7.6,9.0,w=0.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-6.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
