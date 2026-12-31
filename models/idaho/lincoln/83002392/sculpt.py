#!/usr/bin/env python3
"""Turner, John G., House (83002392), W of Richfield, Richfield, Idaho.
Evidence: Section 7: "one-story with a basement, and it measures approximately 25 by 33 feet. It has a hipped roof covered with red composition shingles... two red brick chimneys, one at each juncture of the roof ridges... inset porch, approximately eight by eight feet, on the left corner of the front exposure... pair of double-hung windows" on facade and left wall; rear bulkhead cellar door and door. Photo: stone cottage, hip roof, inset porch left, boarded paired facade window.
MATCH: Sole candidate, 46.1m from NRHP point, 171.7m2 vs documented 76.7m2 (25x33ft): about 2.2x, evidently merged with outbuilding/vegetation or wrong building. No nearer alternative exists in candidate set, so documented block is inset at anchor and match flagged unsure-match, anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 10.06x7.62m at anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash only, dark glazing accent."""
import math, sys
from pathlib import Path
REF="83002392"; NAME='Turner, John G., House'; GERS="d226566c-0b9a-4ef6-a0e6-fbf4268e183f"
ANG=0; EAVE=3.9; TOTAL=6.0; W=10.06; D=7.62; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.56, 0.52, 0.46, 1]; ROOF=[0.48, 0.22, 0.16, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.24030528750001, 43.005092787500004)
FOOTPRINTS=[{'gersId': 'd226566c-0b9a-4ef6-a0e6-fbf4268e183f', 'version': 4, 'outline': [[-114.2404086, 43.0050852], [-114.2403802, 43.0050042], [-114.2401914, 43.0050396], [-114.2402237, 43.0051316], [-114.2402665, 43.0051236], [-114.2402716, 43.0051383], [-114.2403547, 43.0051228], [-114.2403456, 43.005097], [-114.2404086, 43.0050852]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000056abc0da628f5cc0c9d8bfa1a6804540c866a263628f5cc0dcab45faa3804540f3f1bf4b5f8f5cc0ac973a23a580454058ce39d35f8f5cc08c16fb26a8804540c3f4bd86608f5cc00938dfe3a7804540160a229c608f5cc0803a2f5fa880454027fcadf8618f5cc0633b29dda780454033ef82d2618f5cc06327bc04a780454056abc0da628f5cc0c9d8bfa1a6804540",-114.24030528750001,43.005092787500004)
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
    s.box(U0,U1,V0,V1,0,0.9,mat='trim')  # basement/foundation
    s.walls(U0,U1,V0,V1,0.9,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.6,over=0.5)
    return s
def openings(s):
    # porch door modelled in inset recess (features)
    for du in (1.9,3.1): sash(s,CU+du,V0,0.85,1.5,3.1)  # paired facade windows
    for dv in (-0.7,0.7): sash(s,U0,CV+dv,0.85,1.5,3.1,face='W')  # paired left-wall windows
    door(s,U1-1.4,V1,0.9,0.9,3.0)  # rear door
    sash(s,U0+1.6,V1,0.9,1.6,2.9)  # rear window (bulkhead simplified)
    return s
def features(s):
    # inset corner porch, 8x8ft documented: shadowed recess cut into facade corner
    s.box(U0+0.05,U0+2.44,V0-0.16,V0+0.04,0.9,3.55,mat='accent')  # recess shadow
    s.box(U0,U0+2.55,V0-0.55,V0+0.1,0.72,0.92,mat='trim')  # porch floor
    door(s,U0+1.22,V0-0.18,0.95,0.92,3.05)  # door at back of inset
    sash(s,U0+2.05,V0-0.18,0.55,1.7,2.9)
    for u in (U0+0.28,U0+2.3): s.column(u,V0-0.42,0.92,3.5,r=0.15,mat='trim')  # porch columns at recess mouth
    s.box(U0-0.05,U0+2.6,V0-0.62,V0+0.12,3.5,3.72,mat='trim')  # porch entablature under main eave
    s.rail(((U0+0.3,V0-0.5),(U0+2.3,V0-0.5)),0.95,1.75,n=9)  # porch balustrade
    s.box(U0+0.55,U0+1.95,V0-1.05,V0-0.55,0,0.45,mat='trim')  # porch step
    for u in (CU-2.4,CU+2.4): s.chimney(u,CV,5.2,6.45,w=0.55,mat='roof')  # red brick chimneys at ridge junctures
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.0m from nomination/evidence dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
