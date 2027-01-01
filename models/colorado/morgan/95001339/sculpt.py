#!/usr/bin/env python3
"""Fort Morgan City Hall (95001339), 110 Main St., Fort Morgan.
Evidence (text+photos): Rectangular approx 43x108ft 2-story+basement red brick City Hall flat roof parapet, cut-stone foundation, pilasters 3-bay facade, recessed entry porch 7 stone steps, paired tall sash, 2nd half-round arches keystones. Photo1 viewed. Footprint merged w/ fire dept.
MATCH: candidate#0 score52.8 dist1.8m area3569m2 name=Fort Morgan Fire Department evidence=['dist 1.8m', "name-sim 0.58 'Fort Morgan Fire Department'"]; problem: merged city-hall/fire-dept footprint 3569m2; modelled City Hall text dims. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 32.9m at 153.1deg, v depth 13.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001339'; NAME='Fort Morgan City Hall'; GERS='199dc83d-af84-463c-803a-32ce2612591e'
ANG=153.1; EAVE=9.4; TOTAL=10.4; W=32.9; D=13.1
WALL=[0.55, 0.28, 0.21, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.80099296774193, 40.2478678516129)
FOOTPRINTS=[{"gersId":'199dc83d-af84-463c-803a-32ce2612591e',"version":1,"outline":[[-103.8010246, 40.2478518], [-103.8010202, 40.2483802], [-103.8012803, 40.2483721], [-103.8012803, 40.2480466], [-103.8013018, 40.2480404], [-103.8012992, 40.2479644], [-103.801314, 40.2479639], [-103.8013133, 40.247948], [-103.8013234, 40.2479478], [-103.8013237, 40.247901], [-103.8013123, 40.2479015], [-103.801313, 40.2478897], [-103.8011245, 40.2478907], [-103.8011232, 40.2477792], [-103.8013907, 40.2477797], [-103.8013901, 40.2476425], [-103.8009193, 40.2476384], [-103.8009202, 40.2476825], [-103.8008134, 40.2476804], [-103.8008094, 40.2475872], [-103.8003789, 40.247577], [-103.8003775, 40.2476886], [-103.800391, 40.2476875], [-103.8003869, 40.2480192], [-103.8005921, 40.2480192], [-103.8005894, 40.2476906], [-103.8007598, 40.2476937], [-103.8007591, 40.2479675], [-103.8009629, 40.2479685], [-103.8009629, 40.2478518], [-103.8010246, 40.2478518]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001f000000a812affc43f359c09ba0979bb91f4440dd9b3aea43f359c0aafc21ecca1f444076db2a2d48f359c0925e2fa8ca1f444076db2a2d48f359c02771b1fdbf1f4440764e588748f359c01b0bafc9bf1f4440e793707c48f359c04049264cbd1f4440edf483ba48f359c0588bf447bd1f4440645694b748f359c0e78d93c2bc1f44404021f1e148f359c0bd0ee6c0bc1f44409f4033e348f359c0a6d24f38bb1f44407c9862b348f359c08e90813cbb1f4440043752b648f359c0f44185d9ba1f44408fe1b19f45f359c0c4bde8e1ba1f444048043e9a45f359c08450943ab71f444063f437fc49f359c06d0ec63eb71f4440a5b5b3f949f359c0c24cdbbfb21f44400e0f064342f359c0ec9d769db21f44402b6dcc4642f359c051a5660fb41f4440b5ccd88640f359c01beec8fdb31f444015d5117640f359c04074f7efb01f444024fa6b6839f359c0f31e679ab01f444012bd8c6239f359c0c74b9242b41f4440d1402c9b39f359c062105839b41f444066e9f98939f359c0da63d817bf1f4440e7bba5e63cf359c0da63d817bf1f44408ea152db3cf359c068435953b41f4440e53c08a63ff359c06e765a6db41f44405c9e18a33ff359c0467c2766bd1f4440cc33e5f942f359c016f88a6ebd1f4440cc33e5f942f359c09ba0979bb91f4440a812affc43f359c09ba0979bb91f4440',-103.80099296774193,40.2478678516129)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.63,'arch')
        s.win(Bk,t,1.05,0.9,3.63,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,3.63,'arch'); s.win(Rt,t,1.0,0.9,3.63,'arch')
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 1==0): s.win(F,t,1.35,5.3,8.03,'arch')
        s.win(Bk,t,1.05,5.3,8.03,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,5.3,8.03,'arch'); s.win(Rt,t,1.0,5.3,8.03,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.4,4.62,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(9.2,0,EAVE-0.4,TOTAL+0.9,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/total 10.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
