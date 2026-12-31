#!/usr/bin/env python3
"""Hills House (83001141), 211 Derry Rd., Hudson.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). Large 2-story Shingle Style frame, high-pitched roof, porches/towers/bays/gables; principal NW elevation full-width porch, clapboard 1st story, engaged cylindrical NE tower conical slate roof, shingled 2nd story banks of 3 sash, half-timbered stage dated 1890, SW 3-sided bay under gable, eyebrow dormer, large brick chimney; NE porte-cochere Palladian window hip roof; 1-story south wing semicircular bay fieldstone chimney. Photo: dark shingled gabled house, conical tower left, white 1-story wing right.
MATCH: score 27.3, dist 12.7m, 298m2 complex plan; next candidate Alvirne High School 275.9m rejected. Identity: assumptive identity_held: nearest <=25m, size/complex-plan convergence, unnamed ML footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 71deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001141"; NAME="Hills House"; GERS="b7185aa8-cf5c-40b1-9f82-f444a00d459f"
ANG=71; EAVE=6.8; TOTAL=13.2
WALL=[0.42, 0.34, 0.28, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="shingle"
ANCHOR=(-71.43412034545455, 42.796386445454544)
FOOTPRINTS=[{'gersId': 'b7185aa8-cf5c-40b1-9f82-f444a00d459f', 'version': 4, 'outline': [[-71.4341405, 42.7964561], [-71.4341936, 42.7964691], [-71.43425, 42.7963452], [-71.4341608, 42.7963233], [-71.4341836, 42.796273], [-71.4340799, 42.7962476], [-71.4340372, 42.7963414], [-71.4340073, 42.796407], [-71.4340836, 42.7964256], [-71.4340618, 42.7964735], [-71.4341255, 42.7964891], [-71.4341405, 42.7964561]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000009f573cf5c8db51c090190346f26545407b08f4d3c9db51c0256310b3f26545406f1283c0cadb51c0cd29b7a3ee654540224d614ac9db51c07a4501eced654540699d02aac9db51c00ad80e46ec65454076960ff7c7db51c05ec2fc70eb654540d6cff643c7db51c0b6b9d683ee6545406bee8dc6c6db51c01aa721aaf0654540b76e9406c8db51c03dd92846f165454058dc24abc7db51c0b950f9d7f2654540043752b6c8db51c06c0fd65af36545409f573cf5c8db51c090190346f2654540",-71.43412034545455,42.796386445454544)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-7.8,6.7,-1,8.6,0,EAVE); s.roof_gable(-7.8,6.7,-1,8.6,EAVE,10.6,axis="u")
    s.walls(-13.5,5.2,-8.1,0.9,0,3.6,mat='accent'); s.roof_gable(-13.5,5.2,-8.1,0.9,3.6,6.2,axis="u",gable='accent')  # white 1-story south wing (stage 5)
    s.walls(5.1,10.7,-1.4,4.1,3.2,6.4); s.roof_hip(5.1,10.7,-1.4,4.1,6.4,8.4,2.2)  # porte-cochere upper
    s.cyl(6.9,8.8,2.45,0,10.3,mat='wall',seg=16); s.cone(6.9,8.8,2.85,10.3,13.2,seg=16)  # cylindrical tower enlarged + brought forward on principal elevation
    s.band(-7.8,6.7,-1,8.6,0,3.35,mat='accent',off=.05)  # clapboard first story vs shingled upper
#STAGE2
    for u in (-6,-3.5,0,3): s.win(((-7.8,8.6),(6.7,8.6)),(u+7.8)/14.5,.95,1.0,3.1); s.win(((-7.8,8.6),(6.7,8.6)),(u+7.8)/14.5,.95,4.2,6.3)
    s.win(((-7.8,8.6),(6.7,8.6)),.42,1.3,0,3.0,'door')
    for u in (-11,-7,-3,1): s.win(((-13.5,-8.1),(5.2,-8.1)),(u+13.5)/18.7,1.1,1.0,3.0)
    s.win(((10.7,-1.4),(10.7,4.1)),.5,1.6,3.8,6.0,'arch')  # Palladian approx
    for t in (.3,.5,.7): s.win(((-7.8,-1),(-7.8,8.6)),t,.9,1.0,3.1); s.win(((-7.8,-1),(-7.8,8.6)),t,.9,4.2,6.3)
    s.prism([(-8.6,8.6),(-5.4,8.6),(-5.9,9.5),(-8.1,9.5)],3.6,6.4,cap='roof')  # SW bay approx (front -u end)
#STAGE3
    s.box(-8.1,6.9,8.6,10.7,3.3,3.7,mat='roof')  # full-width porch roof, principal elevation
    s.box(-8.1,6.9,8.6,10.7,0,.35,mat='accent')  # porch deck
    for u in (-7.6,-5,-2.4,0.2,2.8,5.4,6.6): s.column(u,10.45,0.35,3.3,.12)
    s.rail(((-8.0,10.6),(6.8,10.6)),.45,1.25,n=18)
    for z in (1.2,4.6,7.6): s.win(((5.2,10.6),(8.6,10.6)),.5,1.0,z,z+1.9)  # tower sash, regular tiers
    s.chimney(0,3.5,8.5,11.4,1.0,mat='accent'); s.chimney(-10,-7.6,3,8.6,1.3,mat='accent')  # brick + fieldstone
    s.dormer(-1,7.2,'N',7.4,w=1.6,h=1.0,depth=1.6)  # eyebrow approx
    s.steps(((-7.8,8.6),(6.7,8.6)),.42,w=2,top=.5,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 12.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
