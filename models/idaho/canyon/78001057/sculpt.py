#!/usr/bin/env python3
"""Horse Barn (78001057), NE of Nampa at Idaho State School and Hospital, Nampa, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
38 by 76 foot frame horse barn with flared round roof, centered sliding doors with six-light casement and door either side on gable end, vertical sliding hay door with square braced hood flanked by windows, rectangular cupola with flared round roof, shed dormer on north side, 14 windows on north first story and 15 on south. Photo shows white barn, huge curved/flared roof, cupola, shed dormer and row of small side windows.
MATCH: Point-in-footprint; 20.9x11.7m outline matches documented 23.2x11.6m closely (length slightly short in footprint), accepted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90.0deg, model 20.9x11.6m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="78001057"; NAME='Horse Barn'; GERS="75796a7f-96e0-4170-b276-1eb37f107713"
ANG=90.0; EAVE=3.7; TOTAL=8.4; W=20.9; D=11.6; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.88, 0.87, 0.83, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-116.5256145,43.60322549999999)
FOOTPRINTS=[
 {'gersId': '75796a7f-96e0-4170-b276-1eb37f107713', 'version': 2, 'outline': [[-116.525542, 43.603131], [-116.525542, 43.60332], [-116.525687, 43.60332], [-116.525687, 43.603131], [-116.525542, 43.603131]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002aabe97aa2215dc0151a886533cd45402aabe97aa2215dc0e882fa9639cd4540ac3b16dba4215dc0e882fa9639cd4540ac3b16dba4215dc0151a886533cd45402aabe97aa2215dc0151a886533cd4540",-116.5256145,43.60322549999999)
T,_th=uv_transform(ANG)
def sash(s,u,v,w,h0,h1,face='S',bar=True):
    # plain rectangular sash: trim frame + dark glazing + optional meeting rail
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        if bar: s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        if bar: s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
def _P3(u,v,h):
    x,y=T(u,v); return [x,h,-y]
def quad(s,pts,mat='roof'):
    s.B.g.quad(mat,*[_P3(u,v,h) for u,v,h in pts],u=3,v=2)
def tri(s,pts,mat='wall'):
    s.B.g.triangle(mat,*[_P3(u,v,h) for u,v,h in pts])
def arch(s,u,v,w,h0,h1,face='S'):
    # plain segmental-arch sash built from strips: no fan/X triangulation
    spring=h1-w*0.32
    sash(s,u,v,w,h0,spring,face=face)
    for k in range(5):
        off=(k-2)*w/5; hh=spring+(h1-spring)*(1-(off/(w/2))**2)**0.5
        if face in 'SN':
            s.box(u+off-w/10-0.05,u+off+w/10+0.05,v-0.06,v+0.06,spring-0.05,hh+0.07,mat='trim')
            s.box(u+off-w/10,u+off+w/10,v-0.085,v+0.085,spring-0.05,hh,mat='accent')
        else:
            s.box(u-0.06,u+0.06,v+off-w/10-0.05,v+off+w/10+0.05,spring-0.05,hh+0.07,mat='trim')
            s.box(u-0.085,u+0.085,v+off-w/10,v+off+w/10,spring-0.05,hh,mat='accent')

def curved_roof(s,u0,u1,cv,half,eave,ridge,mat='roof',gable_mat=None):
    # flared round-roof profile: steep flared eave curving to shallow ridge
    prof=[(-half-0.55,eave-0.35),(-half,eave+0.55),(-half*0.82,eave+(ridge-eave)*0.42),(-half*0.55,eave+(ridge-eave)*0.72),(-half*0.28,ridge-0.28),(0,ridge)]
    prof=prof+[(-x,h) for x,h in reversed(prof[:-1])]
    for (a,ha),(b,hb) in zip(prof,prof[1:]):
        quad(s,[(u0-0.4,cv+a,ha),(u1+0.4,cv+a,ha),(u1+0.4,cv+b,hb),(u0-0.4,cv+b,hb)],mat=mat)
    if gable_mat:
        for u in (u0,u1):
            for (a,ha),(b,hb) in zip(prof,prof[1:]):
                quad(s,[(u,cv+a,eave-0.4),(u,cv+b,eave-0.4),(u,cv+b,hb),(u,cv+a,ha)],mat=gable_mat)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    curved_roof(s,U0,U1,CV,D/2,EAVE,TOTAL-0.1,gable_mat='wall')  # signature flared round roof
    return s
def openings(s):
    door(s,U0,CV,2.6,0.1,3.1,face='W')  # centered sliding doors, gable end
    for dv in (-3.8,3.8):
     sash(s,U0,CV+dv,0.9,1.3,2.5,face='W'); door(s,U0,CV+dv*1.35,0.9,0.1,2.4,face='W')
    door(s,U0,CV,1.5,4.3,6.3,face='W')  # hay door
    for dv in (-3.2,3.2): sash(s,U0,CV+dv,0.9,4.6,5.8,face='W')
    for i in range(14): sash(s,U0+1.4+i*1.38,V1,0.62,1.7,2.7)  # north 14 documented
    for i in range(15): sash(s,U0+1.1+i*1.32,V0,0.62,1.7,2.7)  # south 15 documented
    return s
def features(s):
    s.box(CU-1.6,CU+1.6,CV-1.1,CV+1.1,TOTAL-1.0,TOTAL+0.65,mat='wall')  # rectangular cupola
    curved_roof(s,CU-1.6,CU+1.6,CV,1.15,TOTAL+0.65,TOTAL+1.75,gable_mat='wall')  # flared round cupola roof
    for du in (-1.0,0,1.0): sash(s,CU+du,CV-1.15,0.65,TOTAL-0.65,TOTAL+0.4)
    s.box(CU+3.2,CU+5.4,V1-2.6,V1-0.4,4.9,6.3,mat='wall')  # north shed dormer
    s.roof_shed_v(CU+3.2,CU+5.4,V1-2.7,V1-0.3,5.6,6.5,over=0.12)
    sash(s,CU+4.3,V1-0.35,1.1,5.15,6.05)
    s.box(U0-0.7,U0,CV-1.0,CV+1.0,6.3,6.65,mat='trim')  # hay hood
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 8.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
