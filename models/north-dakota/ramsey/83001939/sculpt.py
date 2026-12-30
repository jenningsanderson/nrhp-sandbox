#!/usr/bin/env python3
"""St. Mary's Academy (83001939), E. 7th St., Devils Lake.
Evidence read/viewed 2026-12-30: St Marys Academy massive 3-story I-shaped Neo-Classical, raised granite boulder/cut granite foundation, buff brick light mottled Hebron trim quoins relieving arches stringcourse, pink Kettle River sandstone keystones/sills, regular 1/1 windows flat jack arches, hipped central roof merging gabled south/hipped north wing roofs, end bays hipped, round gable windows zinc wreaths, surviving dormers/chimney, 2-story front portico clusters of three Ionic colossal columns, cross on cornice. Section 7 read; Photos PDF fetched.
Match: certain: named Saint Marys Academy footprint dist 1.9m score 60.4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='83001939'; NAME="St. Mary's Academy"; GERS='c73adde1-571a-4fb3-b7c4-24f6ea0b2efb'
ANG=-19.8; EAVE=11.5; TOTAL=15.0
WALL=[0.76, 0.62, 0.44, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.84, 0.74, 0.66, 1]; TEXTURE='brick'
ANCHOR=(-98.8479019375,48.115244125000004)
FOOTPRINTS=[
 {"gersId": 'c73adde1-571a-4fb3-b7c4-24f6ea0b2efb', "version": 2, "outline": [[-98.8478216, 48.1153106], [-98.8478505, 48.1152765], [-98.8479923, 48.1153302], [-98.8479777, 48.1153473], [-98.8480899, 48.1153898], [-98.8482181, 48.1152388], [-98.8481059, 48.1151964], [-98.8480897, 48.1152155], [-98.847873, 48.1151335], [-98.8478893, 48.1151144], [-98.8477815, 48.1150736], [-98.8476533, 48.1152245], [-98.8477611, 48.1152653], [-98.8477756, 48.1152482], [-98.8477902, 48.1152537], [-98.8477613, 48.1152877], [-98.8478216, 48.1153106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000ea3587b542b658c0eaf06b7fc20e48406d59be2e43b658c0a9bf5e61c10e4840a1f07e8145b658c0de9ed623c30e4840304f424445b658c0499748b3c30e48405924dc1a47b658c060a5cc17c50e484004d8913449b658c07a9d1e25c00e4840db02f85d47b658c0f84e71c1be0e4840c464051a47b658c0033faa61bf0e4840558a1d8d43b658c04696ccb1bc0e484037887bd143b658c03ba69311bc0e4840d829560d42b658c0065152bbba0e48402d76a0f33fb658c0569929adbf0e48408bd4c5b741b658c08bee6a03c10e4840321697f441b658c021f6f873c00e4840a3b7d33142b658c01a1f1ca2c00e484020949cb841b658c0c79052bfc10e4840ea3587b542b658c0eaf06b7fc20e4840',-98.8479019375,48.115244125000004)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.14),X(0.86),Y(0.06),Y(0.94),0,11.5)
    s.roof_hip(X(0.14),X(0.86),Y(0.06),Y(0.94),11.5,15.0,3.2)
    s.walls(X(0.02),X(0.98),Y(0.02),Y(0.2),0,11.5)
    s.roof_gable(X(0.02),X(0.98),Y(0.02),Y(0.2),11.5,14.2,axis="u")
    s.box(X(0.32),X(0.6799999999999999),Y(0.0),Y(0.06),0,0.7,mat="accent")
    s.box(X(0.32),X(0.6799999999999999),Y(0.0),Y(0.08),10.8,11.350000000000001,mat="trim")

def identity(s):
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.071,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.214,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.357,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.643,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.786,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.929,1.1,1.4,3.8,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.100,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.100,1.1,1.4,3.8,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.300,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.300,1.1,1.4,3.8,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.500,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.500,1.1,1.4,3.8,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.700,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.700,1.1,1.4,3.8,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.900,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.900,1.1,1.4,3.8,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.071,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.214,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.357,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.500,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.643,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.786,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.929,1.1,5.0,7.4,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.100,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.100,1.1,5.0,7.4,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.300,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.300,1.1,5.0,7.4,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.500,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.500,1.1,5.0,7.4,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.700,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.700,1.1,5.0,7.4,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.900,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.900,1.1,5.0,7.4,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.071,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.214,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.357,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.500,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.643,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.786,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.929,1.1,8.6,11.0,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.100,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.100,1.1,8.6,11.0,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.300,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.300,1.1,8.6,11.0,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.500,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.500,1.1,8.6,11.0,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.700,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.700,1.1,8.6,11.0,"rect")
    s.win(((X(0.86),Y(0.06)),(X(0.86),Y(0.94))),0.900,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.900,1.1,8.6,11.0,"rect")
    s.win(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.5,1.9,0.15,3.6,"door")

def finish(s):
    s.column(X(0.350),Y(0.02),0.7,10.8,0.2)
    s.column(X(0.410),Y(0.02),0.7,10.8,0.2)
    s.column(X(0.470),Y(0.02),0.7,10.8,0.2)
    s.column(X(0.530),Y(0.02),0.7,10.8,0.2)
    s.column(X(0.590),Y(0.02),0.7,10.8,0.2)
    s.column(X(0.650),Y(0.02),0.7,10.8,0.2)
    s.roof_gable(X(0.32),X(0.6799999999999999),Y(0.0),Y(0.08),11.350000000000001,12.5,axis="v",over=0.18)
    s.dormer(X(0.5),Y(0.1),"S",11.1,w=1.7,h=1.7,depth=1.7)
    s.chimney(X(0.85),Y(0.15),13.2,15.4,0.85)
    s.box(X(0.5)-0.09,X(0.5)+0.09,Y(0.04)-0.09,Y(0.04)+0.09,12.2,13.7,mat="trim")
    s.box(X(0.5)-0.5,X(0.5)+0.5,Y(0.04)-0.09,Y(0.04)+0.09,13.149999999999999,13.329999999999998,mat="trim")
    s.steps(((X(0.14),Y(0.06)),(X(0.86),Y(0.06))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# portico entablature/pediment emphasis, quoins, stringcourses, round gable windows, cross
    s.box(X(0.30),X(0.70),Y(0.0)-0.30,Y(0.08),10.75,11.35,mat="trim")
    s.roof_gable(X(0.30),X(0.70),Y(0.0)-0.2,Y(0.10),11.35,12.9,axis="v",over=0.2)
    for fx,fy in ((0.02,0.02),(0.98,0.02),(0.14,0.94),(0.86,0.94)):
        for i in range(8):
            s.box(X(fx)-0.32,X(fx)+0.32,Y(fy)-0.32,Y(fy)+0.32,0.5+i*1.38,1.12+i*1.38,mat="trim")
    for h in (4.05,7.55,11.15):
        s.band(X(0.14),X(0.86),Y(0.06),Y(0.94),h,h+0.32,mat="trim",off=0.07)
    for f in (0.14,0.86):
        s.win(((X(0.02),Y(0.02)),(X(0.98),Y(0.02))),f,1.25,11.9,13.1,"disc")
    s.box(X(0.5)-0.11,X(0.5)+0.11,Y(0.0)-0.11,Y(0.0)+0.11,12.9,14.7,mat="trim")
    s.box(X(0.5)-0.58,X(0.5)+0.58,Y(0.0)-0.11,Y(0.0)+0.11,14.05,14.27,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.5m, total 15.0m from Section 7/photo proportions; Overture height 7.57940673828125.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
