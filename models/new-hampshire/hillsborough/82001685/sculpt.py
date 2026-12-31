#!/usr/bin/env python3
"""Varney School (82001685), 84 Varney St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). 1890 red brick, rock-faced granite trim, high basement granite plinth, stepped brick cornice; 2.5-story cross-plan main (north) slate hip, 2 dormers/elevation, central pavilion granite arch entry, 4 windows 2nd/3rd, panelled gable semicircular light, square bell tower hip roof copper finial; 2-story flat-roof rear wing south. Photo facade: brick mass, steep slate roofs, chimneys, small tower right.
MATCH: score 79.1, dist 3.4m, 1634m2, named Varney School Apartments. Identity: confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -8deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001685"; NAME="Varney School"; GERS="e9363125-aca5-4416-a965-e94f5e1814d0"
ANG=-8; EAVE=9.5; TOTAL=17.6
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-71.478395375, 42.980159875)
FOOTPRINTS=[{'gersId': 'e9363125-aca5-4416-a965-e94f5e1814d0', 'version': 2, 'outline': [[-71.4783118, 42.9804235], [-71.4783964, 42.9804322], [-71.4783984, 42.9804218], [-71.4785026, 42.9804325], [-71.4785235, 42.9803242], [-71.4785639, 42.9803283], [-71.4785818, 42.980235], [-71.4784862, 42.9802252], [-71.4784946, 42.9801819], [-71.4785401, 42.9801865], [-71.4785586, 42.9800905], [-71.4785483, 42.9800894], [-71.478558, 42.9800388], [-71.478571, 42.9800401], [-71.478594, 42.97992], [-71.478481, 42.9799084], [-71.4784873, 42.9798754], [-71.4783947, 42.9798659], [-71.478391, 42.9798854], [-71.4781535, 42.9798611], [-71.4781215, 42.9800283], [-71.4783606, 42.9800528], [-71.4783567, 42.9800734], [-71.478277, 42.9800652], [-71.4782587, 42.9801609], [-71.4783035, 42.9801655], [-71.4782955, 42.9802067], [-71.4782062, 42.9801975], [-71.4781883, 42.9802906], [-71.478227, 42.9802946], [-71.4782064, 42.9804017], [-71.4783139, 42.9804127], [-71.4783118, 42.9804235]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000210000009e9218a99cde51c06c5d6a847e7d45408b21ef0b9ede51c0017965cd7e7d45405c9d52149ede51c08aa427767e7d454043835ec99fde51c0bfb7e9cf7e7d454084b70721a0de51c01a3d6d437b7d4540f5e27acaa0de51c0f0ebd1657b7d45407edd8e15a1de51c081b22957787d4540972595849fde51c0875bf404787d45400294d0a79fde51c0c950ba99767d4540c6d4a766a0de51c088bd50c0767d45400d0e40b4a0de51c0664f029b737d45409c830c89a0de51c00014c891737d45404fcfbbb1a0de51c0d26751e9717d4540197442e8a0de51c0602239f4717d4540f583ba48a1de51c02159c0046e7d454079b0c56e9fde51c0b08971a36d7d4540494332899fde51c0d4939e8e6c7d45401ac5cd049ede51c0997bed3e6c7d4540d9ec48f59dde51c0f86981e26c7d4540f33d23119ade51c0b18fa9166c7d4540ed80eb8a99de51c0c6d33c91717d45407a2cc7759dde51c0372dc25e727d4540a4946b659dde51c0fb56900b737d4540755b22179cde51c04ef9c6c6727d4540c2e160ca9bde51c0b22891e9757d4540fd8348869cde51c070952710767d4540bc94ba649cde51c0f8e8c369777d4540a56f2dee9ade51c07c0f971c777d45401c7519a39ade51c0c1c991297a7d45401c446b459bde51c003b91f4b7a7d45403a2f04ef9ade51c0ae388bcd7d7d4540396ee7b19cde51c0a28ad1297e7d45409e9218a99cde51c06c5d6a847e7d4540",-71.478395375,42.980159875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-13,12,6,28.6,0,EAVE); s.roof_hip(-13,12,6,28.6,EAVE,13.2,7)
    s.walls(-16.2,-8,6,16.5,0,8.8); s.roof_hip(-16.2,-8,6,16.5,8.8,11.5,3)
    s.walls(7,14.7,6,16.7,0,8.8); s.roof_hip(7,14.7,6,16.7,8.8,11.5,3)
    s.walls(-4.3,2.7,24,29.8,0,11.5); s.roof_gable(-4.3,2.7,24,29.8,11.5,13.4,axis="v")  # central pavilion
    s.walls(-11,10,-14,6,0,6.4); s.box(-11,10,-14,6,6.4,6.9,mat='roof')  # 2-story flat rear wing, lowered/inset (stage 5)
    s.walls(6,22,-28,-13,0,5.2); s.box(6,22,-28,-13,5.2,5.7,mat='roof')  # SE range shrunk + clarified
    s.walls(-10,3,-28,-16.5,0,5.2); s.box(-10,3,-28,-16.5,5.2,5.7,mat='roof')
    s.band(6,22,-28,-13,4.9,5.2,mat='trim',off=.1); s.band(-10,3,-28,-16.5,4.9,5.2,mat='trim',off=.1)  # parapet lines separate rear ranges
#STAGE2
    for u in (-10,-7,4,8):
        for z in (2.2,5.6): s.win(((-13,28.6),(12,28.6)),(u+13)/25,1.1,z,z+2.2)
    for u in (-2.8,-1,0.8,2): 
        for z in (5.4,8.6): s.win(((-4.3,29.8),(2.7,29.8)),(u+4.3)/7,.85,z,z+2.0)
    s.win(((-4.3,29.8),(2.7,29.8)),.5,2.2,0,3.8,'arch')
    for i in range(8):
        v=-12+i*2.4
        for z in (1.8,4.8): s.win(((-12,-15),(-12,6)),(v+15)/21,1.1,z,z+2.0); s.win(((11,6),(11,-15)),(6-v)/21,1.1,z,z+2.0)
    for i in range(6): s.win(((-10,-28),(22,-28)),(i+.5)/6,1.4,1.2,3.2); s.win(((-10,-28),(22,-28)),(i+.5)/6,1.4,3.6,4.9)
    for v in (-24,-20,-16): s.win(((22,-28),(22,-13)),(v+28)/15,1.3,1.2,3.2); s.win(((22,-28),(22,-13)),(v+28)/15,1.3,3.6,4.9)
#STAGE3
    s.walls(-2.9,1.3,23.9,28.1,12.6,15.9); s.pyramid(-0.8,26,2.7,2.7,15.9,17.6)  # bell tower enlarged to dominate
    for t in (.5,): s.win(((-2.9,28.1),(1.3,28.1)),t,1.2,13.4,15.4,'arch')
    for u in (-9,6): s.dormer(u,25,'N',10.4,w=1.5,h=1.7,depth=2.0)
    s.band(-13,12,6,28.6,0,1.2,mat='trim',off=.12); s.band(-13,12,6,28.6,9.1,9.5,mat='trim',off=.14)
    s.chimney(-10,12,10,13.4,1.1); s.chimney(9,12,10,13.4,1.1)
    s.steps(((-4.3,29.8),(2.7,29.8)),.5,w=3,top=.7,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 17.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
