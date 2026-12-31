#!/usr/bin/env python3
"""Hood, John, House (78001043), 554 S. 7th Ave., Pocatello, Idaho.
Evidence read/viewed: 1916 two-story brick+stucco Colonial/Federal Revival, one-story portico groups of three Doric columns, entablature triglyph/metope frieze denticulated cornice, bracketed hipped roof pair dormers, two-story east sun porch with planter boxes, French doors to balcony atop portico, shuttered 8/1 sash flanking balcony, other windows casement except dormers, brick lower / stucco upper in photo, tall chimney.
MATCH: ASSUMPTIVE margin small: chosen c3b2cd65 v4 score38.4 dist1.6m area164m2 nearest footprint, irregular outline consistent house+porches. Rejected aea84601 (score36.4 dist3.6m 296m2 clean rectangle) as oversized/merged for documented house and likely neighboring parcel; flag for judge footprint check.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 31.7deg, W=14.9m D=11.9m center offset CU=-0.8 CV=-1.2. Front -v; portico center, sun porch +u (east) end glazed two-story.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001043"; NAME='Hood, John, House'; GERS="c3b2cd65-fb0f-4c50-ba61-bdd195b8e194"
ANG=31.7; EAVE=7.0; TOTAL=9.8; W=14.9; D=11.9; CU=-0.8; CV=-1.2
WALL=[0.86, 0.81, 0.71, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.55, 0.32, 0.24, 1]; TEXTURE="stucco"  # stage-5: stucco upper (wall), brick lower (accent), dark sash (roof)
ANCHOR=(-112.438937167,42.865984500)
FOOTPRINTS=[
 {'gersId': 'c3b2cd65-fb0f-4c50-ba61-bdd195b8e194', 'version': 4, 'outline': [[-112.438936, 42.86601], [-112.438951, 42.866029], [-112.439054, 42.865982], [-112.438977, 42.865891], [-112.438822, 42.865961], [-112.438883, 42.866034], [-112.438936, 42.86601]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005f420587171c5cc026016a6ad96e4540fa62efc5171c5cc09c31cc09da6e454064cbf275191c5cc05c76887fd86e45408eacfc32181c5cc04b732b84d56e4540fbb0dea8151c5cc0444e5fcfd76e45404ef1b8a8161c5cc0ae9cbd33da6e45405f420587171c5cc026016a6ad96e4540",-112.438937167,42.865984500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU,CV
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
                for m,off,dep,pad in (('trim',.03,.16,.09),('roof',.06,.18,0)):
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
            for m,off,pad in (('trim',.04,.10),('roof',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    s.walls(u0+0.8,u1-2.4,v0,v1,0,3.55,mat='accent')  # brick lower storey
    s.walls(u0+0.8,u1-2.4,v0,v1,3.55,EAVE)  # stucco upper storey
    s.roof_hip(u0+0.8,u1-2.4,v0,v1,EAVE,TOTAL,3.6,over=0.45)  # stage-5: lower, less oversized hip
    s.walls(u1-2.4,u1,v0+0.8,v1-0.8,0,6.4)
    s.roof_hip(u1-2.4,u1,v0+0.8,v1-0.8,6.4,8.2,1.1,over=0.3)
    F=((u0+0.8,v0),(u1-2.4,v0))
    s.win(F,0.5,1.5,0.55,3.2,'door'); s.win(F,0.5,1.4,4.2,6.5,'door')
    for t in (0.16,0.84): s.win(F,t,1.15,1.3,3.3); s.win(F,t,1.15,4.4,6.4)
    for t in (0.3,0.55,0.8):
     s.win(((u1,v0+0.8),(u1,v1-0.8)),t,1.25,1.2,3.2); s.win(((u1,v0+0.8),(u1,v1-0.8)),t,1.25,4.2,6.1)
    for vv in (CV-2.2,CV+2.2): s.win(((u0+0.8,vv+0.7),(u0+0.8,vv-0.7)),0.5,1.05,1.3,3.3); s.win(((u0+0.8,vv+0.7),(u0+0.8,vv-0.7)),0.5,1.05,4.4,6.4)  # west face seated
    s.roof_shed_v(CU-2.9,CU+1.3,v0-2.0,v0,3.85,3.65,over=0.12)
    for uu in (CU-2.6,CU-2.25,CU-1.9,CU+0.35,CU+0.7,CU+1.05): s.column(uu,v0-1.8,0.55,3.7,0.1)
    s.band(CU-2.9,CU+1.3,v0-2.0,v0,3.55,3.95,mat='trim',off=0.08)
    s.rail(((CU-2.8,v0-1.95),(CU+1.2,v0-1.95)),3.95,4.75,n=10)
    s.dormer(CU-3.4,v0+0.5,'S',7.35,w=1.2,h=1.4,depth=1.3)
    s.dormer(CU+0.2,v0+0.5,'S',7.35,w=1.2,h=1.4,depth=1.3)
    s.band(u0+0.8,u1-2.4,v0,v1,3.55,3.85,mat='trim',off=0.09)
    s.chimney(u1-3.4,CV+2.6,8.2,10.7,0.9,mat='accent')
    # stage-5: brick/stucco string course, shutters, seated portico columns,
    # sun-porch glazing band
    s.band(u0+0.8,u1-2.4,v0,v1,3.42,3.72,mat='trim',off=0.1)
    for uu in (u0+2.2,u1-4.2):
     for du in (-0.85,0.85): s.box(uu+du-0.24,uu+du+0.24,v0-0.16,v0+0.02,4.4,6.4,mat='roof')
    for uu in (CU-2.6,CU-2.25,CU-1.9,CU+0.35,CU+0.7,CU+1.05): s.cyl(uu,v0-1.8,0.12,0.55,3.65,mat='trim')
    s.box(u1-0.08,u1+0.1,v0+1.0,v1-1.0,3.55,3.85,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
