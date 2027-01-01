#!/usr/bin/env python3
"""Clayton High School--Auditorium (88001418), W. Pine St., Clayton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok2-4. 1936-37 Clayton High School Auditorium: single story T-shaped 98x98 ft, untooled/uncoursed native stone, flat roof with parapets capped with limestone blocks, recessed entryways, window placement by twos, Art Deco angular lines. Photos 150-A/150-B viewed.
MATCH: score 90.0 point-in-footprint, area 615.2 m2, margin 60.8 over 2925 m2 complex neighbour (rejected); T-shaped outline bbox 29.6x36.4 m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 29.6m at -179.8deg, v 36.3m, front facade at +v (inferred where noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001418"; NAME='Clayton High School--Auditorium'; GERS="096de8ab-d114-41a0-a99c-66d902cb0b2e"
ANG=-179.76; EAVE=4.8; TOTAL=5.9
U0=-14.81; U1=14.81; V0=-18.16; V1=18.16; CU=0.188; CV=-1.175
WALL=[0.48, 0.4, 0.33, 1]; ROOF=[0.8, 0.77, 0.7, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-95.35477589,34.58943065)
FOOTPRINTS=[{'gersId': '096de8ab-d114-41a0-a99c-66d902cb0b2e', 'version': 2, 'outline': [[-95.3546172, 34.5896061], [-95.3549404, 34.589605], [-95.3549401, 34.5895388], [-95.3548546, 34.5895391], [-95.3548535, 34.5893111], [-95.3548064, 34.5893112], [-95.3548062, 34.5892769], [-95.3547472, 34.5892771], [-95.3547473, 34.5893114], [-95.3546899, 34.5893116], [-95.354691, 34.5895396], [-95.3546169, 34.5895399], [-95.3546172, 34.5896061]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005826570cb2d657c0d4827236784b4140de81f057b7d657c06f47382d784b41407e62ae56b7d657c08edce401764b4140737511f0b5d657c04d1b6904764b4140c15774ebb5d657c0bcd5ce8b6e4b4140561ae725b5d657c05095a58c6e4b4140c15a1025b5d657c0e6e4ea6c6d4b41403f96992db4d657c00f64986e6d4b414009f6042eb4d657c07a14538e6e4b41402d2e443db3d657c0a49300906e4b4140e04be141b3d657c035d99a08764b4140f806150bb2d657c0f3171f0b764b41405826570cb2d657c0d4827236784b4140",-95.35477589,34.58943065)
T,_th=uv_transform(ANG)
_ca,_sa=math.cos(math.radians(-ANG)),math.sin(math.radians(-ANG))
UVPTS=[(x*_ca-y*_sa-CU,x*_sa+y*_ca-CV) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: coherent T-plan (bar+stem+entry nub), flat roof boxes (no concave fan), windows on real walls
    s.prism(UVPTS,0,EAVE,mat='wall')
    s.box(-14.81,14.81,-18.16,-10.84,EAVE,EAVE+0.3,mat='roof')
    s.box(-8.02,6.98,-10.84,14.37,EAVE,EAVE+0.3,mat='roof')
    s.box(-2.75,2.66,14.37,18.16,EAVE,EAVE+0.3,mat='roof')
    s.band(-14.81,14.81,-18.16,-10.84,EAVE-0.05,EAVE+0.32,mat='accent',off=0.1)
    s.band(-8.02,6.98,-10.84,14.37,EAVE-0.05,EAVE+0.32,mat='accent',off=0.1)
    s.box(-6.5,5.5,-9.0,12.5,EAVE+0.3,TOTAL-0.35,mat='wall')  # raised auditorium volume inside stem
    s.box(-6.7,5.7,-9.2,12.7,TOTAL-0.35,TOTAL-0.12,mat='roof')
    # paired windows on stem sides
    for v in (-6.0,-3.2,2.0,4.8,9.0,11.8):
        s.win(((6.98,v-0.6),(6.98,v+0.6)),0.5,1.05,1.5,3.9)
        s.win(((-8.02,v+0.6),(-8.02,v-0.6)),0.5,1.05,1.5,3.9)
    for u in (-11.5,-8.7,8.7,11.5): s.win(((u-0.6,-18.16),(u+0.6,-18.16)),0.5,1.05,1.5,3.9)
    for u in (-12.5,-10.5,9.5,12.5): s.win(((u-0.6,-10.84),(u+0.6,-10.84)),0.5,1.05,1.5,3.9)
    # recessed entry in nub, paired doors + deco panel
    s.win(((-2.75,18.16),(2.66,18.16)),0.5,1.9,0.15,3.25,'door')
    s.box(-1.6,1.55,18.16,18.3,3.45,4.35,mat='accent')
    s.steps(((-2.75,18.16),(2.66,18.16)),0.5,w=2.6,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.9m from nomination dims/photo proportion; Overture height 5.914432525634766 noted, not sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
