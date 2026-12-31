#!/usr/bin/env python3
"""Pocatello Federal Building (77000452), Arthur Ave. and Lewis St., Pocatello, Idaho.
Evidence read/viewed: Three-story brick/terra-cotta federal building, original main facade seven-bay front, main entry centered, brick pilasters separate windows two top stories, terra-cotta Greek Key course above ground floor, terra-cotta cornice, egg-and-dart pilaster capitals/mouldings/modillions, later addition left of principal facade matching style, third extension one-story ell + truck platform rear. Photo: long 3-story facade, pilasters, cornice, centered entry steps.
MATCH: Chosen a585e87e v2 score90 point-in-footprint area1515m2 merged main+addition+rear ell. Historic main+matching addition inset as 38x20m block on NE frontage; rear one-story ell demoted (low block), not full merged rectangle at 3 stories. Rejected a3815e4e/f4af2be7 neighbors.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 129.7deg, W=47.3m D=34.7m center offset CU=-6.1 CV=-1.3. Front NE -v; inset block offset -v, rear ell low +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000452"; NAME='Pocatello Federal Building'; GERS="a585e87e-6b66-42b6-b6bb-0dd4a8bb915c"
ANG=129.7; EAVE=12.6; TOTAL=13.4; W=47.3; D=34.7; CU=-6.1; CV=-1.3
WALL=[0.66, 0.42, 0.32, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-112.450831817,42.861111433)
FOOTPRINTS=[
 {'gersId': 'a585e87e-6b66-42b6-b6bb-0dd4a8bb915c', 'version': 2, 'outline': [[-112.4511202, 42.8611415], [-112.4507514, 42.860814], [-112.4504232, 42.8610126], [-112.4507497, 42.8613026], [-112.4509521, 42.8611802], [-112.4509943, 42.8612177], [-112.4511202, 42.8611415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000029644227df1c5cc03cdd79e2396e45401468661cd91c5cc02ff834272f6e45400557d4bbd31c5cc0d3382fa9356e4540a30b4515d91c5cc0da7ae1293f6e454000643266dc1c5cc03b7b1d273b6e4540ad4b3217dd1c5cc0401eb0613c6e454029644227df1c5cc03cdd79e2396e4540",-112.450831817,42.861111433)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU+2,CV-5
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
    s.walls(CU-17,CU+21,CV-15,CV+5,0,EAVE)
    s.box(CU-17.3,CU+21.3,CV-15.3,CV+5.3,EAVE,TOTAL,mat='roof')  # stage-5: flat roof roof-coloured, not brick slab
    s.walls(CU-8,CU+14,CV+5,CV+14,0,4.2)
    s.box(CU-8,CU+14,CV+5,CV+14,4.2,4.6,mat='roof')
    F=((CU-17,CV-15),(CU+21,CV-15))
    for i in range(9):
     t=(i+0.5)/9
     s.win(F,t,1.35,1.1,3.9); s.win(F,t,1.35,5.3,8.1); s.win(F,t,1.35,9.3,11.9)
    s.win(F,0.5,2.0,0.35,3.9,'door')
    for vv in (CV-11.5,CV-7.5,CV-3.5,CV+0.5):  # stage-5: end windows on actual end faces (were floating at frame u0/u1)
     s.win(((CU+21,vv-0.8),(CU+21,vv+0.8)),0.5,1.3,5.3,8.1); s.win(((CU+21,vv-0.8),(CU+21,vv+0.8)),0.5,1.3,9.3,11.9)
     s.win(((CU-17,vv+0.8),(CU-17,vv-0.8)),0.5,1.3,5.3,8.1); s.win(((CU-17,vv+0.8),(CU-17,vv-0.8)),0.5,1.3,9.3,11.9)
    for i in range(10):
     uu=CU-17+i*38/9; s.box(uu-0.32,uu+0.32,CV-15.35,CV-14.9,4.4,EAVE,mat='wall')
    s.band(CU-17,CU+21,CV-15,CV+5,4.25,4.75,mat='trim',off=0.13)
    s.band(CU-17,CU+21,CV-15,CV+5,EAVE-0.65,EAVE-0.05,mat='trim',off=0.16)
    s.brackets(F,EAVE-0.7,n=24)
    s.steps(F,0.5,w=3.4,top=0.55,n=4)
    s.chimney(CU-10,CV-2,EAVE,TOTAL+1.1,1.1)
    # stage-5: Greek-key course blocks + cornice dentils seated on front face
    for i in range(18):
     uu=CU-16+i*36/17; s.box(uu-0.3,uu+0.3,CV-15.42,CV-15.08,4.32,4.68,mat='trim')
    s.box(CU-17.4,CU+21.4,CV-15.45,CV-15.05,EAVE-0.12,EAVE+0.28,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.6m/total 13.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
