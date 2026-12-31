#!/usr/bin/env python3
"""McCammon State Bank Building (79000771), Center and 3rd Sts., McCammon, Idaho.
Evidence read/viewed: Two-story brick Romanesque Revival bank block, narrow round-arched entries onto inset corner porch against double-width round-arched windows adjacent bays, string courses upper facade, recessed architraves, rusticated stone foundation/sills/trim, corbelled brick cornice panels. Photo: corner chamfer entry, arched ground openings, tall round-arch upper windows, parapet cornice, side wing lower.
MATCH: Chosen e687c0f2 v2 score90 point-in-footprint area789m2 merged bank+adjacent commercial mass. Historic bank inset 25x16m at corner end of outline; remainder demoted low side block, not 2-story full footprint. Rejected Sinclair/Short Stop named neighbors.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 109.2deg, W=34.9m D=22.7m center offset CU=0 CV=0. Front faces -v and -u corner; inset block offset -u/-v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000771"; NAME='McCammon State Bank Building'; GERS="e687c0f2-7130-415e-87df-7efa8155c4f4"
ANG=109.2; EAVE=8.4; TOTAL=9.3; W=34.9; D=22.7; CU=0; CV=0
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.194532350,42.653780900)
FOOTPRINTS=[
 {'gersId': 'e687c0f2-7130-415e-87df-7efa8155c4f4', 'version': 2, 'outline': [[-112.1943314, 42.6536658], [-112.1944709, 42.6539627], [-112.1947333, 42.653896], [-112.1945938, 42.6535991], [-112.1943314, 42.6536658]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007fe5f7ec6f0c5cc0c0c12852ab53454084e11236720c5cc0e5a6bc0cb55345404cbca882760c5cc01c7e37ddb253454048c08d39740c5cc0f798a322a95345407fe5f7ec6f0c5cc0c0c12852ab534540",-112.194532350,42.653780900)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=u0+13.5,v0+9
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
    s.walls(u0+1,u0+26,v0+1,v0+17,0,EAVE)
    s.box(u0+0.7,u0+26.3,v0+0.7,v0+17.3,EAVE,TOTAL,mat='roof')  # stage-5: flat roof roof-coloured, not brick slab
    s.walls(u0+26,u1-1,v0+3,v1-3,0,4.6)
    s.box(u0+26,u1-1,v0+3,v1-3,4.6,5.0,mat='roof')
    F=((u0+1,v0+1),(u0+26,v0+1))
    for i in range(6):
     t=(i+0.5)/6; s.win(F,t,1.65,4.9,7.8,'arch'); s.win(F,t,1.9,0.7,3.9,'arch')
    G=((u0+1,v0+17),(u0+1,v0+1))
    for i in range(4):
     t=(i+0.5)/4; s.win(G,t,1.55,4.9,7.8,'arch'); s.win(G,t,1.8,0.7,3.9,'arch')
    s.win(F,0.08,1.25,0.35,3.6,'arch')
    s.band(u0+1,u0+26,v0+1,v0+17,4.35,4.75,mat='trim',off=0.12)
    s.band(u0+1,u0+26,v0+1,v0+17,EAVE-0.75,EAVE-0.15,mat='trim',off=0.14)
    s.band(u0+1,u0+26,v0+1,v0+17,0,0.65,mat='trim',off=0.09)
    for i in range(7):
     uu=u0+1+i*25/6; s.box(uu-0.26,uu+0.26,v0+0.68,v0+1.15,0.5,EAVE,mat='wall')
    # stage-5: inset corner porch diagonal + arch entry, corbel panels, parapet cap
    s.seg((u0+1,v0+3.4),(u0+3.4,v0+1),0,EAVE,mat='wall')
    s.win(((u0+1,v0+3.4),(u0+3.4,v0+1)),0.5,1.15,0.35,3.6,'arch')
    s.cyl(u0+1.15,v0+1.15,0.15,0,EAVE-0.6,mat='trim')
    for i in range(12):
     uu=u0+2+i*23/11; s.box(uu-0.32,uu+0.32,v0+0.62,v0+1.02,EAVE-0.62,EAVE-0.18,mat='trim')
    s.band(u0+0.7,u0+26.3,v0+0.7,v0+17.3,TOTAL-0.18,TOTAL+0.08,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
