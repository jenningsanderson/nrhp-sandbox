#!/usr/bin/env python3
"""White Spring Ranch (03001368), 1004 Lorang Rd., Genesee, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-18). White Spring Ranch house: two-story T-shaped 1904 section joined to 1.5-story original wing (14x22ft) north and two one-story 1890 additions northwest (33x17ft double-gabled wing with kitchen cupola), east facade boxed bay on original section with paired 1/1 windows and hood roof, window above bay under scrollwork bargeboard, porch between wing and T-section with turned posts fan brackets spindle balustrade two doors, deck roof with spandrel and narrow front-gabled second-story porch, bay window southern east facade, paired second-floor windows decorative shingles finial, south narrow gable over two windows dentils pent roof, shake roof, three brick chimneys, clapboard paint worn. Photo 1 of 8 looking northwest.
MATCH: candidate d0275b5d score20.9 dist42.3m area214.6m2 polygon-overlap 0.70 of footprint; complex evolved house, elements laid to outline. Candidate d0275b5d-e6d0-4476-bfd5-a6f165b0794c v4 score20.9 dist42.3m area214.6m2.
Anchor = footprint ring vertex-mean [-116.94939785714284, 46.57760471428571], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix: original 14x22ft wing inset at documented size, boxed bays rebuilt grounded with hood roofs and paired windows (not white slabs), porch deck/columns/deck-roof and second-story porch all seated with rails, cupola seated on roof, remainder of unsure-match ranch outline demoted to low plinth. Plain dark sash glazing; wall baseColorFactor over light pattern texture."""
import math, sys
from pathlib import Path
REF="03001368"; NAME="White Spring Ranch"; GERS="d0275b5d-e6d0-4476-bfd5-a6f165b0794c"
ANG=0; EAVE=6.4; TOTAL=9.2
WALL=[0.93, 0.93, 0.91, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.94939785714284,46.57760471428571)
FOOTPRINTS=[{'gersId': 'd0275b5d-e6d0-4476-bfd5-a6f165b0794c', 'version': 4, 'outline': [[-116.949311, 46.577681], [-116.949473, 46.577683], [-116.949476, 46.57758], [-116.949448, 46.57758], [-116.94945, 46.577515], [-116.949316, 46.577513], [-116.949311, 46.577681]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000eaaeec82c13c5dc0a2427573f1494740d7db662ac43c5dc0433a3c84f14947409015fc36c43c5dc06e693524ee4947402b508bc1c33c5dc06e693524ee494740fbcbeec9c33c5dc087f9f202ec4947407364e597c13c5dc0e7012cf2eb494740eaaeec82c13c5dc0a2427573f1494740",-116.94939785714284,46.57760471428571)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    _CU,_CV=2.75,-1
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

    s.walls(-1,6.5,-10,0,0,EAVE); s.roof_gable(-1,6.5,-10,0,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(2.2,6.5,0,6.7,0,4.6); s.roof_gable(2.2,6.5,0,6.7,4.6,7.2,axis='v',over=0.4)
    s.walls(-6,-1,-8,2,0,3.2); s.roof_gable(-6,-1,-8,2,3.2,5.4,axis='v',over=0.4)
    s.box(6.5,7.5,3.4,6.0,0,3.6,mat='wall'); s.roof_hip(6.4,7.7,3.2,6.2,3.6,4.4,0.7,over=0.15)
    _CU,_CV=7,4.7  # bay centre for outward sash seating
    for v in (4.1,5.3): s.win(((7.5,v-0.45),(7.5,v+0.45)),0.5,0.85,1.2,3.2)
    s.win(((6.9,3.4),(7.3,3.4)),0.5,0.7,1.2,3.2); s.win(((7.3,6.0),(6.9,6.0)),0.5,0.7,1.2,3.2)
    _CU,_CV=2.75,-1
    s.box(6.5,7.5,-8.4,-5.8,0,3.6,mat='wall'); s.roof_hip(6.4,7.7,-8.6,-5.6,3.6,4.4,0.7,over=0.15)
    _CU,_CV=7,-7.1
    for v in (-7.7,-6.5): s.win(((7.5,v-0.45),(7.5,v+0.45)),0.5,0.85,1.2,3.2)
    s.win(((6.9,-8.4),(7.3,-8.4)),0.5,0.7,1.2,3.2); s.win(((7.3,-5.8),(6.9,-5.8)),0.5,0.7,1.2,3.2)
    _CU,_CV=2.75,-1
    for v in (-7.8,-6.4,-4.5,-2.5): s.win(((6.5,v-0.5),(6.5,v+0.5)),0.5,0.85,4.6,6.2)
    s.win(((6.5,0.7),(6.5,1.9)),0.5,0.95,1.2,3.4)
    s.win(((3.9,6.7),(4.8,6.7)),0.5,0.85,1.2,3.4)
    s.win(((3.9,6.7),(4.8,6.7)),0.5,0.8,4.9,6.2)
    s.box(6.5,8.3,-1.8,1.8,0,0.5,mat='trim')
    for v in (-1.5,1.5): s.column(8.0,v,0.5,3.4,r=0.11)
    s.box(6.4,8.5,-2.0,2.0,3.4,3.65,mat='roof')
    s.rail(((8.15,-1.6),(8.15,1.6)),0.5,1.4,n=7)
    s.win(((6.5,-0.6),(6.5,0.6)),0.5,1.15,0.5,3.1,'door')
    for v in (-1.25,1.25): s.column(8.1,v,3.65,5.9,r=0.1)
    s.box(6.5,8.3,-1.35,-1.15,3.65,5.9,mat='wall'); s.box(6.5,8.3,1.15,1.35,3.65,5.9,mat='wall')
    s.roof_gable(6.4,8.5,-1.5,1.5,5.9,6.9,axis='u',over=0.2)
    s.rail(((8.25,-1.2),(8.25,1.2)),3.65,4.5,n=6)
    for u in (1.5,4): s.win(((u-0.5,-10),(u+0.5,-10)),0.5,0.85,1.3,3.3)
    for v in (-6,-3,0): s.win(((-6,v+0.5),(-6,v-0.5)),0.5,0.85,1.1,2.9)
    s.win(((-4,2),(-3,2)),0.5,0.85,1.1,2.9)
    s.win(((-3,-8),(-4,-8)),0.5,0.85,1.1,2.9)
    s.chimney(2.8,-5,6.5,9.5,w=0.7,mat='roof')
    s.chimney(4.35,3.35,5.5,7.9,w=0.7,mat='roof')
    s.chimney(-3.5,-3,4.2,6.1,w=0.65,mat='roof')
    s.box(-4.1,-2.9,-6.6,-5.4,4.9,5.9,mat='wall'); s.pyramid(-3.5,-6,0.85,0.85,5.9,6.7,mat='roof')
    s.win(((-4.1,-6.4),(-4.1,-5.6)),0.5,0.65,5.05,5.7)
    s.cone(2.75,-10,0.14,9.05,9.6,mat='trim',seg=6)
    s.steps(((8.3,-0.6),(8.3,0.6)),0.5,w=1.9,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
