#!/usr/bin/env python3
"""Denver and Rio Grande Western Railway Depot (85000331), 314 Rio Grande, Aztec.
Evidence read/viewed: NPS nomination Section 7 read; Photos PDF viewed (track side 3/4). D&RGW Depot 314 Rio Grande built 1915, concrete foundation, tongue-and-groove siding to continuous sill, shiplap above, large enclosed eaves above lintels, stickwork in gable, window bay, concrete passenger pad. Photo: long one-story hip/gable roof, projecting bay right, chimney, broad eaves.
MATCH: Score 36.9 (>=34), 177m2 ML footprint 3.1m from point, 18.0x9.6m long depot plan parallel to former track/Rio Grande. Anchor unverified.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along front facade at -21deg, v outward to front (+v = front);
model envelope 17.5x9.2m centred at offset (0.0,0.0) from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000331"; NAME='Denver and Rio Grande Western Railway Depot'; GERS="5a943929-b690-4c3c-ab32-da2027549d89"
ANG=-21; EAVE=3.7; TOTAL=5.6; W=17.5; D=9.2
OU=0.0; OV=0.0
WALL=[0.72, 0.68, 0.58, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.34, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-107.99015925,36.8239928)
FOOTPRINTS=[
 {'gersId': '5a943929-b690-4c3c-ab32-da2027549d89', 'version': 4, 'outline': [[-107.9902726, 36.8239814], [-107.9900844, 36.8239237], [-107.9900459, 36.8240042], [-107.9902341, 36.8240619]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fec753a060ff5ac093c1f63878694240e891f58a5dff5ac01df3f054766942407d827ae95cff5ac0216239f87869424093b8d8fe5fff5ac097303fdc7a694240fec753a060ff5ac093c1f63878694240",-107.99015925,36.8239928)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0=OU-W2; U1=OU+W2; V0=OV-D2; V1=OV+D2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2,over=0.7)
    s.box(U1-4.2,U1-1.2,V1,V1+0.9,0,3.4,mat='wall')
    s.roof_gable(U1-4.2,U1-1.2,V1,V1+0.9,3.4,4.5,axis='v',over=0.25)
    for t in (0.10,0.24,0.38,0.52):
        s.win(F,t,1.05,1.15,2.95)
    s.win(F,0.66,1.2,0.2,2.9,'door')
    for t in (0.25,0.5,0.75): s.win(((U1-4.2,V1+0.9),(U1-1.2,V1+0.9)),t,0.85,1.15,2.95)
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,1.05,1.15,2.95)
    s.win(Lf,0.5,1.6,0.2,2.9,'door')
    s.band(U0,U1,V0,V1,0,1.12,mat='accent',off=0.05)
    s.band(U0,U1,V0,V1,3.35,3.7,mat='trim',off=0.12)
    s.box(U0,U1,V1,V1+2.2,0,0.18,mat='trim')
    s.chimney(OU-2.5,OV,4.9,6.2,0.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + broad-eaved roof from Section 7/photo.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
