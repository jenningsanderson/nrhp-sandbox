#!/usr/bin/env python3
"""Silva, Arthur D., Ranch (83002389), NW of Shoshone, Shoshone, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Ranch complex of shop, bridge piers, barn, pig facility and machine shed. Barn approx. 40 by 31 feet, high shingled lateral gambrel roof, enclosed flared eaves, shiplap gables above one-story random-rubble stone walls, hay door flanked by small square four-paned windows in gable facade, panelled doors, three small square windows high on right wall, poultry-house extension under extended left roof. Photo 1 shows the stone shop; barn form is from text.
MATCH: Chosen 12.8x12.8m candidate (17.4m from point) by size convergence with documented 12.2x9.4m barn plus poultry extension, over nearer 19.2x7.6m shed-like outline; complex has several buildings so flagged one-of-several, identity of this specific footprint is medium confidence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.1deg, model 12.2x9.4m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="83002389"; NAME='Silva, Arthur D., Ranch'; GERS="0264bc1c-ff3a-41c8-8cb8-561c6ab71d43"
ANG=89.1; EAVE=3.4; TOTAL=7.0; W=12.2; D=9.4; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.54, 0.50, 0.44, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.4545399,42.9934796)
FOOTPRINTS=[
 {'gersId': '0264bc1c-ff3a-41c8-8cb8-561c6ab71d43', 'version': 4, 'outline': [[-114.4544603, 42.9935366], [-114.4546171, 42.9935383], [-114.4546195, 42.9934226], [-114.4544627, 42.9934209], [-114.4544603, 42.9935366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002475a7e0159d5cc0843012352c7f4540f32c5272189d5cc066e954432c7f4540ee27637c189d5cc0bc0dc578287f45401e70b8ea159d5cc0d954826a287f45402475a7e0159d5cc0843012352c7f4540",-114.4545399,42.9934796)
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

def gambrel(s,u0,u1,v0,v1,eave,ridge,gable_mat='trim'):
    # documented gambrel profile: flared eave, steep lower slope, shallow upper slope
    vm=(v0+v1)/2; half=(v1-v0)/2
    # sharp two-slope gambrel (stage-5 multi-point profile read as a round arch):
    # small flared eave, steep lower slope to a hard break, shallow upper slope
    prof=[(-half-0.35,eave-0.15),(-half,eave+0.15),(-2.9,5.9),(0,ridge)]
    prof=prof+[( -x,h) for x,h in reversed(prof[:-1])]
    for (a,ha),(b,hb) in zip(prof,prof[1:]):
        quad(s,[(u0-0.35,vm+a,ha),(u1+0.35,vm+a,ha),(u1+0.35,vm+b,hb),(u0-0.35,vm+b,hb)],mat='roof')
    for u in (u0,u1):
        for (a,ha),(b,hb) in zip(prof,prof[1:]):
            quad(s,[(u,vm+a,eave-0.2),(u,vm+b,eave-0.2),(u,vm+b,hb),(u,vm+a,ha)],mat=gable_mat)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    gambrel(s,U0,U1,V0,V1,EAVE,TOTAL,gable_mat='wall')  # shiplap gables in wall tone, not cream trim
    s.walls(U0+1.5,U1-1.5,V1,V1+2.2,0,1.8,mat='wall')  # demoted poultry extension, shrunk/darkened
    s.roof_shed_v(U0+1.5,U1-1.5,V1,V1+2.4,3.0,1.95,over=0.1)
    return s
def openings(s):
    door(s,U0,CV-1.8,1.6,0.1,2.6,face='W')  # panelled double door offset left
    door(s,U0,CV+2.6,1.0,0.1,2.4,face='W')
    door(s,U0,CV,1.2,3.7,4.9,face='W')  # hay door in gable
    for dv in (-2.6,2.6): sash(s,U0,CV+dv,0.7,4.0,4.7,face='W')
    for du in (-3.6,0,3.6): sash(s,CU+du,V0,0.7,2.5,3.2)  # three high square windows
    return s
def features(s):
    s.band(U0,U1,V0,V1,3.15,3.45,mat='roof',off=0.12)  # flared eave / molding line, seated
    for h,half_w in ((4.3,3.95),(5.1,3.35),(5.85,2.92)):  # shiplap courses on gable face
     s.box(U0-0.09,U0+0.03,CV-half_w,CV+half_w,h,h+0.09,mat='roof')
    s.box(U0-0.35,U0,CV-0.15,CV+0.15,5.0,5.7,mat='trim')  # hay hook support
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 7.0m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
