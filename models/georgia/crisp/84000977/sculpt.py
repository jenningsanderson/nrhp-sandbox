#!/usr/bin/env python3
"""US Post Office--Cordele (84000977), 102-104 6th St., Cordele.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. US Post Office, Cordele (1912/13): two-story limestone Beaux-Arts, symmetrical facades, coupled Ionic pilasters on Eleventh Street facade, stone dentil cornice/plain frieze/decorative stone parapet, main-story Palladian-arch windows (1/1 double-hung with radial fanlight), second-story wood casements, metal front roof not visible from street, 1966 white-brick rear addition. Photo 1 (view from 6th Street, 7 bays) viewed.
MATCH: Score 90.0 point-in-footprint, dist 0.0m, area 865.9m2 vs documented first floor 8,511sf=791m2; margin 62.3. Identity confident.
Frame: u width 31.8m at 180.4deg, v depth 27.3m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000977"; NAME="US Post Office--Cordele"; GERS="d9583590-37c9-49fa-98bf-1d97be3b1958"
ANG=180.4; EAVE=8.5; TOTAL=9.7; W=31.8; D=27.3
WALL=[0.74, 0.68, 0.56, 1]; ROOF=[0.4, 0.4, 0.4, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-83.78144925,31.96882325)
FOOTPRINTS=[{'gersId': 'd9583590-37c9-49fa-98bf-1d97be3b1958', 'version': 2, 'outline': [[-83.781617, 31.968699], [-83.78128, 31.968701], [-83.781282, 31.968947], [-83.781618, 31.968946], [-83.781617, 31.968699]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d93f4f0306f254c0fcaa5ca8fcf73f403541d47d00f254c03d9aeac9fcf73f4006bd378600f254c0ac8e1ce90cf83f40c1fd800706f254c00b9755d80cf83f40d93f4f0306f254c0fcaa5ca8fcf73f40",-83.78144925,31.96882325)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-15,13),(15,13)); Bk=((15,-4),(-15,-4)); Lf=((-15,-4),(-15,13)); Rt=((15,13),(15,-4))
def build():
    # stage-5: real coupled pilasters (fix box order), dentil brackets, solid parapet, calmer roof, larger Palladian arches
    s=UVSculptor(PTS,T,_th)
    s.walls(-15,15,-4,13,0,EAVE)
    s.box(-13.8,13.8,-2.8,11.8,8.5,8.72,mat='roof')
    s.box(-11,11,-1,9,8.72,8.95,mat='roof')
    s.walls(-12,12,-13,-4,0,5.4); s.box(-12,12,-13,-4,5.4,5.65,mat='roof')
    for t in (0.08,0.22,0.36,0.64,0.78,0.92):
        s.win(F,t,1.8,1.2,4.8,'arch'); s.win(F,t,1.35,5.6,7.8)
    s.win(F,0.5,2.0,0.4,4.4,'door'); s.win(F,0.5,1.35,5.6,7.8)
    for seg in (Lf,Rt):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.6,1.2,4.8,'arch'); s.win(seg,t,1.25,5.6,7.8)
    for u in (-13.2,-9,-4.8,4.8,9,13.2):
        for d in (-0.48,0.48):
            s.box(u+d-0.21,u+d+0.21,12.9,13.38,0.4,8.05,mat='trim')
            s.box(u+d-0.3,u+d+0.3,12.88,13.42,7.75,8.15,mat='trim')
    s.brackets(((-15,13.25),(15,13.25)),8.45,n=31)
    s.brackets(((-15.25,-4),(-15.25,13)),8.45,n=17); s.brackets(((15.25,13),(15.25,-4)),8.45,n=17)
    s.band(-15,15,-4,13,8.15,8.55,mat='trim',off=0.16)
    s.box(-15,15,12.8,13.3,8.55,9.3,mat='trim'); s.box(-15.25,-14.75,-4,13,8.55,9.3,mat='trim'); s.box(14.75,15.25,-4,13,8.55,9.3,mat='trim')
    s.rail(((-15,13.05),(15,13.05)),9.3,9.7,n=29)
    s.band(-15,15,-4,13,4.95,5.3,mat='trim',off=0.12); s.band(-15,15,-4,13,1.0,1.25,mat='trim',off=0.1)
    s.steps(F,0.5,w=3.8,top=0.5,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 9.7m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
