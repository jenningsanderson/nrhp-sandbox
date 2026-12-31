#!/usr/bin/env python3
"""Nampa Depot (72000438), 12th Ave. and Front St., Nampa, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Pressed brick and sandstone depot 113ft7in by 36ft10in, eclectic Romanesque/Renaissance/Baroque, massive central French Renaissance block flanked by two advancing Baroque bays, dormers above bays ending in ogee arches with ornate finials, finials at roof points, reddish tile/shingle roof. Historic photo shows steep tile roofs, central tower-like block, arched entry and flanking bays.
MATCH: Candidate named Nampa Train Depot, 10.2m from point, 38.6x13.0m vs documented 34.6x11.2m: accepted, modelled at documented size.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 137.2deg, model 34.6x11.2m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="72000438"; NAME='Nampa Depot'; GERS="27a18ff6-3da1-47ee-a454-ab50fc4b03d1"
ANG=137.2; EAVE=5.6; TOTAL=11.5; W=34.6; D=11.2; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.48, 0.27, 0.2, 1]; ROOF=[0.54, 0.24, 0.17, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.55876596521739,43.57958426086957)
FOOTPRINTS=[
 {'gersId': '27a18ff6-3da1-47ee-a454-ab50fc4b03d1', 'version': 2, 'outline': [[-116.5586638, 43.5795216], [-116.5585614, 43.5794505], [-116.5584715, 43.5795179], [-116.5588198, 43.5797528], [-116.558915, 43.579682], [-116.5588865, 43.579662], [-116.5588907, 43.5796549], [-116.5588903, 43.5796442], [-116.5588842, 43.5796362], [-116.558872, 43.5796283], [-116.5588549, 43.5796233], [-116.5588392, 43.5796232], [-116.5588258, 43.5796275], [-116.5587479, 43.5795706], [-116.5587508, 43.5795655], [-116.5587512, 43.579556], [-116.5587478, 43.5795469], [-116.5587408, 43.5795389], [-116.5587289, 43.5795319], [-116.5587145, 43.5795283], [-116.5586992, 43.5795285], [-116.5586903, 43.5795305], [-116.5586707, 43.5795165], [-116.5586638, 43.5795216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000018000000629dcf25c1235dc0ada987c32dca4540b6735078bf235dc04f93196f2bca4540e00f3fffbd235dc02af97da42dca4540dd561fb4c3235dc0d9e1f95635ca45409b8f6b43c5235dc0390a100533ca454042ebe1cbc4235dc0f25d4a5d32ca454078a27fddc4235dc0ab3bbb2132ca45404e23d2dbc4235dc07528f9c731ca454012503cc2c4235dc0f349dd8431ca45409ba9108fc4235dc0052b984231ca454066ad5747c4235dc0f3bfa61831ca454042ee7d05c4235dc05e00d01731ca45404eca49cdc3235dc05e2ee23b31ca45405b4d8d86c2235dc08e5c925e2fca45404927b792c2235dc0e831ca332fca454073a66494c2235dc0ac1919e42eca454091ed2186c2235dc0c4ffc2972eca454037bcc568c2235dc04221a7542eca45402035dc36c2235dc08fbeee192eca4540435376fac1235dc0a1cdbbfb2dca45404a134abac1235dc0cb4c69fd2dca4540eac5f594c1235dc06b44300e2eca4540f06ec042c1235dc0067fbf982dca4540629dcf25c1235dc0ada987c32dca4540",-116.55876596521739,43.57958426086957)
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
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.3,6.5,over=0.55)  # steep tile roof
    s.walls(CU-4.6,CU+4.6,V0-1.35,V1+1.35,0,8.3)  # massive central tower block, raised
    s.roof_hip(CU-4.6,CU+4.6,V0-1.35,V1+1.35,8.3,TOTAL,2.4,over=0.5)  # steep central tile roof
    s.band(CU-4.6,CU+4.6,V0-1.35,V1+1.35,7.75,8.3,mat='trim',off=0.14)  # sandstone entablature
    for du in (-12.5,12.5):  # advancing Baroque bays, ROUNDED (faceted cylinder
     s.cyl(CU+du,V0+0.9,3.4,0,5.6,mat='wall',seg=18)  # intersecting main wall)
     s.cone(CU+du,V0+0.9,3.75,5.6,8.1,mat='roof',seg=18)  # conical tile bay roof
     s.cyl(CU+du,V0+0.9,3.52,5.25,5.6,mat='trim',seg=18)  # sandstone bay cornice ring
    return s
def openings(s):
    arch(s,CU,V0-1.35,2.3,0.1,4.1)  # round-arched entry, seated on tower front wall
    for du in (-16.3,-7.6,7.6,16.3):  # seated on main wall V0 (was V0-0.6, floating)
     arch(s,CU+du,V0,1.25,1.1,3.8)
    for du in (-2.6,0,2.6): arch(s,CU+du,V0-1.35,1.05,4.7,7.3)
    for du in (-12.5,12.5):  # rounded-bay sash on cylinder surface, proud
     arch(s,CU+du,V0-2.5,1.35,1.2,3.9)
     arch(s,CU+du-2.3,V0-1.6,1.0,1.2,3.9); arch(s,CU+du+2.3,V0-1.6,1.0,1.2,3.9)
    return s
def features(s):
    for du in (-4.6,4.6):  # tower corner turrets with conical tile caps
     s.cyl(CU+du,V0-1.35,0.85,0,9.0,mat='wall',seg=12)
     s.cone(CU+du,V0-1.35,1.02,9.0,10.7,mat='roof',seg=12)
     s.cone(CU+du,V0-1.35,0.13,10.7,11.35,mat='roof',seg=8)  # dark finial, not white spike
    s.band(CU-4.6,CU+4.6,V0-1.35,V1+1.35,4.35,4.72,mat='trim',off=0.12)  # tower sandstone band
    for du in (-12.5,12.5):  # large ogee dormers above bays, seated into roof slope
     s.box(CU+du-1.7,CU+du+1.7,V0-1.0,V0+2.3,5.2,7.9,mat='wall')
     s.box(CU+du-1.85,CU+du+1.85,V0-1.12,V0+2.3,7.9,8.55,mat='roof')  # ogee swell
     s.box(CU+du-1.25,CU+du+1.25,V0-0.95,V0+2.1,8.55,9.25,mat='roof')  # ogee taper
     s.box(CU+du-0.55,CU+du+0.55,V0-0.7,V0+1.8,9.25,9.75,mat='roof')  # ogee neck
     arch(s,CU+du,V0-1.0,1.5,5.55,7.75)
     s.cone(CU+du,V0+0.55,0.16,9.75,10.55,mat='roof',seg=8)  # dark finial (not spire/statue)
    for du in (-4.5,4.5): s.cone(CU+du,CV,0.16,TOTAL-0.2,TOTAL+0.55,mat='roof',seg=8)  # dark roof finials
    s.chimney(U0+2.5,CV,6.5,9.6,w=1.1,mat='wall')
    s.band(U0,U1,V0,V1,4.9,5.35,mat='trim',off=0.1)  # sandstone band
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 11.5m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
