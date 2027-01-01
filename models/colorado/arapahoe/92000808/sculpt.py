#!/usr/bin/env python3
"""Curtis School (92000808), 2349 E. Orchard Rd., Greenwood Village, Colorado.
Evidence: Nomination + Photo 1 viewed: 1914 one-story red brick school hipped wood-shingle roof wide eaves, projecting gabled entrance bay stone trim, central bell tower, L plan, moved 1987.
MATCH: score90 point-in but 4750m2 merged modern campus flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.5deg, W=125.2m D=54.7m centred CU=7.47 CV=-1.57 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92000808"; NAME='Curtis School'; GERS="57fef4dd-7ed1-472e-867c-f76c5254a2a4"
ANG=-89.5; EAVE=4.2; TOTAL=7.2; W=125.2; D=54.7; CU=7.47; CV=-1.57
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.5, 0.42, 0.34, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE='brick'
ANCHOR=(-104.9607383,39.61058256666667)
FOOTPRINTS=[
 {'gersId': '57fef4dd-7ed1-472e-867c-f76c5254a2a4', 'version': 2, 'outline': [[-104.96098, 39.609947], [-104.960509, 39.60995], [-104.960514, 39.610348], [-104.960586, 39.610347], [-104.960587, 39.61043], [-104.960437, 39.610431], [-104.960438, 39.610602], [-104.960839, 39.6106], [-104.96084, 39.610629], [-104.960679, 39.61063], [-104.960679, 39.610648], [-104.960632, 39.610648], [-104.960634, 39.61085], [-104.960463, 39.610851], [-104.960463, 39.610918], [-104.960498, 39.610918], [-104.960499, 39.610957], [-104.960757, 39.610956], [-104.960756, 39.610867], [-104.96076, 39.610867], [-104.960759, 39.610716], [-104.960803, 39.610716], [-104.960807, 39.611081], [-104.961028, 39.611079], [-104.96102, 39.610298], [-104.961028, 39.610298], [-104.961028, 39.610257], [-104.961072, 39.610257], [-104.961071, 39.61019], [-104.960983, 39.610191], [-104.96098, 39.609947]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001F0000000C0742B2803D5AC08BA548BE12CE4340E0A0BDFA783D5AC0FC1873D712CE43406956B60F793D5AC0EA961DE21FCE4340B6BFB33D7A3D5AC0191BBAD91FCE43409E7DE5417A3D5AC0A73FFB9122CE43409337C0CC773D5AC077BB5E9A22CE43407BF5F1D0773D5AC0A46FD23428CE43402B6EDC627E3D5AC003780B2428CE4340132C0E677E3D5AC09E7E501729CE43400EBDC5C37B3D5AC06EFAB31F29CE43400EBDC5C37B3D5AC014AFB2B629CE43406EDFA3FE7A3D5AC014AFB2B629CE43403E5B07077B3D5AC07C61325530CE43402881CD39783D5AC04CDD955D30CE43402881CD39783D5AC0D4449F8F32CE4340E6779ACC783D5AC0D4449F8F32CE4340CE35CCD0783D5AC09221C7D633CE4340CC99ED0A7D3D5AC0C2A563CE33CE4340E4DBBB067D3D5AC0529ACDE330CE434084D382177D3D5AC0529ACDE330CE43409C1551137D3D5AC06C921FF12BCE434084B9DDCB7D3D5AC06C921FF12BCE434025B1A4DC7D3D5AC07E1AF7E637CE434094A2957B813D5AC0DD2230D637CE434053B3075A813D5AC03868AF3E1ECE434094A2957B813D5AC03868AF3E1ECE434094A2957B813D5AC0D993C0E61CCE43407C462234823D5AC0D993C0E61CCE43409488F02F823D5AC0522CB7B41ACE4340C440D7BE803D5AC022A81ABD1ACE43400C0742B2803D5AC08BA548BE12CE4340",-104.9607383,39.61058256666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,6.0,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-3,CU+3,CV+D2,CV+D2+3,0,4.6,mat='wall')
    s.roof_gable(CU-3,CU+3,CV+D2,CV+D2+3,4.6,6.6,axis='v',over=0.3)
    s.box(CU-1.1,CU+1.1,CV-1.1,CV+1.1,6.4,8.0,mat='trim'); s.pyramid(CU,CV,1.4,1.4,8.0,9.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.74m ~eave; hip total 7.2 tower above.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
