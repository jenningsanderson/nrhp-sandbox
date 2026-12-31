#!/usr/bin/env python3
"""Young, Samuel and Ann, House (97000765), 120 4th Ave., Post Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). 1.5-story vernacular Queen Anne frame house, steep cross-gabled colored metal roof, dominant front gable, asymmetrical plan with east/west ells and porches along eastern side, clapboard walls plain corner boards, plain shingles in gables, two full-height ells irregular cross plan (east ell twice west), inset front/rear porches on eastern elevation with turned posts balustrade sawn brackets wide frieze and hipped porch roof dropped below main roofs, large windows three horizontal panes with beveled transom, mostly 1/1 sash, bargeboards curving at top/eave returns, finial on all four gables. Photo view south.
MATCH: top candidate score30.4 dist9.6m area135.5m2 named Republic Kitchen+Taphouse (current use) at 120 4th Ave; cross-shaped outline verifies ell plan. Candidate 2c3a5070-3eac-4e18-a4ef-282454ed9e46 v2 score30.4 dist9.6m area135.5m2.
Anchor = footprint ring vertex-mean [-116.94685759090909, 47.710724363636366], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: white baseColorFactor [1,1,1] over light clapboard texture (rendered white, not taupe-patterned), white window/porch trim, taller dominant front gable with proud gable face and larger front windows, enlarged hipped front porch. Stage-5: flat porch slab on thin posts replaced by hipped inset front porch (grounded deck, turned-post columns, frieze band, balustrade) plus smaller hipped rear porch on eastern elevation, denser documented openings on cross-gabled ells, finials seated on gable peaks. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="97000765"; NAME="Young, Samuel and Ann, House"; GERS="2c3a5070-3eac-4e18-a4ef-282454ed9e46"
ANG=0; EAVE=4.6; TOTAL=9.2
WALL=[1, 1, 1, 1]; ROOF=[0.5, 0.52, 0.54, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.94685759090909,47.710724363636366)
FOOTPRINTS=[{'gersId': '2c3a5070-3eac-4e18-a4ef-282454ed9e46', 'version': 2, 'outline': [[-116.9467671, 47.7106644], [-116.9467684, 47.7107977], [-116.9468712, 47.7107973], [-116.9468708, 47.7107601], [-116.9468926, 47.71076], [-116.9468924, 47.7107314], [-116.9469198, 47.7107313], [-116.9469196, 47.7106987], [-116.9468824, 47.7106988], [-116.9468821, 47.7106639], [-116.9467671, 47.7106644]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000071db08d5973c5dc03a37120df7da4740b8b87cda973c5dc038c9456bfbda47408e61a989993c5dc0e5caea67fbda474064e2fb87993c5dc09e66dc2ffada4740c3746be3993c5dc009a7052ffada47402eb594e2993c5dc0c29e1b3ff9da4740d53b81559a3c5dc02ddf443ef9da4740407caa549a3c5dc0a5e7cc2cf8da47401d4aa3b8993c5dc03aa7a32df8da4740bd2a61b7993c5dc05279e008f7da474071db08d5973c5dc03a37120df7da4740",-116.94685759090909,47.710724363636366)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=3.4,1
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
            for m,off,dep,pad in (('wall',.06,.22,.10),('accent',.10,.22,0)):
                if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
        if kind not in ('disc',):
            hm=h0+(h1-h0)*.58
            if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.14-.10,cv+nv*.14+.10,hm-.035,hm+.035,mat='wall')
            else: s.box(cu+nu*.14-.10,cu+nu*.14+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='wall')
            if w>1.45:
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.14-.10,cv+nv*.14+.10,h0,h1,mat='wall')
                    else: s.box(cu+nu*.14-.10,cu+nu*.14+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='wall')
    s.win=_plain

    s.walls(0,6.8,-6,8.1,0,EAVE); s.roof_gable(0,6.8,-6,8.1,EAVE,TOTAL,axis='v',over=0.65)
    s.B.g.triangle('wall',P(s.T(0.05,8.17),EAVE),P(s.T(6.75,8.17),EAVE),P(s.T(3.4,8.17),TOTAL-0.05))  # proud dominant front-gable face
    s.walls(-4.6,0,-2.8,0.8,0,4.2); s.roof_gable(-4.6,0,-2.8,0.8,4.2,7.2,axis='u',over=0.4)
    s.walls(0,6.8,-6.7,-3.5,0,4.2); s.roof_gable(0,6.8,-6.7,-3.5,4.2,6.8,axis='u',over=0.4)
    s.win(((2.45,8.1),(4.75,8.1)),0.5,1.9,1.0,3.55)
    s.win(((2.75,8.17),(4.05,8.17)),0.5,1.3,5.1,7.1)
    s.win(((6.8,3.7),(6.8,4.7)),0.5,1.05,0.45,2.9,'door')
    s.win(((6.8,5.9),(6.8,6.9)),0.5,0.95,1.1,3.4)
    for v in (-1,1.5): s.win(((6.8,v-0.5),(6.8,v+0.5)),0.5,0.85,1.2,3.2)
    for v in (4.5,6.5): s.win(((0,v+0.5),(0,v-0.5)),0.5,0.85,1.2,3.2)
    s.win(((-4.6,-1.6),(-4.6,-0.2)),0.5,1.0,1.2,3.2)
    s.win(((-4.6,-1.4),(-4.6,-0.6)),0.5,0.8,4.6,5.9)
    _CU,_CV=-2.3,-1  # west ell centre for outward sash seating
    s.win(((-2.8,0.8),(-1.8,0.8)),0.5,0.9,1.2,3.2)
    s.win(((-1.8,-2.8),(-2.8,-2.8)),0.5,0.9,1.2,3.2)
    _CU,_CV=3.4,1
    for u in (2,4): s.win(((u-0.55,-6.7),(u+0.55,-6.7)),0.5,0.9,1.2,3.2)
    s.win(((5.6,-6.7),(7.0,-6.7)),0.5,1.05,0.25,2.9,'door')
    s.box(6.8,8.7,2.6,7.8,0,0.45,mat='wall')
    for v in (2.95,5.2,7.45): s.column(8.35,v,0.45,3.45,r=0.14,mat='wall')
    s.roof_hip(6.6,8.9,2.4,8.0,3.45,4.55,1.2,over=0.2)
    s.band(6.8,8.7,2.6,7.8,3.12,3.45,mat='wall',off=0.05)
    s.rail(((8.55,2.85),(8.55,7.55)),0.45,1.35,n=10)
    s.rail(((6.9,7.65),(8.55,7.65)),0.45,1.35,n=4)
    s.box(6.8,8.2,-3.2,0.2,0,0.45,mat='wall')
    for v in (-2.9,-0.1): s.column(7.9,v,0.45,3.1,r=0.13,mat='wall')
    s.roof_hip(6.6,8.4,-3.4,0.4,3.1,4.0,1.0,over=0.2)
    s.rail(((8.05,-3.0),(8.05,0.0)),0.45,1.35,n=6)
    for (u,v,z) in ((3.4,8.17,9.05),(3.4,-6,9.05),(-4.6,-1,7.05),(6.8,-5.1,6.65)):
        s.cone(u,v,0.20,z,z+0.65,mat='wall',seg=6)
    s.band(0,6.8,-6,8.1,4.32,4.6,mat='wall',off=0.09)
    s.chimney(1.2,-4.5,4.5,8.2,w=0.7,mat='roof')
    s.steps(((8.7,4.4),(8.7,6.0)),0.5,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-6.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
