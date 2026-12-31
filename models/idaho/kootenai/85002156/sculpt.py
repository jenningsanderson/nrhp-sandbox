#!/usr/bin/env python3
"""Thunborg, Jacob and Cristina, House (85002156), Chicken Point, Hayden Lake, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). Log house ca1893-1902: 1.5-story gable-roofed hewn-timber full-dovetail log main block, 1.5-story single-pen saddle-notched round-log wing, 1.5-story log-framed wood-shingled shed addition, wood-shingled roofs/gable ends/shed, log and wood-frame front/rear porches, scalloped shingle starter courses, mortared stone foundation, glazed double doors replacing west window, concrete-block flue. Photo from northeast.
MATCH: point-in-footprint score90 area415.8m2 merged complex outline; three documented elements laid out to fill it, split not outline-verified. Candidate a02f38d6-804c-4a68-9d07-0fb8ba134817 v4 score90.0 dist0.0m area415.8m2.
Anchor = footprint ring vertex-mean [-116.68392032666667, 47.78078550666667], never NRHP point. Frame u at -25deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: three documented log elements compacted into a joined cluster inside 415.8m2 merged outline on low plinth (no sprawl to outline edges), shed addition seated against wing, front/rear porches with grounded decks and posts carrying their shed roofs, no floating slabs. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="85002156"; NAME="Thunborg, Jacob and Cristina, House"; GERS="a02f38d6-804c-4a68-9d07-0fb8ba134817"
ANG=-25; EAVE=4.4; TOTAL=7.6
WALL=[0.48, 0.38, 0.28, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.68392032666667,47.78078550666667)
FOOTPRINTS=[{'gersId': 'a02f38d6-804c-4a68-9d07-0fb8ba134817', 'version': 4, 'outline': [[-116.6838784, 47.7808949], [-116.6840203, 47.7809322], [-116.6840786, 47.7808322], [-116.6839868, 47.780808], [-116.6840268, 47.7807393], [-116.683993, 47.7807304], [-116.6840285, 47.7806694], [-116.6838913, 47.7806333], [-116.6838567, 47.7806927], [-116.6838114, 47.7806808], [-116.6837604, 47.7807683], [-116.6838639, 47.7807955], [-116.6838338, 47.7808471], [-116.6838966, 47.7808636], [-116.6838784, 47.7808949]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000369ce8a9c42b5dc07d8e345df4e34740359314fdc62b5dc059b21996f5e347402fb99bf1c72b5dc0f5543d4ff2e3474053399270c62b5dc0433a3c84f1e347409ae55718c72b5dc0d919f043efe34740596c938ac62b5dc01b7f47f9eee347400b42791fc72b5dc075fe92f9ece3474036e103e0c42b5dc093d5becaebe34740a269e44ec42b5dc0ec5c07bdede3474072e8e390c32b5dc0bc4e3459ede347403113fbbac22b5dc073203537f0e34740905a176dc42b5dc097ae601bf1e3474090b9d7eec32b5dc096d63accf2e347401eb63ef6c42b5dc08451a456f3e34740369ce8a9c42b5dc07d8e345df4e34740",-116.68392032666667,47.78078550666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=-2,1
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

    s.walls(-9,-1,-1,6,0,EAVE); s.roof_gable(-9,-1,-1,6,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(-1,6,-4,2,0,4.0); s.roof_gable(-1,6,-4,2,4.0,6.8,axis='u',over=0.5)
    s.walls(-1,5,-8,-4,0,3.2); s.roof_shed_v(-1,5,-8,-4,2.9,4.0,over=0.35)
    for z in (0.9,1.8,2.7,3.6):
        s.band(-9,-1,-1,6,z,z+0.14,mat='roof',off=0.05)
        s.band(-1,6,-4,2,z,z+0.14,mat='roof',off=0.05)
    for u in (-7,-4.5,-2): s.win(((u-0.55,6),(u+0.55,6)),0.5,0.9,1.4,3.2)
    for u in (-7,-4): s.win(((u-0.55,-1),(u+0.55,-1)),0.5,0.9,1.4,3.2)
    s.win(((-9,1.7),(-9,3.3)),0.5,1.6,0.3,2.9,'door')
    s.win(((-9,1.9),(-9,3.1)),0.5,0.9,5.0,6.3)
    s.win(((6,-1.6),(6,-0.4)),0.5,1.05,0.3,2.9,'door')
    s.win(((6,0.6),(6,1.6)),0.5,0.85,1.4,3.2)
    for u in (1,3.5): s.win(((u-0.55,-8),(u+0.55,-8)),0.5,0.9,1.0,2.7)
    s.win(((5,-6.6),(5,-5.4)),0.5,0.9,1.0,2.7)
    s.box(-8,-3,6,7.6,0,0.4,mat='trim')
    for u in (-7.6,-3.4): s.column(u,7.3,0.4,2.9,r=0.13)
    s.roof_shed_v(-8,-3,6,7.6,3.35,2.9,over=0.25)
    s.box(6,7.4,-3,0.5,0,0.4,mat='trim')
    for v in (-2.7,0.2): s.column(7.1,v,0.4,2.85,r=0.13)
    s.roof_shed_u(6,7.4,-3,0.5,3.2,2.85,over=0.25)
    s.band(-9,-1,-1,6,0,0.55,mat='roof',off=0.04)
    s.band(-1,6,-4,2,0,0.55,mat='roof',off=0.04)
    s.chimney(-5,2.5,5.5,8.1,w=0.8,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 8.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
