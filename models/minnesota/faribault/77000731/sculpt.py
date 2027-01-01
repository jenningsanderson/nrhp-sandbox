#!/usr/bin/env python3
"""Faribault County Courthouse (77000731), 415 N. Main, Blue Earth.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1891-92 Richardsonian Romanesque, 3 storeys on high Kasota-stone basement, red brick+rusticated stone, 6-storey corner tower with gabled roof, semicircular bays/secondary towers, central 3-storey gabled entry bay with twin Syrian arches on granite column, 2nd-level 3-bay loggia, 4 lunettes, red tile roof, cupola removed 1960, rear brick addition via 1-storey link. Photo rear view viewed.
MATCH: score 90 point-in-footprint, area 662m2 incl rear addition; main block modelled forward, lower rear addition behind. GERS 1e0f7f58-d7d0-43fe-b24e-60db44bea475 score 90.0 dist 0.0m area 662m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=35.1m at 0deg, v=24.4m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000731"; NAME='Faribault County Courthouse'; GERS="1e0f7f58-d7d0-43fe-b24e-60db44bea475"
ANG=0; EAVE=11.5; TOTAL=15.5; W=35.05; D=24.44
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.55, 0.25, 0.2, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-94.10307780,43.64242027)
FOOTPRINTS=[{'gersId': '1e0f7f58-d7d0-43fe-b24e-60db44bea475', 'version': 2, 'outline': [[-94.103184, 43.6424766], [-94.1032483, 43.642477], [-94.1032671, 43.6424632], [-94.1032596, 43.6423188], [-94.1032793, 43.6423095], [-94.1032816, 43.6422924], [-94.1032536, 43.6422796], [-94.1032241, 43.6422866], [-94.1028695, 43.6422943], [-94.1028742, 43.6424077], [-94.1028465, 43.6424277], [-94.10287, 43.6424448], [-94.1028869, 43.6424442], [-94.1028901, 43.6424889], [-94.1029124, 43.6425004], [-94.1029346, 43.6424896], [-94.1029339, 43.6424724], [-94.1031376, 43.6424683], [-94.1031385, 43.6424916], [-94.1031582, 43.6425007], [-94.1031838, 43.6424914], [-94.103184, 43.6424766]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000001c5e10919a8657c0ffb858ac3cd2454087f7c19e9b8657c052b7b3af3cd245402d509ced9b8657c01771f03b3cd24540e03f27ce9b8657c090cd9f8037d24540a4f6c7209c8657c07f349c3237d24540d4916d2a9c8657c0143c2aa336d245406fccfcb49b8657c0a971ca3736d245402e6a41399b8657c05bd4827236d245406090f469958657c020741ab336d245408a26ab7d958657c06b195f6a3ad2454084807c09958657c0b2c524123bd24540546f0d6c958657c01dbe96a13bd24540f5abefb2958657c0a0408e9c3bd2454042a55bc0958657c081c586133dd245409516e41d968657c05ed5fe733dd245401e28017b968657c0930266193dd2454095891178968657c0944a1d893cd245403abf72ce998657c0bd9bb8663cd24540581d39d2998657c034fa2c2a3dd245401cd4d9249a8657c01c1483763dd24540879e39909a8657c00a7b7f283dd245401c5e10919a8657c0ffb858ac3cd24540",-94.10307780,43.64242027)
T,_th=uv_transform(ANG)
A=-16.42; B=18.63; C=-15.55; E=8.89; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+9,E,0,EAVE); s.roof_hip(A,B,C+9,E,EAVE,TOTAL-1.5,6); s.walls(A+3,B-3,C,C+9,0,7.5); s.roof_hip(A+3,B-3,C,C+9,7.5,9.5,5); s.box(B-6.2,B-0.2,E-6.2,E-0.2,0,17.5,mat='wall'); s.roof_gable(B-6.4,B,E-6.4,E,17.5,20.5,axis='v',over=0.2); s.cyl(A+2.5,E-2.5,2.2,0,13,mat='wall'); s.cone(A+2.5,E-2.5,2.5,13,15.5)
    # Stage 2: openings/features
    [s.win(F,t,1.1,2.0,4.6,'arch') for t in (0.12,0.25,0.75,0.88)]; [s.win(F,t,1.1,5.6,8.4,'arch') for t in (0.12,0.25,0.38,0.62,0.75,0.88)]; [s.win(F,t,1.0,9.2,11.0,'arch') for t in (0.15,0.3,0.7,0.85)]; s.win(F,0.44,1.6,0.3,4.2,'arch'); s.win(F,0.56,1.6,0.3,4.2,'arch'); [s.win(F,t,1.2,5.4,8.2,'arch') for t in (0.42,0.5,0.58)]; [s.win(F,t,0.8,9.6,10.6,'disc') for t in (0.42,0.47,0.53,0.58)]; [s.win(Lf,t,1.0,2.0,4.6,'arch') or s.win(Lf,t,1.0,5.6,8.4,'arch') for t in (0.55,0.7,0.85)]; [s.win(Rt,t,1.0,2.0,4.6,'arch') or s.win(Rt,t,1.0,5.6,8.4,'arch') for t in (0.15,0.3,0.45)]; s.win(F,0.92,1.0,13.5,16.5,'arch'); s.win(F,0.92,1.0,9.5,12.0,'arch')
    # Stage 3: materials/refinement
    s.band(A,B,C+9,E,0,2.2,mat='trim',off=0.08); s.band(A,B,C+9,E,11.1,11.5,mat='trim',off=0.1); s.column((A+B)/2,E+0.15,0.3,4.2,0.22,mat='trim'); s.box((A+B)/2-2.6,(A+B)/2+2.6,E,E+0.7,5.2,5.45,mat='trim'); s.rail((((A+B)/2-2.6,E+0.65),((A+B)/2+2.6,E+0.65)),5.45,6.3,n=11); s.steps(F,0.5,w=4.5,top=0.5,n=3); s.chimney(A+6,C+14,12,15,0.9); s.chimney(B-8,C+13,12,15,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 15.5m from nomination form + photo proportion; Overture height 8.047442436218262 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
