#!/usr/bin/env python3
"""Lockman, Jacob P. House (05000735), 23 9th Ave. N, Nampa, Idaho.
Evidence: Section 7: "substantial two-and-a-half-story American Foursquare... raised, sandstone foundation with brick upper walls... quoins made from white terra cotta bricks... primary facade faces southwest... full-length front porch, supported by simple Tuscan columns. A pediment pierces the roofline of the porch. A full-length, covered balcony... centrally-placed front door is flanked by two large, cottage windows... asphalt-shingled, hipped roof with belcast eaves... centrally placed, hipped-roof dormer... northwest side... large chimney... three one-over-one windows each story... southeast... projecting bay window with a copper roof... rear one-story projection." Interior 4,700 sq ft on four levels.
MATCH: Nearest candidate 19.7m from point but 1,159.1m2 OSM polygon spanning the whole lot/block, ~10x the ~110m2 floor plate implied by 4,700sqft/4 levels. Merged/overscale footprint; documented foursquare block inset at anchor, flagged too-big. Address/point identity itself is strong.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -45deg, model 10.6x10.0m at anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash only, dark glazing accent."""
import math, sys
from pathlib import Path
REF="05000735"; NAME='Lockman, Jacob P. House'; GERS="63c3ae61-bf17-4845-a017-8ce3a62774cc"
ANG=-45; EAVE=7.6; TOTAL=10.6; W=10.6; D=10.0; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.46, 0.27, 0.21, 1]; ROOF=[0.24, 0.23, 0.22, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.56139675, 43.5824115)
FOOTPRINTS=[{'gersId': '63c3ae61-bf17-4845-a017-8ce3a62774cc', 'version': 1, 'outline': [[-116.561473, 43.582461], [-116.561508, 43.582484], [-116.561795, 43.582258], [-116.561623, 43.582143], [-116.561267, 43.582424], [-116.561205, 43.582382], [-116.561052, 43.582504], [-116.561251, 43.582636], [-116.561473, 43.582461]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009225732cef235dc0051901158eca4540501c40bfef235dc0bd38f1d58eca45409b030473f4235dc0cdea1d6e87ca45409c6b98a1f1235dc0344c6da983ca4540bd546ccceb235dc0e833a0de8cca4540825660c8ea235dc0b9e34d7e8bca4540bfd6a546e8235dc004e5b67d8fca45403a765089eb235dc073bc02d193ca45409225732cef235dc0051901158eca4540",-116.56139675,43.5824115)
T,_th=uv_transform(ANG)

def sash(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')

def massing():
    s=UVSculptor(PTS,T,_th)
    s.box(U0,U1,V0,V1,0,1.0,mat='trim')  # raised sandstone foundation
    s.walls(U0,U1,V0,V1,1.0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.1,over=0.7)
    s.walls(U0+0.6,U1-0.6,V1,V1+2.8,1.0,3.9)  # rear one-story projection, same brick
    s.roof_hip(U0+0.6,U1-0.6,V1,V1+2.8,3.9,5.1,1.2,over=0.4)
    return s
def openings(s):
    door(s,CU,V0,1.1,1.0,3.3); door(s,CU,V0,1.0,4.3,6.5)  # front + balcony doors
    for du in (-3.2,3.2): sash(s,CU+du,V0,1.3,1.5,3.4)  # cottage windows
    for du in (-3.7,-2.7,2.7,3.7): sash(s,CU+du,V0,0.8,4.6,6.6)  # paired 2nd-story
    for dv in (-3.4,-0.2,3.0):
     sash(s,U0,CV+dv,0.85,1.6,3.5,face='W'); sash(s,U0,CV+dv,0.85,4.7,6.7,face='W')  # NW 3/story
    s.box(U1,U1+0.7,CV+1.2,CV+3.4,1.0,3.6,mat='wall')  # SE bay
    s.roof_hip(U1-0.1,U1+0.85,CV+1.05,CV+3.55,3.6,4.35,0.7,over=0.12)  # copper bay roof (roof mat)
    sash(s,U1+0.7,CV+2.3,1.4,1.6,3.3,face='E'); sash(s,U1,CV-2.6,0.85,1.6,3.5,face='E')
    for dv in (-2.8,0.2,2.6): sash(s,U1,CV+dv,0.85,4.7,6.7,face='E')
    for du in (-3.6,3.6): sash(s,CU+du,V1,0.85,4.7,6.7)  # rear 2nd-story pair
    for du in (-2.4,2.4): sash(s,CU+du,V1+2.8,0.85,1.6,3.3)  # rear projection windows
    return s
def features(s):
    for z,top in ((1.0,3.55),(3.75,6.95)):  # two-tier front porch/balcony, SW facade
     s.box(U0-0.2,U1+0.2,V0-1.9,V0,z-0.18,z,mat='trim')
     s.box(U0-0.35,U1+0.35,V0-2.05,V0+0.15,top,top+0.22,mat='roof')
     for du in (-4.9,-2.45,0,2.45,4.9): s.column(CU+du,V0-1.65,z,top,r=0.13,mat='trim')
     s.rail(((U0-0.1,V0-1.8),(U1+0.1,V0-1.8)),z+0.02,z+0.88,n=31)  # porch/balcony balustrade
     s.rail(((U0-0.1,V0-1.8),(U0-0.1,V0)),z+0.02,z+0.88,n=6); s.rail(((U1+0.1,V0-1.8),(U1+0.1,V0)),z+0.02,z+0.88,n=6)
    s.roof_gable(CU-1.3,CU+1.3,V0-2.05,V0+0.15,7.17,7.95,axis='v',over=0.1)  # porch pediment
    s.chimney(U0+0.1,CV-1.7,6.0,11.0,w=0.85,mat='wall')  # NW chimney above peak
    s.dormer(CU,V0+0.9,'S',8.3,w=1.7,h=1.3,depth=1.5)
    s.dormer(CU,V1-0.9,'N',8.3,w=1.7,h=1.3,depth=1.5)
    s.dormer(U0+0.9,CV,'W',8.3,w=1.7,h=1.3,depth=1.5)
    s.dormer(U1-0.9,CV,'E',8.3,w=1.7,h=1.3,depth=1.5)
    for u in (U0,U1):
     for v in (V0,V1): s.box(u-0.2,u+0.2,v-0.2,v+0.2,1.0,EAVE,mat='trim')  # terra-cotta corner quoins
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination/evidence dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
