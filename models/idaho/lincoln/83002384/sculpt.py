#!/usr/bin/env python3
"""Paul, Denton J., Water Tank (83002384), E of Dietrich, Dietrich, Idaho.
Evidence: Section 7: "round water tank is about twelve feet tall and twelve feet in diameter. The plank top has been covered with concrete... Centered on the top of the tank is a roughly star-shaped concrete stand about one foot tall. On it is a block ball shaped of very dark lava about eight inches in diameter." Photo shows squat round rubble tank, flat top, small dark ball on pedestal.
MATCH: Nearest candidate 3.5m from NRHP point but outline is a 5.2x14.2m rectangle (73.8m2), not the documented 3.66m-diameter round tank (10.5m2): ML footprint evidently merges tank with adjacent shed/yard structure. Documented cylinder inset at anchor; identity plausible by proximity, shape not trusted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 3.66x3.66m at anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash only, dark glazing accent."""
import math, sys
from pathlib import Path
REF="83002384"; NAME='Paul, Denton J., Water Tank'; GERS="214510ce-6580-481b-bd8f-49731dd45f0d"
ANG=0; EAVE=3.66; TOTAL=4.15; W=3.66; D=3.66; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.58, 0.50, 1]; ROOF=[0.66, 0.64, 0.60, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.241883, 42.908619)
FOOTPRINTS=[{'gersId': '214510ce-6580-481b-bd8f-49731dd45f0d', 'version': 4, 'outline': [[-114.241915, 42.908555], [-114.241851, 42.908555], [-114.241851, 42.908683], [-114.241915, 42.908683], [-114.241915, 42.908555]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005c5a0d897b8f5cc003cfbd874b74454050e09d7c7a8f5cc003cfbd874b74454050e09d7c7a8f5cc031b77bb94f7445405c5a0d897b8f5cc031b77bb94f7445405c5a0d897b8f5cc003cfbd874b744540",-114.241883,42.908619)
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
    s.cyl(0,0,1.83,0,EAVE,mat='wall',seg=24)
    s.cyl(0,0,1.90,EAVE,EAVE+0.16,mat='roof',seg=24)  # concrete-covered plank top
    for h in (0.9,1.8,2.7): s.cyl(0,0,1.845,h,h+0.06,mat='trim',seg=24)  # rubble coursing lines
    return s
def openings(s):
    return s  # no openings documented or visible
def features(s):
    s.box(-0.34,0.34,-0.13,0.13,EAVE+0.16,EAVE+0.42,mat='trim')  # star-plan concrete stand, crossed arms
    s.box(-0.13,0.13,-0.34,0.34,EAVE+0.16,EAVE+0.42,mat='trim')
    s.cyl(0,0,0.11,EAVE+0.42,TOTAL,mat='accent',seg=12)  # dark lava ball approx.
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.66m/total 4.15m from nomination/evidence dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
