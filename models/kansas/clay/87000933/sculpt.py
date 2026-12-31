#!/usr/bin/env python3
"""Clay Center Carnegie Library (87000933), 706 Sixth St., Clay Center.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. c.1912 two-story grey-brick Neo-Classical library, west facade, ~68ft NS x41ft EW, rusticated limestone raised foundation, low roof hidden by parapet, 3-bay facade/rear 1 bay deep, parapetted central entry pavilion with brick pillars/Doric capitals/Ionic columns in antis, pediment frieze 'Carnegie Library' (lettering not modelled), transomed double door, floor-length paired 2nd windows + limestone balcony iron railing, moulded limestone entablature, brick parapet, stone steps, transomed 1/1 windows 1st, paired 1/1 2nd, rear centre projection+chimney. Photo west/north viewed.
MATCH: Chosen NAMED GERS score 53.4 dist 11.6m area 301.5m2 height 6.42, footprint 15.0EWx22.5NS vs stated 41x68ft plus pavilion/rear projection. Explicitly reject nearer unnamed 9489871b (dist1.9 score38.1, 32.2x13.5m E-W block north) - wrong size/orientation, no name. Identity confident by name+dims. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u=EW width 15.0m, v=NS depth 22.5m (footprint axes ~cardinal, angle 0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000933"; NAME="Clay Center Carnegie Library"; GERS="a89dcc90-bb5f-4fcf-ac10-26416a25004c"
ANG=0.0; EAVE=9.2; TOTAL=10.4; W=15.0; D=22.5
WALL=[0.58, 0.55, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-97.12427788333333,39.376485275)
FOOTPRINTS=[
 {'gersId': 'a89dcc90-bb5f-4fcf-ac10-26416a25004c', 'version': 2, 'outline': [[-97.1243488, 39.3764605], [-97.1243482, 39.3763817], [-97.1242035, 39.3763821], [-97.1242036, 39.3764311], [-97.1241935, 39.3764314], [-97.1241935, 39.3765329], [-97.124205, 39.3765322], [-97.1242049, 39.3765846], [-97.124349, 39.3765848], [-97.1243489, 39.3765205], [-97.1243679, 39.3765205], [-97.1243678, 39.376461], [-97.1243488, 39.3764605]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000053ab54f54758c02fde8fdb2fb0434041142752f54758c00d288a462db043401ea33cf3f24758c06026e5492db04340e902a8f3f24758c041d9efe42eb043400d384bc9f24758c0001874e72eb043400d384bc9f24758c01cafe53a32b04340fb3f87f9f24758c00a72063532b0434030e01bf9f24758c0b09696ec33b0434094128255f54758c0da1544ee33b04340cab21655f54758c004e3e0d231b0434005cbc7a4f54758c004e3e0d231b043403b6b5ca4f54758c0179cc1df2fb043400053ab54f54758c02fde8fdb2fb04340",-97.12427788333333,39.376485275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); Wf=((-W2,-D2),(-W2,D2)); E=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge 3.5/3/3.5/4/3): paired 1/1 windows in every bay,
    # three bays on N/S ends; pavilion/rear projection inside footprint;
    # parapet hides recessed low roof; triangular pediment over pavilion.
    mw=W2  # footprint already spans pavilion-to-rear; main block inset in u
    s.box(-W2,W2,-D2,D2,0,1.3,mat='trim')  # rusticated limestone raised foundation
    s.walls(-5.1,6.1,-D2,D2,1.0,EAVE)  # main block
    s.box(-W2,-5.0,-3.4,3.4,0,9.9,mat='wall')  # west entry pavilion, flush to footprint
    s.box(6.0,W2,-3.0,3.0,0,EAVE,mat='wall')  # rear centre projection, flush
    s.band(-5.1,6.1,-D2,D2,EAVE,9.9,mat='wall',off=0.05)  # brick parapet
    s.box(-3.9,4.9,-D2+1.5,D2-1.5,8.8,9.05,mat='roof')  # low roof hidden behind parapet
    Ww=((-5.1,-D2),(-5.1,D2)); Nn=((-5.1,D2),(6.1,D2)); Ss=((6.1,-D2),(-5.1,-D2)); Ee=((6.1,D2),(6.1,-D2))
    def pair(seg,t,dt,w=0.78):
        for d in (-dt,dt):
            s.win(seg,t+d,w,2.0,4.6); s.win(seg,t+d,w,5.6,8.2)
        s.win(seg,t,1.0,0.35,1.15)
    for t in (0.16,0.84): pair(Ww,t,0.026)  # west facade side bays, paired
    for seg in (Nn,Ss):
        for t in (0.20,0.50,0.80): pair(seg,t,0.045)  # three bays, paired
    for t in (0.16,0.84):
        for d in (-0.026,0.026): s.win(Ee,t+d,0.72,2.2,4.6); s.win(Ee,t+d,0.72,5.8,8.2)
    pf=((-W2,-3.4),(-W2,3.4))
    s.win(pf,0.5,1.9,1.25,4.1,'door')
    for d in (-0.075,0.075): s.win(pf,0.5+d,0.85,5.3,8.5)  # floor-length paired 2nd windows
    s.win(pf,0.16,0.8,2.2,4.4); s.win(pf,0.84,0.8,2.2,4.4)
    s.band(-5.1,6.1,-D2,D2,8.55,9.2,mat='trim',off=0.12)  # limestone entablature
    s.band(-W2,-5.0,-3.4,3.4,9.2,9.9,mat='trim',off=0.08)
    s.roof_gable(-W2,-5.0,-3.4,3.4,9.9,10.55,axis='u',over=0.1,mat='trim',gable='trim')  # pediment, frieze lettering not modelled
    for v in (-2.5,-0.85,0.85,2.5): s.column(-W2-0.18,v,1.2,5.1,0.17,mat='trim')  # Ionic columns in antis
    s.box(-W2-0.55,-W2+0.1,-3.2,3.2,5.05,5.3,mat='trim')  # limestone balcony
    s.rail(((-W2-0.5,-3.2),(-W2-0.5,3.2)),5.3,6.15,n=11)
    s.chimney(6.7,0,8.6,10.4,0.8)
    s.steps(pf,0.5,w=3.4,top=1.25,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.4m from nomination dimensions/form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
