#!/usr/bin/env python3
""" New Castle Congregational Church (14001241), 65 Main St., New Castle.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1828-36 Federal/Greek Revival white clapboard church, fieldstone/granite foundation, gable asphalt roof, north 3-bay shallow pavilion flat parapet, 3 six-panel doors with transoms, tall round-top 12/12 sash above, granite steps, square platform + irregular-octagon belfry arched openings balustrade bell, rounded octagonal cap finial ball weathervane; east 2 rows x4 12/8 sash dark-green blinds, south 2 round-top 16/12 + exterior brick chimney + flat-roof furnace addition, west mirrored east with passage to parish hall. Photos in Text PDF viewed: white church, red-brown belfry dome, parish hall wing.
MATCH: confident: top score114.6 dist0.0 area471.7 point-in-footprint; footprint is church+connected parish hall complex, church modelled in east/north block u1.4..14.2 v-9.4..12.5, parish hall lower west block; identity_held=false. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -6deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="14001241"; NAME="New Castle Congregational Church"; GERS="9dfd7b87-e3ec-4a9e-a185-ba27ac2a8ca5"
ANG=-6; EAVE=7.5; TOTAL=15.0
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.12, 0.25, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7164745211,43.0711537421)
FOOTPRINTS=[{'gersId': '9dfd7b87-e3ec-4a9e-a185-ba27ac2a8ca5', 'version': 3, 'outline': [[-70.7165692, 43.0711822], [-70.7166247, 43.0711876], [-70.7166529, 43.0710338], [-70.7166058, 43.0710292], [-70.7165386, 43.0710226], [-70.7165302, 43.0710682], [-70.7164744, 43.0710627], [-70.7164728, 43.0710712], [-70.7163205, 43.0710563], [-70.7162861, 43.0712443], [-70.7163046, 43.0712461], [-70.7163034, 43.0712524], [-70.7164141, 43.0712632], [-70.716415, 43.071258], [-70.7164373, 43.0712602], [-70.716456, 43.0711582], [-70.7165218, 43.0711647], [-70.7165194, 43.0711777], [-70.7165691, 43.0711825], [-70.7165692, 43.0711822]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001400000089d40f45dcad51c05787927f1c8945405f80d82dddad51c0bcf0deac1c894540590520a4ddad51c08ff4b3a217894540eec792dedcad51c0d0871d7c178945409654b7c4dbad51c07123c044178945402ae67ba1dbad51c08e6445c318894540f51a71b7daad51c0943b2295188945404f1ebbb0daad51c0ffd76fdc18894540143df031d8ad51c05f56725f188945401585a7a1d7ad51c0614381881e8945405cbe3fefd7ad51c0d9bb9a971e894540df4037ead7ad51c079e173cc1e8945402b7986bad9ad51c043b40c271f89454049d74cbed9ad51c008ca6dfb1e8945409c48d51bdaad51c0d240e20d1f8945407841446adaad51c0ceeb3eb61b894540bf77407edbad51c09890c5ec1b894540c57c2f74dbad51c02ddad2591c894540bf74a444dcad51c015c616821c89454089d40f45dcad51c05787927f1c894540",-70.7164745211,43.0711537421)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(1.4,14.2,-9.4,12.3,0,EAVE)
    s.roof_gable(1.4,14.2,-9.4,12.3,EAVE,10.6,axis='v',over=0.35)
    s.walls(-10.5,1.2,-11.0,1.0,0,3.4)  # parish hall shrunk inside complex footprint (stage5)
    s.roof_gable(-10.5,1.2,-11.0,1.0,3.4,5.3,axis='u',over=0.3)
    s.box(3.2,12.4,11.9,12.45,0,7.6,mat='wall')
    s.box(5.2,10.4,8.2,11.6,9.8,10.6,mat='trim')
    s.cyl(7.8,9.9,1.15,10.6,13.2,mat='accent',seg=8)  # dark bell chamber core
    import math as _m
    for _k in range(8):  # open octagonal belfry: corner posts, arched openings between
        _a=_m.pi/8+_k*_m.pi/4; s.column(7.8+1.95*_m.cos(_a),9.9+1.95*_m.sin(_a),10.6,13.2,0.16)
    for _seg in (((6.1,11.55),(9.5,11.55)),((6.1,8.25),(9.5,8.25)),((9.75,8.2),(9.75,11.6)),((5.85,11.6),(5.85,8.2))):
        s.win(_seg,0.5,1.15,10.95,12.95,'arch',mat='accent')
    s.cone(7.8,9.9,2.45,13.2,14.6,mat='roof',seg=8)

    F=((3.2,12.45),(12.4,12.45)); E=((14.2,-9.4),(14.2,12.3)); W=((1.4,12.3),(1.4,-9.4)); Bk=((14.2,-9.4),(1.4,-9.4))
    for t in (0.18,0.5,0.82):
        s.win(F,t,1.15,0.7,3.1,'door'); s.win(F,t,1.25,3.7,7.1,'arch')
    for t in (0.16,0.38,0.62,0.86):
        s.win(E,t,1.1,1.2,3.9); s.win(E,t,1.1,4.4,7.0)  # rectangular 12/8 sash + dark-green blinds (accent), not arched
        s.win(W,t,1.1,1.2,3.9); s.win(W,t,1.1,4.4,7.0)
    for t in (0.28,0.72): s.win(Bk,t,1.3,2.0,6.2,'arch')
    PF=((-10.5,1.0),(1.2,1.0)); PB=((1.2,-11.0),(-10.5,-11.0)); PW=((-10.5,-11.0),(-10.5,1.0))
    for t in (0.15,0.38,0.62,0.85): s.win(PF,t,1.0,1.0,2.7); s.win(PB,t,1.0,1.0,2.7)
    for t in (0.3,0.7): s.win(PW,t,1.0,1.0,2.7)
    s.win(PF,0.5,1.1,0.2,2.6,'door')

    s.band(1.4,14.2,-9.4,12.3,0,0.7,mat='roof',off=0.07)  # granite foundation, not blind-green
    s.band(3.2,12.4,11.9,12.45,7.35,7.65,mat='trim',off=0.1)
    s.chimney(7.8,-9.7,0,10.8,w=1.1,mat='roof')  # exterior brick chimney, not blind-green
    s.cyl(7.8,9.9,0.12,14.6,15.0,mat='trim',seg=8)
    for t in (0.18,0.5,0.82): s.steps(F,t,w=1.7,top=0.7,n=3)
    for _r in (((5.7,11.9),(9.9,11.9)),((5.7,7.9),(9.9,7.9)),((5.7,7.9),(5.7,11.9)),((9.9,11.9),(9.9,7.9))):
        s.rail(_r,10.6,11.25,n=9)  # belfry platform balustrade, all sides
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 15.0m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
