#!/usr/bin/env python3
"""Blatchley Hall (78001055), College of Idaho campus, Caldwell, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Colonial Revival Boise sandstone house/hall, two-story pedimented portico with four wooden columns (originally five), denticulated cornice, low hipped roof, asymmetrical tudoresque stuccoed half-timbered second story, circular pediment window, north-of-center front door, one-story carriage porch with hipped roof on Ionic columns north of portico, tall stained-glass stair window on north side, 1928 one-story stucco theater addition at southeast. Photo shows stone lower story, half-timbered upper, portico and carriage porch.
MATCH: Exact-name point-in-footprint candidate; 33.9x26.2m/666m2 outline includes additions, so main house modelled at reduced documented-form scale with theater addition demoted; one-of-several.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90.5deg, model 18.0x14.0m offset (2,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="78001055"; NAME='Blatchley Hall'; GERS="96bfbe4f-85b7-4592-9d24-575854ce30c8"
ANG=90.5; EAVE=7.2; TOTAL=9.4; W=18.0; D=14.0; CU=2; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
ANCHOR=(-116.6753295090909,43.6523396)
FOOTPRINTS=[
 {'gersId': '96bfbe4f-85b7-4592-9d24-575854ce30c8', 'version': 3, 'outline': [[-116.6752411, 43.6523611], [-116.6752427, 43.6525076], [-116.675338, 43.652507], [-116.675443, 43.6525064], [-116.6754409, 43.6523161], [-116.675484, 43.6523158], [-116.675483, 43.6522283], [-116.6753182, 43.6522293], [-116.6753179, 43.6522007], [-116.675157, 43.6522017], [-116.6751588, 43.6523616], [-116.6752411, 43.6523611]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000905a7226372b5dc05fd78a9180d345403757282d372b5dc01b32795e85d34540bfefdfbc382b5dc09eb4705985d34540fad346753a2b5dc02137685485d345405ff8776c3a2b5dc0bf130e187fd34540293e3e213b2b5dc000d589157fd3454041800c1d3b2b5dc0490389377cd3454031d9d369382b5dc01a7fec3f7cd34540d1b99168382b5dc0d37602507bd3454097aab4c5352b5dc0a3f265587bd34540d36641cd352b5dc04795bc9580d34540905a7226372b5dc05fd78a9180d34540",-116.6753295090909,43.6523396)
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

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,3.8)  # sandstone first story
    s.walls(U0,U1,V0,V1,3.8,EAVE,mat='trim')  # stucco/half-timber second story
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.5,over=0.45)
    s.walls(U0-4.6,U0,V0+0.5,V0+6.5,0,3.2,mat='trim')  # 1928 theater addition, demoted/shrunk
    s.box(U0-4.6,U0,V0+0.5,V0+6.5,3.2,3.5,mat='roof')
    return s
def openings(s):
    door(s,CU+2.2,V1,1.2,0.4,3.2)  # front door north of center (west facade v+)
    for du in (-6,-3,5.5):
     sash(s,CU+du,V1,1.15,1.0,3.2); sash(s,CU+du,V1,1.15,4.5,6.6)
    for du in (-5,0,5):
     sash(s,CU+du,V0,1.15,4.5,6.6); sash(s,CU+du,V0,1.15,1.0,3.2)  # lower stone sash, back
    sash(s,U1,CV,1.5,1.2,6.4,face='E')  # tall stair window, north side
    for dv in (-3.5,3.5): sash(s,U0,CV+dv,1.1,1.0,3.2,face='W')  # lower stone end sash
    sash(s,U0-4.6,V0+3.5,1.0,1.1,2.7,face='W'); sash(s,U0-2.3,V0+0.5,1.0,1.1,2.7)  # theater addition sash, seated
    return s
def features(s):
    for du in (-3.3,-1.1,1.1,3.3):
     s.column(CU+1+du,V1+2.6,0.4,6.9,0.33)  # four portico columns, stouter
     s.box(CU+0.55+du,CU+1.45+du,V1+2.15,V1+3.05,6.55,6.9,mat='trim')  # capital
    s.box(CU-3.75,CU+5.75,V1-0.1,V1+3.05,6.9,7.35,mat='trim')  # portico entablature (columns no longer float)
    s.roof_gable(CU-3.6,CU+5.6,V1,V1+3.0,7.35,TOTAL-0.15,axis='v',over=0.22,gable='trim')  # pediment
    tri(s,[(CU-3.6,V1+3.22,7.35),(CU+5.6,V1+3.22,7.35),(CU+1,V1+3.22,TOTAL-0.15)],mat='trim')  # pediment face
    sash(s,CU+1,V1+3.28,0.8,7.75,8.55,bar=False)  # circular pediment window, plain sash read (no fan disc)
    # half-timbered upper story, restrained: thin brown (roof-mat) studs at wide
    # spacing on front/ends only -- stage-5 black accent grid on all faces removed;
    # accent is glazing [0.10,0.14,0.18] and must not read as timber
    for i in range(7):
     u=U0+1.5+i*2.5
     s.box(u-0.05,u+0.05,V1-0.02,V1+0.08,3.95,EAVE,mat='roof')
    for i in range(5):
     v=V0+1.6+i*2.7
     s.box(U1-0.02,U1+0.08,v-0.05,v+0.05,3.95,EAVE,mat='roof')
     s.box(U0-0.08,U0+0.02,v-0.05,v+0.05,3.95,EAVE,mat='roof')
    s.band(U0,U1,V0,V1,3.72,3.95,mat='roof',off=0.07)  # sill rail / water table only, no mid rail
    s.box(CU+5.8,CU+9.4,V1,V1+3.2,3.35,3.62,mat='trim')  # carriage porch entablature
    s.roof_hip(CU+5.8,CU+9.4,V1,V1+3.2,3.62,4.55,1.3,over=0.25)  # carriage porch hipped roof
    for du in (6.2,9.0): s.column(CU+du,V1+2.9,0,3.35,0.18)
    s.band(U0,U1,V0,V1,6.75,7.2,mat='trim',off=0.13)  # denticulated cornice level
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.4m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
