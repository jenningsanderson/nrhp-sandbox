#!/usr/bin/env python3
"""Tamblyn, Agnes M., House (94001364), 1506 Seventeenth Ave., Lewiston, Idaho.
Evidence read/viewed: T-plan massing, top of T north-south, stem east-west, asymmetrical cross gable, cut-out first-story porch wrapping NE corner with second-story balcony above, outset box bay NW corner steep flared roof, deep recessed gable wall with prominent overhang over chamfered north wing, 2.5 stories high basement, coursed ashlar stone foundation, composition shingle walls/roof, stone chimney west rising above ridge, tripartite east window diamond transom, two front doors (south under porch, diagonal bay wall), rear one-story ell. Photo: tall north gable, porch/balcony, bay.
MATCH: Chosen 92afcf4e v4 score90 point-in-footprint area282m2; rect 418m2 overstates T-plan, model T blocks inset within outline, not full rectangle. Rejected ee2e9289 neighbor.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, W=21.4m D=19.5m center offset CU=-1.2 CV=1.2. Front north +v; T blocks inset, porch cut-out NE.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001364"; NAME='Tamblyn, Agnes M., House'; GERS="92afcf4e-8c8f-4dfd-95b3-d5b44fcdbc3f"
ANG=0; EAVE=7.2; TOTAL=10.6; W=21.4; D=19.5; CU=-1.2; CV=1.2
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.4, 0.35, 0.3, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="shingle-wall"
ANCHOR=(-117.010430010,46.402731680)
FOOTPRINTS=[
 {'gersId': '92afcf4e-8c8f-4dfd-95b3-d5b44fcdbc3f', 'version': 4, 'outline': [[-117.0104363, 46.4028305], [-117.0105517, 46.4028318], [-117.0105553, 46.4026709], [-117.0104856, 46.4026701], [-117.010486, 46.4026544], [-117.0102768, 46.4026522], [-117.0102751, 46.4027252], [-117.0103985, 46.4027265], [-117.0103973, 46.4027774], [-117.0104375, 46.4027778], [-117.0104363, 46.4028305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003dcc03fdaa405dc069aa27f38f334740b39a09e1ac405dc0f8640ffe8f3347402a1323f0ac405dc0834655b88a3347400d45cbcbab405dc0dd499fb18a33474037c478cdab405dc096cbeb2d8a33474015fa0560a8405dc0cb54771b8a334740a49de458a8405dc035a3d57f8c3347405b5b785eaa405dc0c45dbd8a8c334740dedd6f59aa405dc0b148b8358e334740ba490c02ab405dc0054713398e3347403dcc03fdaa405dc069aa27f38f334740",-117.010430010,46.402731680)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU-1.0,CV+1.0
    def _plain(seg,t,w,h0,h1,kind='rect',mat=None):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
                if w>1.45:
                    for f in (-1/6,1/6):
                        if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                        else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:  # diagonal facet: solid plain quads, trim behind
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    s.walls(CU-6.5,CU+1.5,CV-2.0,v1,0,EAVE)
    s.roof_gable(CU-6.5,CU+1.5,CV-2.0,v1,EAVE,TOTAL,axis='v',over=0.55)
    s.walls(CU-6.5,u1-1.0,v0+2.5,CV+2.0,0,EAVE-0.7)
    s.roof_gable(CU-6.5,u1-1.0,v0+2.5,CV+2.0,EAVE-0.7,TOTAL-1.2,axis='u',over=0.45)
    s.walls(CU-2.0,CU+3.5,v0,v0+3.0,0,3.3)
    s.roof_hip(CU-2.0,CU+3.5,v0,v0+3.0,3.3,4.8,1.4,over=0.3)
    F=((CU-6.5,v1),(CU+1.5,v1))
    for t in (0.3,0.7): s.win(F,t,1.0,1.6,3.5); s.win(F,t,1.0,4.7,6.6)
    s.win(F,0.5,1.35,7.6,9.3)
    E=((u1-1.0,v0+2.5),(u1-1.0,CV+2.0)); s.win(E,0.5,1.8,1.6,3.5); s.win(E,0.5,1.0,4.7,6.4)  # stage-5: on stem east face, not floating at u1
    for vv in (CV-0.5,CV+3.5,CV+6.5): s.win(((CU-6.5,vv-0.7),(CU-6.5,vv+0.7)),0.5,1.0,1.6,3.5); s.win(((CU-6.5,vv-0.7),(CU-6.5,vv+0.7)),0.5,1.0,4.7,6.6)  # west face of T top
    s.win(((CU+1.5,CV+2.0),(u1-1.0,CV+2.0)),0.35,1.1,0.8,3.2,'door')
    # stage-5: NW bay attached to T-top corner (was detached), steep flared roof
    s.box(CU-8.6,CU-5.6,v1-3.4,v1+0.6,0.6,3.9,mat='wall')
    s.pyramid(CU-7.1,v1-1.4,1.85,2.35,3.9,4.7,mat='roof')
    s.pyramid(CU-7.1,v1-1.4,1.35,1.8,4.7,5.9,mat='roof')
    s.win(((CU-8.6,v1+0.6),(CU-5.6,v1+0.6)),0.5,1.1,1.3,3.3,'door')
    s.win(((CU-8.6,v1-2.2),(CU-8.6,v1-0.6)),0.5,0.95,1.4,3.3)
    s.roof_shed_v(CU+1.5,u1-0.6,CV+2.0,v1-1.5,3.9,3.55,over=0.15)
    for uu in (CU+2.2,CU+5.2,u1-1.2): s.column(uu,v1-1.7,0.6,3.6,0.11)
    s.rail(((CU+1.6,v1-1.55),(u1-0.7,v1-1.55)),3.95,4.8,n=10)
    s.rail(((CU+1.6,v1-1.55),(u1-0.7,v1-1.55)),0.65,1.5,n=10)
    s.chimney(CU-6.2,CV-0.5,7.0,11.3,0.95,mat='trim')
    s.band(CU-6.5,CU+1.5,CV-2.0,v1,0,1.0,mat='trim',off=0.06)
    # stage-5: cut-out porch deck + balcony slab on seated columns, side rails,
    # deep north-gable overhang band; T stem/top junction trim
    s.box(CU+1.5,u1-0.6,CV+2.0,v1-1.4,0.45,0.68,mat='trim')
    s.box(CU+1.5,u1-0.6,CV+2.0,v1-1.4,3.82,4.05,mat='trim')
    for uu in (CU+2.2,CU+5.2,u1-1.2): s.cyl(uu,v1-1.7,0.13,0.68,3.85,mat='trim')
    s.rail(((u1-0.75,CV+2.1),(u1-0.75,v1-1.55)),3.95,4.8,n=8)
    s.rail(((u1-0.75,CV+2.1),(u1-0.75,v1-1.55)),0.68,1.5,n=8)
    s.box(CU-6.9,CU+1.9,v1-0.1,v1+0.32,EAVE-0.35,EAVE,mat='trim')
    s.box(CU+1.35,CU+1.65,CV+2.0,v1,0,EAVE,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
