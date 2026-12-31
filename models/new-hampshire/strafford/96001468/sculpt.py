#!/usr/bin/env python3
"""Thompson Hall (96001468), off Main St., University of New Hampshire campus, Durham.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1892-93 Romanesque Revival brick+granite, cruciform: front block 70x40ft hip roof ridge parallel street, rear block 62x88ft flat-topped hip, both 52ft high, 2.5 stories+raised granite basement+dormers; square 21x21ft five-story central tower projecting front, 40ft to main roof +44ft above, pyramidal slate roof/weathervane, open belfry 3 round arches on granite columns, round clock faces+sidelights, paired windows (upper arched, granite quoins); one-story porte cochere flat roof, granite base/buttresses, round-arch front/side openings, short granite turrets; half-round two-story side bows conical roofs; corner turrets conical copper spires/ball finials, patterned brick; window strips 2-5 tall 1/1, granite lintels/sills/voissoirs, large arched 2nd-story front windows flanking tower, 3-part 1st-story; three side dormers + rear 5-window dormer, gable slate; chimneys front ridge. Photos 1 (front/tower/porte cochere) and 5 (side bows/dormers/strips) viewed.
MATCH: confident: score 115.0, point-in-footprint, name-sim 1.00 'Thompson Hall', area 981.6m2, roof gabled/facade #8B4513 in Overture; cruciform+bows+porte-cochere outline matches nomination plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -25.0deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96001468"; NAME="Thompson Hall"; GERS="b8649055-bc10-4fe3-8418-e439e50ad7d9"
ANG=-25.0; EAVE=11.5; TOTAL=25.6
WALL=[0.55, 0.22, 0.16, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.22, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-70.93241663333333,43.136002712499995)
FOOTPRINTS=[
 {'gersId': 'b8649055-bc10-4fe3-8418-e439e50ad7d9', 'version': 6, 'outline': [[-70.9325583, 43.1360144], [-70.9327002, 43.1357937], [-70.9325866, 43.1357522], [-70.932573, 43.1357472], [-70.9325429, 43.1357362], [-70.9324705, 43.13571], [-70.9324328, 43.1357641], [-70.9323962, 43.1358188], [-70.9323395, 43.1359083], [-70.9323286, 43.1359255], [-70.9323082, 43.1359207], [-70.9322954, 43.1359448], [-70.9322745, 43.1359423], [-70.9322558, 43.1359455], [-70.9322432, 43.1359522], [-70.9322365, 43.1359614], [-70.9322353, 43.1359709], [-70.9322357, 43.1359777], [-70.932242, 43.1359863], [-70.9322515, 43.1359916], [-70.9322542, 43.1359944], [-70.9322494, 43.1360021], [-70.9322425, 43.1360138], [-70.932255, 43.1360357], [-70.932325, 43.1360609], [-70.9322827, 43.1361269], [-70.9322653, 43.1361524], [-70.9323063, 43.1361666], [-70.9323419, 43.1361789], [-70.9323599, 43.1361524], [-70.9323956, 43.1361041], [-70.9324066, 43.1360893], [-70.9324816, 43.1361179], [-70.9325081, 43.1361141], [-70.9325178, 43.1360996], [-70.9325285, 43.1361014], [-70.9325391, 43.1361014], [-70.9325477, 43.1360998], [-70.9325572, 43.1360966], [-70.9325637, 43.1360924], [-70.9325706, 43.1360867], [-70.9325746, 43.1360805], [-70.9325762, 43.1360724], [-70.9325759, 43.1360624], [-70.9325709, 43.1360538], [-70.9325654, 43.1360472], [-70.932557, 43.1360432], [-70.932573, 43.1360195], [-70.9325583, 43.1360144]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003100000041070209afbb51c07de47beb6891454040fe2d5cb1bb51c05d401eb06191454005ecb47fafbb51c016aefd53609145407d08aa46afbb51c004430c2a609145407d676ac8aebb51c010f1c5cd5f914540067fbf98adbb51c0bedefdf15e914540ef6d9ffaacbb51c046bcd0b7609145408a7a1c61acbb51c04b17ac826291454037514b73abbb51c0a2e073716591454008889345abbb51c0a298bc0166914540ba3203f0aabb51c0baac78d965914540854d53baaabb51c0d707a3a3669145404419aa62aabb51c04f52aa8e6691454067203b14aabb51c0e94482a966914540c7fa61dfa9bb51c0dd68b6e166914540cde847c3a9bb51c05a42e32e67914540506b3fbea9bb51c0955a947e679145407aeaecbfa9bb51c01e3e9fb7679145404a7d59daa9bb51c01e9ac3ff6791454068093202aabb51c0ee43392c68914540c123850daabb51c03638b64368914540cd2d63f9a9bb51c0fad74d84689145403e5c72dca9bb51c0006773e6689145401422e010aabb51c0534b299e69914540910f7a36abbb51c0d5e18d716a9145401ac80e85aabb51c08dcd339b6c91454085ac133caabb51c0cea21c716d914540b4160be8aabb51c05de73ae86d914540314c5c7dabbb51c0dff3684f6e91454084a6dbc8abbb51c0cea21c716d914540cc3b985eacbb51c0fe2cf1db6b914540c564bb8cacbb51c0f36aca5f6b914540cb074ec7adbb51c03a73b44f6c91454054307436aebb51c02203d42f6c914540067c235faebb51c0d57f31b66b914540a185048caebb51c04cf84ac56b914540712f7ab8aebb51c04cf84ac56b914540715d8cdcaebb51c0fefedeb76b9145408fe96404afbb51c0640c079d6b914540f43ba81fafbb51c0f99dcb796b914540830d993cafbb51c0d5f5fa496b9145402305604dafbb51c0c98ff8156b914540ca011654afbb51c0b2f105d26a9145406be2d352afbb51c08e1b237e6a914540e22cdb3dafbb51c08ebffe356a9145406598c926afbb51c02f5ba1fe69914540fa298e03afbb51c0ee6b13dd699145407d08aa46afbb51c0240f44166991454041070209afbb51c07de47beb68914540",-70.93241663333333,43.136002712499995)
T,_th=uv_transform(ANG)
F=((-12.3,9.0),(12.3,9.0)); Bk=((10.1,-31.0),(-11.0,-31.0)); Lf=((-11.0,-31.0),(-11.0,9.0)); Rt=((12.3,9.0),(10.1,-31.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.0,10.1,-31.0,-3.0,0,11.5)  # rear block 62x88ft approx
    s.roof_hip(-11.0,10.1,-31.0,-3.0,11.5,15.8,8.0,over=0.35)
    s.walls(-12.3,12.3,-3.0,9.0,0,11.5)  # front block 70x40ft approx
    s.roof_hip(-12.3,12.3,-3.0,9.0,11.5,15.8,7.0,over=0.35)
    s.walls(-3.2,4.1,9.0,17.0,0,21.0)  # central tower
    s.pyramid(0.45,13.0,4.1,4.4,21.0,25.6)
    s.walls(-2.8,4.1,17.0,20.2,0,4.6)  # porte cochere
    s.box(-3.1,4.4,16.8,20.5,4.6,5.0,mat='roof')
    s.cyl(-12.6,2.0,2.9,0,9.5); s.cone(-12.6,2.0,3.2,9.5,12.5)  # west bow
    s.cyl(12.6,2.0,2.9,0,9.5); s.cone(12.6,2.0,3.2,9.5,12.5)  # east bow
    for u in (-9,-6.5,7,9.5):  # front flanking tower: 3-part 1st, arched 2nd
        s.win(F,(u+12.3)/24.6,1.4,3.2,6.2); s.win(F,(u+12.3)/24.6,1.6,7.0,10.6,'arch')
    for v in (-26,-20,-14,-8):  # side window strips, three levels
        for h0,h1 in ((3.2,6.0),(7.0,9.8)):
            s.win(Lf,(v+31)/40,1.2,h0,h1); s.win(Rt,(9-v)/40,1.2,h0,h1)
        s.win(Lf,(v+31)/40,1.0,0.7,2.2); s.win(Rt,(9-v)/40,1.0,0.7,2.2)
    for u in (-7,-4,-1,2,5,8):  # rear strip + basement
        s.win(Bk,(10.1-u)/21.1,1.2,3.2,6.0); s.win(Bk,(10.1-u)/21.1,1.2,7.0,9.8)
        s.win(Bk,(10.1-u)/21.1,1.0,0.7,2.2)
    # tower: paired windows, clock disc, belfry arches (front + sides)
    for u in (-1.2,2.1):
        s.win(((-3.2,17.0),(4.1,17.0)),(u+3.2)/7.3,1.1,7.2,10.2,'arch')
        s.win(((-3.2,17.0),(4.1,17.0)),(u+3.2)/7.3,1.1,11.5,14.5,'arch')
    s.win(((-3.2,17.0),(4.1,17.0)),0.5,2.2,15.2,17.4,'disc')
    s.win(((4.1,17.0),(4.1,9.0)),0.5,2.2,15.2,17.4,'disc')
    s.win(((-3.2,9.0),(-3.2,17.0)),0.5,2.2,15.2,17.4,'disc')
    for t in (0.25,0.5,0.75):
        s.win(((-3.2,17.0),(4.1,17.0)),t,1.2,18.2,20.6,'arch')
        s.win(((4.1,17.0),(4.1,9.0)),t,1.2,18.2,20.6,'arch')
        s.win(((-3.2,9.0),(-3.2,17.0)),t,1.2,18.2,20.6,'arch')
    s.win(((-2.8,20.2),(4.1,20.2)),0.5,3.4,0.4,4.2,'arch')  # porte cochere front arch
    s.win(((4.1,20.2),(4.1,17.0)),0.5,1.8,0.4,4.0,'arch')
    s.win(((-2.8,17.0),(-2.8,20.2)),0.5,1.8,0.4,4.0,'arch')
    s.band(-12.3,12.3,-3.0,9.0,0,2.6,mat='trim',off=0.1)  # pink granite basement
    s.band(-11.0,10.1,-31.0,-3.0,0,2.6,mat='trim',off=0.1)
    s.band(-12.3,12.3,-3.0,9.0,10.9,11.5,mat='trim',off=0.1)  # cornice/frieze
    s.band(-12.3,12.3,-3.0,9.0,6.4,6.8,mat='trim',off=0.07)  # granite lintel band
    for u,v in ((-12.3,9.0),(12.3,9.0),(-3.2,17.0),(4.1,17.0)):  # corner turrets+spires
        s.cyl(u,v,1.05,2.6,17.5 if v>12 else 12.5); s.cone(u,v,1.25,17.5 if v>12 else 12.5,20.5 if v>12 else 15.0)
    for u,v in ((-2.8,20.2),(4.1,20.2)):  # porte cochere granite turrets
        s.cyl(u,v,0.85,0,5.0); s.cone(u,v,1.0,5.0,6.6)
    s.dormer(-11.0,-17.0,'W',11.0,w=4.5,h=3.2,depth=2.2)  # side dormers
    s.dormer(10.4,-17.0,'E',11.0,w=4.5,h=3.2,depth=2.2)
    s.dormer(-0.5,-31.0,'S',11.0,w=6.0,h=3.2,depth=2.2)  # rear dormer
    s.chimney(-7,3,14.5,17.2,w=1.1); s.chimney(8,3,14.5,17.2,w=1.1)
    s.steps(((-2.8,20.2),(4.1,20.2)),0.5,w=3.2,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/main roof 15.8m (52ft)/tower total 25.6m (84ft) from nomination dimensions; Overture height 11.91m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
