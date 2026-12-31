#!/usr/bin/env python3
"""New Hampshire State Union Armory (82004993), 60 Pleasant St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). Brick complex: 2-story head house fronting Pleasant St north, 15 bays wide x 5 deep, massive 2-story central pavilion stepped parapet, granite segmental-arch entrance, water table/sill course, deck roof, corbelled cornice parapet; drill hall east/south 3 stories, green slate gable N-S axis, 11 bays south facade, central pavilion stepped parapet, 3 round-arch gable windows, granite portal, paired slit windows sides. Photos: south/east brick ranges, gabled drill hall south facade.
MATCH: score 26.4, dist 13.6m, 2354m2 L-plan (head house+drill hall), named Queen City Center (armory reuse); 5103m2 10-floor DoubleTree candidate at 23.3m rejected by name/height. Identity: assumptive identity_held: nearest <=25m, size/L-plan/address convergence, no name match. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82004993"; NAME="New Hampshire State Union Armory"; GERS="7ddf11a4-57b6-4f38-a990-7c21d3228f78"
ANG=0; EAVE=10.5; TOTAL=16.0
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.36, 0.33, 1]; ACCENT=[0.78, 0.75, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.4662096, 42.98843733333333)
FOOTPRINTS=[{'gersId': '7ddf11a4-57b6-4f38-a990-7c21d3228f78', 'version': 3, 'outline': [[-71.4663391, 42.9885763], [-71.466524, 42.9885764], [-71.4665241, 42.9884867], [-71.4665662, 42.9884867], [-71.4665662, 42.98843], [-71.4665246, 42.98843], [-71.4665247, 42.988323], [-71.46634, 42.9883229], [-71.46634, 42.9882929], [-71.4658797, 42.9882927], [-71.4658797, 42.9883103], [-71.4655842, 42.9883101], [-71.4655839, 42.9885504], [-71.4656285, 42.9885857], [-71.4663391, 42.9885859], [-71.4663391, 42.9885763]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000026d6f37fd8dd51c0e30c0fab897e454025b37a87dbdd51c078cce5ab897e4540ef12e687dbdd51c0f78370bb867e4540d19a7a38dcdd51c0f78370bb867e4540d19a7a38dcdd51c05131cedf847e4540e3f1fe89dbdd51c05131cedf847e4540ad516a8adbdd51c03b71395e817e45404434ba83d8dd51c0a6b1625d817e45404434ba83d8dd51c03b2fba61807e4540b3d716f9d0dd51c012b00c60807e4540b3d716f9d0dd51c06566b0f3807e45403222ac21ccdd51c03be702f2807e4540d3026a20ccdd51c04f39cbd1887e454079e57adbccdd51c08a65e9f9897e454026d6f37fd8dd51c0b3e496fb897e454026d6f37fd8dd51c0e30c0fab897e4540",-71.4662096,42.98843733333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-29,27,-0.8,16.4,0,10.0); s.box(-29,27,-0.8,16.4,10.0,10.6,mat='roof')  # head house
    s.walls(27,51,-16,13,0,10.5); s.roof_gable(27,51,-16,13,10.5,16.0,axis="v")  # drill hall
    s.walls(-7,7,12.8,18.2,0,12.2)  # north central pavilion, projecting + taller (stage 5)
    s.box(-5.6,5.6,13.4,18.2,12.2,13.4,mat='wall'); s.box(-3.8,3.8,14.2,18.2,13.4,14.6,mat='wall'); s.box(-4.2,4.2,17.9,18.5,14.6,15.0,mat='trim')  # stepped parapet tiers
    s.walls(34.5,43.5,-18.2,-15.8,0,11.2)  # drill-hall south pavilion, projecting
    s.box(36,42,-18.2,-16.2,11.2,12.4,mat='wall'); s.box(37.4,40.6,-18.2,-16.6,12.4,13.6,mat='wall'); s.box(37,41,-18.5,-17.9,13.6,14.0,mat='trim')
    for u in (-28,-24,24,26): s.box(u-1.4,u+1.4,15.6,16.7,10.6,11.6,mat='wall')  # head-house end parapet steps
    s.band(27,51,-16,13,9.9,10.5,mat='trim',off=.14)  # drill-hall cornice
#STAGE2
    for i in range(15):
        u=-26+i*3.7
        if abs(u)<7: continue
        s.win(((-29,16.4),(27,16.4)),(u+29)/56,1.1,2.0,4.6); s.win(((-29,16.4),(27,16.4)),(u+29)/56,1.1,6.0,8.8)
    s.win(((-7,18.2),(7,18.2)),.5,3.2,0,4.6,'arch')
    for u in (-4.2,0,4.2): s.win(((-7,18.2),(7,18.2)),(u+7)/14,1.15,6.0,9.6); s.win(((-7,18.2),(7,18.2)),(u+7)/14,1.0,9.9,11.9)
    for i in range(9):
        v=-12+i*3.0
        s.win(((51,-16),(51,13)),(v+16)/29,.7,2.0,8.6); s.win(((27,13),(27,-16)),(13-v)/29,.7,2.0,8.6)
    for u in (30,33,45,48): s.win(((27,-16),(51,-16)),(u-27)/24,.9,2.0,5.0); s.win(((27,-16),(51,-16)),(u-27)/24,.9,6.4,9.4)
    for u in (36,39,42): s.win(((27,-16),(51,-16)),(u-27)/24,1.0,11.4,13.8,'arch')
    s.win(((34.5,-18.2),(43.5,-18.2)),.5,2.6,0,4.2,'arch')
    for u in (37,41): s.win(((34.5,-18.2),(43.5,-18.2)),(u-34.5)/9,1.0,5.6,8.8); s.win(((34.5,-18.2),(43.5,-18.2)),(u-34.5)/9,.9,9.2,10.9)
#STAGE3
    s.band(-29,27,-0.8,16.4,1.2,1.7,mat='trim',off=.14); s.band(-29,27,-0.8,16.4,9.4,10.0,mat='trim',off=.16)
    s.band(27,51,-16,13,1.0,1.4,mat='accent',off=.1)
    for u in (-28,-14,14,26): s.box(u-.5,u+.5,16.4,16.9,0,10.0,mat='wall')  # quoin/pilaster strips
    s.steps(((-7,18.2),(7,18.2)),.5,w=4,top=.6,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 16.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
