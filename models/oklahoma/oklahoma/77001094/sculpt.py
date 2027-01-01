#!/usr/bin/env python3
"""Arcadia Round Barn (77001094), U.S. 66, Arcadia.
Evidence: 1898 Arcadia Round Barn, 60ft diameter 43ft high, red Permian rock foundation, burr-oak timbering, wood siding/shingles (later green asphalt), small square windows. Photo viewed: round two-story barn, domed/conical roof, loft door.
MATCH: chosen GERS 72e90ef5-17d4-4306-84c7-19a8a648ec40 v1, score 49.4, dist 15.6m, area 280m2, sources ['OpenStreetMap'], evidence ['dist 15.6m', "name-sim 1.00 'Arcadia Round Barn'"], margin 40.8 over next candidate. identity_held: score 49.4 name-sim 1.00 'Arcadia Round Barn' 15.6m. Awaiting judge.
Frame: u axis -14.6deg from east, model 19.0x18.8m centred (-0.1,-0.2) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77001094"; NAME='Arcadia Round Barn'; GERS="72e90ef5-17d4-4306-84c7-19a8a648ec40"
ANG=-14.59; EAVE=6.8; TOTAL=13.1; W=19.04; D=18.77; CU=-0.09; CV=-0.20
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.48, 0.36, 1]; ROOF=[0.3, 0.32, 0.3, 1]; ACCENT=[0.45, 0.34, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-97.32598058,35.66235483)
FOOTPRINTS=[{'gersId': '72e90ef5-17d4-4306-84c7-19a8a648ec40', 'version': 1, 'outline': [[-97.3260857, 35.6623697], [-97.3260869, 35.6623425], [-97.3260776, 35.6623164], [-97.3260588, 35.662294], [-97.3260394, 35.662281], [-97.3260247, 35.6622746], [-97.3259923, 35.6622677], [-97.325959, 35.6622694], [-97.3259353, 35.6622763], [-97.3259209, 35.6622833], [-97.3258972, 35.6623023], [-97.3258819, 35.6623265], [-97.325877, 35.6623465], [-97.3258798, 35.6623736], [-97.3258887, 35.6623927], [-97.3259029, 35.6624095], [-97.3259149, 35.662419], [-97.3259437, 35.6624328], [-97.3259763, 35.6624386], [-97.3259931, 35.6624383], [-97.3260176, 35.6624338], [-97.3260469, 35.6624208], [-97.3260593, 35.6624116], [-97.3260741, 35.6623951], [-97.3260857, 35.6623697]]}]
OUTLINE_UV=[[-9.61, -0.8], [-8.96, -3.74], [-7.42, -6.32], [-5.15, -8.29], [-3.09, -9.24], [-1.63, -9.59], [1.4, -9.59], [4.27, -8.65], [6.15, -7.37], [7.22, -6.29], [8.76, -3.72], [9.43, -0.78], [9.3, 1.47], [8.3, 4.3], [6.99, 6.14], [5.28, 7.62], [3.96, 8.36], [1.06, 9.18], [-1.96, 9.06], [-3.42, 8.64], [-5.44, 7.6], [-7.64, 5.55], [-8.47, 4.28], [-9.31, 2.18]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000005e4c8e96de5458c040aec387c8d44140dcc9969bde5458c01d2098a3c7d4414053fd9474de5458c05fcda6c8c6d44140aca4ba25de5458c0242bbf0cc6d44140470d5cd4dd5458c08fe1b19fc5d441400c0cb496dd5458c05afc016ac5d44140dccfce0edd5458c03c592030c5d441408f352383dc5458c01e12633ec5d441402a87bb1fdc5458c03cb54478c5d441404ea555e3db5458c0ee17fdb2c5d44140e9f6ed7fdb5458c065485f52c6d44140efb6c13fdb5458c01763601dc7d441403161342bdb5458c05e0f26c5c7d4414054dbf236db5458c0eddd7aa8c8d44140b328475cdb5458c0f8cdb348c9d44140fb4ad697db5458c0a587a1d5c9d44140dd312bcadb5458c0e09f5225cad4414095f5f642dc5458c01be61599cad4414059f1b2cbdc5458c0d44dbdc9cad4414030ce2912dd5458c0150f39c7cad44140e87aec78dd5458c0ec6179a1cad44140941dd1f3dd5458c057186c34cad44140a083d327de5458c0da3e3fe7c9d44140a6e4e665de5458c0ecc3d55cc9d441405e4c8e96de5458c040aec387c8d44140",-97.32598058,35.66235483)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.cyl(CU,CV,9.15,0,EAVE,mat='wall',seg=24)
    s.cone(CU,CV,9.7,EAVE,TOTAL,mat='roof',seg=24)
    # STAGE2
    for i in range(10):
     import math as _m; a=i/10*6.283; u=CU+9.15*_m.cos(a); v=CV+9.15*_m.sin(a)
     s.win(((u-0.4,v),(u+0.4,v)),0.5,0.75,3.2,4.4); s.win(((u-0.4,v),(u+0.4,v)),0.5,0.75,5.4,6.3)
    s.win(((CU-1.4,CV-9.15),(CU+1.4,CV-9.15)),0.5,2.8,0.1,3.6,'door')
    s.win(((CU-1.0,CV-8.2),(CU+1.0,CV-8.2)),0.5,1.9,4.2,6.4,'door')
    # STAGE3
    s.cyl(CU,CV,9.3,0,0.9,mat='accent',seg=24); s.cyl(CU,CV,1.1,12.2,13.6,mat='trim',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
