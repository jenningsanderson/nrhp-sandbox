#!/usr/bin/env python3
"""Sargent County Courthouse (1910), Forman. Evidence read/viewed: nomination
Section 7 (thematic continuation sheet) + Photos PDF (front from east, rear/side
from northwest, 1980): buff-brown walls over brown brick basement, horizontal
metal cornices + parapet all sides, centre front pavilion with simple Doric
columns/pilasters supporting frieze and pediment, tall second-floor opening
(no stained glass), stubby metal dome over brick/wood octagonal tower with
three windows per side, crown and ball finial, rectangular windows with
sandstone sills/heads, corbelled panels between floors. Front faces east
(footprint pavilion protrudes east). Anchor = footprint ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002927"; NAME="Sargent County Courthouse"; GERS="95114ab2-cb6d-49be-89b4-2127b675b896"
ANG=0; EAVE=9.6; TOTAL=16.6
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.55, 0.58, 0.55, 1]; ACCENT=[0.36, 0.26, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-97.63716792,46.1063289)
FOOTPRINTS=[
 {'gersId': '95114ab2-cb6d-49be-89b4-2127b675b896', 'version': 3, 'outline': [[-97.6372611, 46.1061934], [-97.6371995, 46.1061935], [-97.6371994, 46.106177], [-97.6371478, 46.1061771], [-97.6370626, 46.1061776], [-97.6370628, 46.1061941], [-97.6369983, 46.1061944], [-97.636999, 46.1062801], [-97.6369706, 46.1062802], [-97.636971, 46.106328], [-97.6369714, 46.1063757], [-97.6369999, 46.1063755], [-97.6370007, 46.1064614], [-97.6370652, 46.1064611], [-97.6370653, 46.1064776], [-97.6371509, 46.1064762], [-97.6371783, 46.1064757], [-97.6372003, 46.1064757], [-97.6372002, 46.1064592], [-97.6372621, 46.1064591], [-97.6372617, 46.1063735], [-97.6372856, 46.1063734], [-97.6372855, 46.1063414], [-97.6373662, 46.1063412], [-97.6373661, 46.1063077], [-97.6373368, 46.1063078], [-97.6373367, 46.1062853], [-97.6372855, 46.1062854], [-97.6372855, 46.1062793], [-97.6372616, 46.1062794], [-97.6372611, 46.1061934]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f000000d5e0c7e2c86858c08906cebe970d4740c36169e0c76858c01ec6a4bf970d4740f901fedfc76858c0304b3b35970d4740f9ed9007c76858c0c40a1236970d47404d2036a2c56858c0adc8433a970d4740e2df0ca3c56858c09b43adc4970d4740e3868494c46858c0598231c7970d47406c257497c46858c099db18969a0d4740dde05520c46858c02e9bef969a0d474007600322c46858c01553e9279c0d474030dfb023c46858c0684b0cb89d0d47408a833a9bc46858c03ecc5eb69d0d4740dd81959ec46858c0a8a4f386a00d4740dcda1dadc56858c0e9656f84a00d4740a73a89adc56858c0d7e0d80ea10d47407c879114c76858c0b4661a03a10d4740230e7e87c76858c0cba8e8fea00d47401760c4e3c76858c0cba8e8fea00d47404c0059e3c76858c0de2d7f74a00d4740bd9ef9e6c86858c0496ea873a00d4740931f4ce5c86858c09dd497a59d0d47408d8d8a49c96858c00915c1a49d0d4740c32d1f49c96858c0fd9a51989c0d4740da249a9bca6858c0d41ba4969c0d47400fc52e9bca6858c010689f7d9b0d474063224a20ca6858c0a527767e9b0d474099c2de1fca6858c0d5c5b7c19a0d4740c32d1f49c96858c069858ec29a0d4740c32d1f49c96858c0f2de628f9a0d4740c9bfe0e4c86858c0879e39909a0d4740d5e0c7e2c86858c08906cebe970d4740",-97.63716792,46.1063289)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1 massing: main block, east pavilion, rear wing, parapet, dome tower
    s.walls(-7.2,13.0,-14.9,14.6,0,9.6)
    s.walls(13.0,16.0,-5.4,5.2,0,9.6)
    s.walls(-9.1,-7.2,-5.5,4.9,0,8.8)
    s.walls(-15.3,-9.1,-2.3,1.4,0,7.6)
    s.band(-7.2,13.0,-14.9,14.6,9.6,10.15,mat="trim",off=0.18)  # parapet
    s.box(12.7,16.3,-5.7,5.5,9.6,10.0,mat="trim")
    s.box(-7.2,13.0,-14.9,14.6,9.55,9.75,mat="roof")        # flat roof behind parapet
    s.cyl(2.9,0,3.1,9.6,13.0,mat="wall",seg=8)              # octagonal tower (stage-5: taller, clear of parapet)
    s.cone(2.9,0,3.5,13.0,15.3,mat="roof",seg=16)           # stubby metal dome
    s.cyl(2.9,0,0.38,15.3,15.95,mat="trim",seg=8)           # crown
    s.cyl(2.9,0,0.42,15.95,16.35,mat="roof",seg=12)         # ball finial
    s.cone(2.9,0,0.3,16.35,16.6,mat="roof",seg=8)
    # identity: Doric pavilion, arched centre window, regular bays
    s.roof_gable(12.6,16.7,-5.9,5.7,10.0,11.8,axis="u",over=0.15,gable="trim",mat="trim")
    s.column(16.45,-3.5,1.1,9.9,0.42); s.column(16.45,3.5,1.1,9.9,0.42)
    s.column(16.45,-1.2,1.1,9.9,0.34); s.column(16.45,1.2,1.1,9.9,0.34)
    s.win(((16.0,-5.4),(16.0,5.2)),0.5,1.9,1.1,4.3,"door")
    s.win(((16.0,-5.4),(16.0,5.2)),0.5,2.7,5.5,8.7,"arch")
    for yy in (-12.2,-9.6,-7.0,6.8,9.4,12.0):
        for h0,h1 in ((2.1,4.7),(5.8,8.5)):
            s.win(((13.0,-14.9),(13.0,14.6)),(yy+14.9)/29.5,1.15,h0,h1)
    for xx in (-4.5,-0.5,3.5,7.5,11.0):
        for h0,h1 in ((2.1,4.7),(5.8,8.5)):
            s.win(((-7.2,14.6),(13.0,14.6)),(xx+7.2)/20.2,1.15,h0,h1)
            s.win(((13.0,-14.9),(-7.2,-14.9)),(13.0-xx)/20.2,1.15,h0,h1)
    for yy in (-11,-7,7,11):
        for h0,h1 in ((2.1,4.7),(5.8,8.5)):
            s.win(((-7.2,14.6),(-7.2,-14.9)),(14.6-yy)/29.5,1.1,h0,h1)
    for t in (0.25,0.5,0.75):                                # tower windows, east face
        s.win(((5.95,-1.8),(5.95,1.8)),t,0.75,10.6,12.4)
    s.win(((-15.3,-2.3),(-15.3,1.4)),0.5,1.1,0.4,2.8,"door")
    # materials/refinement: brown basement, cornice, frieze board, corbel panels
    s.band(-7.2,13.0,-14.9,14.6,0,1.25,mat="accent",off=0.09)
    s.band(13.0,16.0,-5.4,5.2,0,1.25,mat="accent",off=0.09)
    s.band(-7.2,13.0,-14.9,14.6,9.05,9.6,mat="trim",off=0.14)
    s.box(16.0,16.24,-4.6,4.4,8.95,9.55,mat="trim")         # frieze inscription board
    for yy in (-12.2,-9.6,-7.0,6.8,9.4,12.0):               # corbel panels between floors
        s.box(13.0,13.14,yy-0.55,yy+0.55,4.95,5.55,mat="trim")
    s.steps(((16.0,-5.4),(16.0,5.2)),0.5,w=3.0,top=1.1,n=5)
    s.chimney(-5.0,10.5,9.6,12.4,w=1.1)
    s.band(2.9-3.25,2.9+3.25,-3.25,3.25,12.7,13.02,mat="trim",off=0.05)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/parapet 9.6m, dome top 15.3m, finial 16.6m from 1980 photo proportions (2 tall stories + basement); no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
