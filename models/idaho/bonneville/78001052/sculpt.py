#!/usr/bin/env python3
"""First Presbyterian Church (78001052), 325 Elm St., Idaho Falls, Idaho.
Evidence read/viewed: Neoclassical Revival church 1918-20 resembling Palladian villa, low Roman dome, two-story Ionic portico with four monolithic Boise sandstone columns, wide entrance steps, Denver turkey-egg brick/Boise sandstone, slate roof, stained-glass windows except under portico, terraced lot, auditorium diagonal from entry, low modern north side addition 1958-59. Photos front from southeast and side/dome.
MATCH: Chosen candidate 0 score 115 dist 0 point-in-footprint name 'First Presbyterian Church' area 1169.9m2 merged main+1958 addition/neighbouring strip; modelled Palladian main block at SE end plus low addition, historic block not overscaled to merged footprint. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 61deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001052"; NAME='First Presbyterian Church'; GERS="18780454-52de-4e18-aae1-4ffe52577866"
ANG=61; EAVE=8.8; TOTAL=15.5
WALL=[0.68, 0.55, 0.42, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.035731642,43.489455650)
FOOTPRINTS=[
 {'gersId': '18780454-52de-4e18-aae1-4ffe52577866', 'version': 2, 'outline': [[-112.0354063, 43.4897061], [-112.0355463, 43.489761], [-112.035723, 43.489528], [-112.0356573, 43.4894991], [-112.0356728, 43.4894806], [-112.0357973, 43.4895283], [-112.0358183, 43.4895001], [-112.0358929, 43.4895283], [-112.035964, 43.4894356], [-112.0359526, 43.4894314], [-112.0359635, 43.4894189], [-112.0359145, 43.489399], [-112.0359028, 43.4894115], [-112.0358915, 43.4894066], [-112.0359044, 43.4893898], [-112.0357784, 43.4893378], [-112.0357717, 43.4893466], [-112.0357617, 43.4893419], [-112.0357787, 43.4893204], [-112.0357292, 43.4892996], [-112.0357204, 43.4893098], [-112.0356488, 43.48928], [-112.0355657, 43.489387], [-112.0355538, 43.4893824], [-112.0353149, 43.4896935], [-112.0353919, 43.4897236], [-112.0354063, 43.4897061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b000000a224c91844025cc06b1382b0aebe45409afffc6346025cc09aed0a7db0be4540c32d1f4949025cc0f73c7fdaa8be454046578e3548025cc0f2f510e8a7be4540d556917648025cc06383e04ca7be45403f32c2804a025cc0b67b03dda8be45404bc6d6d84a025cc0c27174f0a7be454026eabb114c025cc0b67b03dda8be454056f5f23b4d025cc0c3bf63d3a5be4540324d220c4d025cc0585128b0a5be45406116da394d025cc0abc54c47a5be4540f1bc546c4c025cc0f9d85da0a4be45406ef5413b4c025cc0a6643909a5be454015addc0b4c025cc029b91ee0a4be454015f2f7414c025cc07cff3053a4be4540ce797c314a025cc02ad9fb9ea2be4540d46762154a025cc053b4cde8a2be4540c2fc70eb49025cc0008860c1a2be45402d99be324a025cc000a2050da2be4540c960206349025cc013f9895ea1be45403473373e49025cc0604e1ab4a1be45401189e71148025cc01f4b1fbaa0be454000975bb546025cc0350bb43ba4be4540e80f728346025cc0769e1d15a4be4540f0236d9942025cc02ac8cf46aebe4540c54263dc43025cc0290a4f43afbe4540a224c91844025cc06b1382b0aebe4540",-112.035731642,43.489455650)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-15.0,0.0,-13.0,15.3,0,8.8)
    s.roof_hip(-15.0,0.0,-13.0,15.3,8.8,11.8,5.0,over=0.35)
    s.walls(1.5,28.5,-13.5,1.5,0,4.55,mat='trim')  # 1958 addition lowered/inset, subordinate
    s.box(1.35,28.65,-13.65,1.65,4.15,4.32,mat='roof')
    s.band(1.5,28.5,-13.5,1.5,4.3,4.55,mat='trim',off=0.1)
    s.box(-14.0,-1.0,-16.7,-13.0,0,1.0,mat='trim')
    s.roof_hip(-14.0,-1.0,-16.7,-13.0,8.8,9.65,1.1,over=0.22)
    s.cyl(-7.5,1.0,5.9,9.7,12.15,mat='trim',seg=20)  # raised Roman dome drum
    s.cone(-7.5,1.0,6.45,12.15,15.5,mat='roof',seg=20)  # fuller low dome, not flattened disc
    s.cyl(-7.5,1.0,0.55,15.0,15.5,mat='trim',seg=10)
    s.win(((-15.0,-13.0),(0.0,-13.0)),0.500,2.2,1.0,4.6,'door')
    s.win(((-15.0,-13.0),(0.0,-13.0)),0.200,1.4,1.8,5.4,'arch')
    s.win(((-15.0,-13.0),(0.0,-13.0)),0.800,1.4,1.8,5.4,'arch')
    s.win(((-15.0,-13.0),(0.0,-13.0)),0.500,2.6,5.6,8.2,'arch')
    s.win(((0.0,-13.0),(0.0,15.3)),0.742,1.6,2.0,6.4,'arch')
    s.win(((-15.0,15.3),(-15.0,-13.0)),0.459,1.6,2.0,6.4,'arch')
    s.win(((-15.0,15.3),(-15.0,-13.0)),0.777,1.6,2.0,6.4,'arch')
    s.win(((0.0,15.3),(-15.0,15.3)),0.500,2.4,2.4,7.0,'arch')
    s.win(((1.5,-13.5),(28.5,-13.5)),0.167,1.4,1.2,3.4,'rect')
    s.win(((1.5,-13.5),(28.5,-13.5)),0.367,1.4,1.2,3.4,'rect')
    s.win(((1.5,-13.5),(28.5,-13.5)),0.567,1.4,1.2,3.4,'rect')
    s.win(((1.5,-13.5),(28.5,-13.5)),0.767,1.4,1.2,3.4,'rect')
    s.band(-15.0,0.0,-13.0,15.3,8.35,8.75)
    s.steps(((-14.0,-16.7),(-1.0,-16.7)),0.500,w=7.0,top=1.0,n=4)
    s.box(-15.2,0.2,-17.0,-12.8,8.8,9.5,mat='trim')
    s.column(-13.65,-16.2,1.0,8.8,0.42)
    s.column(-9.4,-16.2,1.0,8.8,0.42)
    s.column(-5.6,-16.2,1.0,8.8,0.42)
    s.column(-1.8,-16.2,1.0,8.8,0.42)
    # stage-5 judge fix
    s.roof_gable(-15.0,0.0,-16.9,-13.0,9.5,10.9,axis='v',over=0.25,gable='trim')
    s.band(-15.0,0.0,-13.0,15.3,0.0,0.85,mat='trim',off=0.14)  # sandstone base
    for tt in (0.2,0.5,0.8):
        s.win(((0.0,-13.0),(0.0,15.3)),tt,1.5,2.0,6.4,'arch'); s.win(((-15.0,15.3),(-15.0,-13.0)),tt,1.5,2.0,6.4,'arch')
        s.win(((1.5,1.5),(28.5,1.5)),tt,1.3,1.2,3.4,'rect'); s.win(((28.5,-13.5),(28.5,1.5)),tt,1.2,1.2,3.4,'rect')
    for u in (-12.5,-10.0,-5.0,-2.5): s.win(((-15.0,-13.0),(0.0,-13.0)),(u+15)/15,0.95,2.0,5.2,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 15.5m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
