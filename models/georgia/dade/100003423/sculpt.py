#!/usr/bin/env python3
"""Lookout Mountain Hotel (100003423), 14049 Scenic Hwy., Lookout Mountain, Georgia.
Evidence: 1927 Lookout Mountain Hotel ('Castle in the Clouds'), now Carter Hall: five-story rectangular central mass (12 bays, side-gable + two cross gables) with wings north (canted slightly east, stepping 3 to 2 stories), south (3-story hipped) and west (1-story dining/kitchen, enclosed veranda), ten-story square chamfered tower at north end of central mass with crenellated balcony, smaller crenellated upper tower and 16.5 ft copper lantern, rough tan stucco with Mountain Stone base/loggia, dark faux half-timbering, red Ludowici terracotta tile complex hip/gable roofs, paired 6/6 and 8/8 windows, nine-bay arched loggia + porte-cochere on east entrance facade, elevated porches at north/south wing ends. Section 7 read in full; embedded nomination photos viewed (south porch/tower view); separate Photos PDF is a placeholder image, not digitized separately.
MATCH: Chosen score 90.0 point-in-footprint, dist 0.0 m, area 3987.6 m2, named 'Carter Hall' in Overture, margin 90 over next candidate; 66.6x129.0 m complex outline matches central mass + N/S/W wings. Identity confidence high; merged complex footprint, modelled as documented masses within it.
Anchor = footprint ring vertex-mean (-85.37503429, 34.96560631), never the NRHP point.
Frame: u at 0 deg from east, v 90 deg CCW from u; explicit dimensions
from nomination/photos. No procedural generator; hand-sculpted for this building."""
import math, sys
from pathlib import Path
REF="100003423"; NAME='Lookout Mountain Hotel'; GERS="fa392ffa-68f2-4cfc-826b-2f242583558c"
ANG=0; EAVE=16.8; TOTAL=39.0
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.62, 0.25, 0.16, 1]; ACCENT=[0.25, 0.17, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-85.37503429,34.96560631)
FOOTPRINTS=[
 {'gersId': 'fa392ffa-68f2-4cfc-826b-2f242583558c', 'version': 3, 'outline': [[-85.3753379, 34.9654366], [-85.375362, 34.9653048], [-85.3752327, 34.9652908], [-85.3752412, 34.9652692], [-85.3751242, 34.9652511], [-85.375141, 34.9651366], [-85.3751525, 34.9650543], [-85.3751543, 34.9650357], [-85.3751599, 34.9649701], [-85.3749772, 34.9649535], [-85.374975, 34.965006], [-85.3749573, 34.9650056], [-85.3749341, 34.9651823], [-85.3749036, 34.9651804], [-85.3748423, 34.9653998], [-85.3748127, 34.965571], [-85.3748069, 34.9656109], [-85.3747977, 34.9656667], [-85.3747847, 34.9656663], [-85.3747697, 34.965723], [-85.3748259, 34.9657282], [-85.3748353, 34.9657362], [-85.374745, 34.9659825], [-85.3747329, 34.9660132], [-85.3747264, 34.9660323], [-85.3747344, 34.9660348], [-85.3747234, 34.9660825], [-85.3747605, 34.9660921], [-85.374784, 34.9660981], [-85.3748699, 34.9661202], [-85.3748853, 34.9660689], [-85.3749002, 34.9660737], [-85.3749093, 34.9660454], [-85.3749426, 34.9659375], [-85.3749546, 34.9659139], [-85.3749762, 34.9658497], [-85.3749912, 34.9658136], [-85.3750138, 34.9658184], [-85.375054, 34.9658252], [-85.3750784, 34.9657466], [-85.3750888, 34.9656868], [-85.3750903, 34.9656782], [-85.3751456, 34.9656848], [-85.375204, 34.9656922], [-85.3752597, 34.9656989], [-85.3752783, 34.9657011], [-85.3754084, 34.9657166], [-85.3754228, 34.965636], [-85.375453, 34.9654536], [-85.3753964, 34.9654446], [-85.3754232, 34.9652889], [-85.3753795, 34.965285], [-85.3753573, 34.9654399], [-85.3753379, 34.9654366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000036000000c25c4189055855c043ae2f6d937b4140508a56ee055855c0fe55911b8f7b4140f2b803d0035855c0999020a68e7b41402887aaf3035855c005ebeef08d7b41400bbcee08025855c0ca7619598d7b4140e198654f025855c019969a98897b4140cfa0a17f025855c09dae38e6867b41400b5d2e87025855c07a7c314a867b41405251ab9e025855c0168fe623847b4140b9af5ea0ff5755c09354a698837b414054742497ff5755c0ce380d51857b41406039e74cff5755c07a3ab24d857b4140ef6998ebfe5755c0cb96f6178b7b4140c549ab6bfe5755c0bf5e06088b7b414013ea8e6afd5755c050487c38927b4140082868eefc5755c0a67b9dd4977b41402b7414d6fc5755c0a0145223997b41406d077eaffc5755c00aab67f79a7b4140a362f778fc5755c0b7ac0cf49a7b414008420d3afc5755c05cffaecf9c7b4140678cc525fd5755c098e94dfb9c7b4140bab8324dfd5755c01bc8693e9d7b4140bbd573d2fb5755c011018750a57b41400e8fb39ffb5755c08dc00e52a67b4140a93c7084fb5755c099b047f2a67b4140ea2bfea5fb5755c022664007a77b4140f002db77fb5755c0745e6397a87b414049d57613fc5755c04436ebe7a87b41401ac40776fc5755c0271d401aa97b41404e3052defd5755c0a380a3d3a97b414013d0e91efe5755c063974d25a87b4140e390685dfe5755c04b83914da87b4140d79d9383fe5755c0c2b92b60a77b414024383f0fff5755c0713d0ad7a37b4140061f9441ff5755c03ba01111a37b4140d1f12c9cff5755c0fb2c85f6a07b41406b1217dbff5755c01904b1c79f7b41401ea3e139005855c002f0f4ef9f7b4140fa0e7ee2005855c08ad3ff28a07b4140e85bd548015855c0929ca7959d7b414023467474015855c0e61604a09b7b4140ffe2be7a015855c0e6badf579b7b414040cfb062025855c0451f3d8f9b7b41400455a357035855c04b8050cd9b7b41406fc04241045855c03fa484059c7b41408159468f045855c0091bf9179c7b41403229f4b0065855c0271aff999c7b41400e0b5aed065855c08eebdff5997b4140d80b056c075855c019e7cafb937b414050429f7e065855c0c68c4bb0937b4140388a07ef065855c08d5830968e7b4140af05bd37065855c0e12879758e7b414027f49fda055855c07360de88937b4140c25c4189055855c043ae2f6d937b4140",-85.37503429,34.96560631)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # central mass (5 stories), east facade at u=20, v -24..14
    # Stage 5 fix: taller five-story central mass (judge: read too low/squat)
    s.walls(-6,20,-24,14,0,16.8); s.roof_gable(-6,20,-24,14,16.8,20.6,axis='v',over=0.3)
    # south wing (3 stories, hipped) + elevated south porch
    s.walls(-11,10,-66,-24,0,10.5); s.roof_hip(-11,10,-66,-24,10.5,14.2,9.0,over=0.3)
    s.walls(-11,5,-72,-66,0,6.0); s.box(-11.3,5.3,-72.3,-65.7,6.0,6.35,mat='roof')
    # north wing (3 stories stepping to 2; cant simplified) + north porch
    s.walls(-2,24,14,44,0,10.5); s.roof_gable(-2,24,14,44,10.5,14.0,axis='v',over=0.3)
    s.walls(6,27,44,56,0,7.5); s.roof_gable(6,27,44,56,7.5,10.5,axis='v',over=0.3)
    # west wing (dining hall/kitchen, enclosed veranda)
    s.walls(-36,-6,-17,11,0,7.0); s.roof_hip(-36,-6,-17,11,7.0,10.5,10.0,over=0.3)
    # ten-story tower at north end of central mass
    s.walls(2,16,14,28,0,30.0)
    s.walls(6,12,18,24,30.0,34.0)  # smaller upper tower
    # Stage 2: openings/features
    E=((20,14),(20,-24)); W=((-6,-24),(-6,14))
    # paired 6/6-8/8 windows per text: two taller lights per bay, 12-bay east rhythm
    for fz in (7.0,10.1,13.2):
        for i in range(12):
            for d in (-0.015,0.015): s.win(E,(i+0.5)/12+d,0.9,fz,fz+2.2)
    for fz in (4.0,7.4,10.8):
        for i in range(8):
            for d in (-0.02,0.02): s.win(W,(i+0.5)/8+d,0.85,fz,fz+2.1)
    SE=((10,-24),(10,-66)); SW=((-11,-66),(-11,-24)); NE=((24,44),(24,14))
    for fz in (3.8,7.4):
        for i in range(9): s.win(SE,(i+0.5)/9,1.4,fz,fz+1.9); s.win(SW,(i+0.5)/9,1.4,fz,fz+1.9)
        for i in range(7): s.win(NE,(i+0.5)/7,1.4,fz,fz+1.9)
    # nine-bay arched loggia, east entrance facade
    s.box(19.6,22.6,-20,12,6.3,6.7,mat='roof')
    for i in range(9): s.win(((22.6,12),(22.6,-20)),(i+0.5)/9,2.2,0.3,5.6,'arch')
    s.box(20,26,-13,-3,5.8,6.3,mat='roof')  # porte-cochere slab
    for u,v in ((25.5,-12.5),(25.5,-3.5)): s.column(u,v,0,5.8,0.35,mat='trim')
    # tower windows: paired east, singles rising with stair
    TE=((16,28),(16,14))
    for fz in (6,9,12,15,18,21,24,27): s.win(TE,0.5,1.3,fz,fz+1.8)
    s.win(((12,24),(12,18)),0.5,1.6,31.0,33.4,'arch')
    s.win(((6,18),(12,18)),0.5,1.6,31.0,33.4,'arch')
    # wing-end porches: columns + doors
    for u in (-9,-4,1,4): s.column(u,-71.6,0,6.0,0.3,mat='trim')
    s.win(((-11,-66),(5,-66)),0.5,1.8,0.3,3.2,'door')
    for i in range(6): s.win(((-36,11),(-36,-17)),(i+0.5)/6,2.0,1.2,4.6)
    # Stage 3: materials/refinement
    # crenellated balcony + upper tower, copper lantern (16.5 ft)
    s.band(2,16,14,28,29.2,30.2,mat='trim',off=0.25)
    for i in range(7):
        s.box(2.4+i*1.9,3.2+i*1.9,27.7,28.3,30.2,31.0,mat='wall')
        s.box(15.7,16.3,15.0+i*1.9,15.8+i*1.9,30.2,31.0,mat='wall')
    s.band(6,12,18,24,33.4,34.1,mat='trim',off=0.2)
    s.cyl(9,21,0.95,34.0,37.6,mat='accent',seg=6)
    s.cone(9,21,1.25,37.6,39.0,mat='accent',seg=12)
    s.column(9,21,39.0,39.7,0.09,mat='accent')
    # stone base band + dark half-timber bands on central/south masses
    s.band(-6,20,-24,14,0,3.4,mat='trim',off=0.12)
    s.band(-6,20,-24,14,15.7,16.05,mat='accent',off=0.1)
    s.band(-11,10,-66,-24,9.6,9.95,mat='accent',off=0.1)
    s.band(-2,24,14,44,9.6,9.95,mat='accent',off=0.1)
    # cross gables on east central mass + parapeted centre gable
    for v in (-16,4): s.dormer(19.2,v,'E',15.4,w=4.2,h=2.6,depth=3.0)
    s.chimney(-4,-8,18.2,21.2,1.1); s.chimney(-4,6,18.2,21.2,1.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central eave 16.8 m (five stories, stage-5 raised for photo verticality vs 10-story tower; exceeds Overture height 15.02 m, flagged); total 39.0 m = ten-story tower + upper tower + 5.0 m lantern from text/photo proportion.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
