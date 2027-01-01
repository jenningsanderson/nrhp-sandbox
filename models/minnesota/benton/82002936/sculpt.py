#!/usr/bin/env python3
"""Cota Round Barns (82002936), Co. Hwy. 48, St. Cloud.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
Cota Round Barns (plural): western barn c.1921, 60 ft diameter, reinforced concrete walls, conical variation of gambrel roof, central 35 ft monolithic concrete silo, ground fenestration three doors and eighteen evenly spaced four-light windows on southern three-quarters, five small haymow doors, asphalt shingles replacing cedar, large split door south. Eastern barn 1923, bank barn slightly smaller, 44 ft silo, about 220 m east by nomination UTMs, NOT modelled. Photo 1 viewed: round concrete barn, steep conical/gambrel shingle roof, silo cap just above roof, small square windows, white door.
MATCH: Chosen score 90.0 point-in-footprint, dist 0.0 m, area 227.3 m2, diameter 17.1 m, margin 86.0. Diameter closest to western 60 ft (18.3 m) barn and silo modelled at western 35 ft; eastern barn is outside candidate set (~220 m east) and flagged unmodelled. Western identification inferred from diameter, not certain.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002936"; NAME="Cota Round Barns"; GERS="08af78d3-ca3c-4ffa-b9de-dd8323b4b601"
ANG=0.0; EAVE=3.8; TOTAL=10.7
WALL=[0.68, 0.64, 0.58, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.18, 0.18, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-93.94729850,45.57951705)
FOOTPRINTS=[
 {'gersId': '08af78d3-ca3c-4ffa-b9de-dd8323b4b601', 'version': 1, 'outline': [[-93.9472311, 45.579461], [-93.9472076, 45.5794804], [-93.9471943, 45.579504], [-93.9471927, 45.5795293], [-93.9472029, 45.5795536], [-93.9472238, 45.5795743], [-93.9472533, 45.5795892], [-93.9472881, 45.5795965], [-93.9473243, 45.5795956], [-93.9473582, 45.5795864], [-93.947386, 45.5795701], [-93.9474046, 45.5795483], [-93.9474122, 45.5795234], [-93.9474078, 45.5794982], [-93.9473919, 45.5794753], [-93.9473663, 45.5794573], [-93.9473337, 45.5794461], [-93.9472978, 45.579443], [-93.9472623, 45.5794481], [-93.9472311, 45.579461]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000004310316f9f7c57c05b272ec72bca46407321a00c9f7c57c02556eb692cca46404a5dd7d49e7c57c05af3e32f2dca4640a36021ce9e7c57c071491f042eca4640498be9f89e7c57c0b823f7cf2eca46408bbf92509f7c57c0110d9c7d2fca4640cc214ecc9f7c57c0b28e99fa2fca4640f558445ea07c57c02330d63730ca464031cd19f6a07c57c0e773493030ca46403ca64984a17c57c06a9a1ce32fca46400cace3f8a17c57c0a69e605a2fca46401e45e746a27c57c0e87981a32eca464036b5c766a27c57c02422a1d22dca46406b3e5354a27c57c0a28b3cff2cca4640b3bfa211a27c57c07e2b233f2cca464048f542a6a17c57c0d87624a82bca464084f9861da17c57c0baa5304a2bca4640a8a4f386a07c57c0b4722f302bca4640f6ce0df29f7c57c05b9df75a2bca46404310316f9f7c57c05b272ec72bca4640",-93.94729850,45.57951705)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.cyl(-0.3,0.3,8.55,0,3.8,mat='wall',seg=28)  # round concrete wall, 17.1 m diameter
    s.cone(-0.3,0.3,8.95,3.8,7.0,mat='roof',seg=28)  # conical gambrel lower slope
    s.cone(-0.3,0.3,4.9,6.7,9.3,mat='roof',seg=28)  # upper slope
    s.cyl(-0.3,0.3,1.75,0,10.7,mat='trim',seg=18)  # central silo, 35 ft western barn
    # STAGE2
    import math as _m
    for i in range(18):  # eighteen windows, southern three-quarters
        a=_m.radians(180+ i*(270/17))
        u=-0.3+8.58*_m.cos(a); v=0.3+8.58*_m.sin(a)
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,1.5,2.5,mat='accent')
    for deg in (225,270,315):  # three ground doors, south
        a=_m.radians(deg); u=-0.3+8.58*_m.cos(a); v=0.3+8.58*_m.sin(a)
        s.box(u-0.65,u+0.65,v-0.65,v+0.65,0.1,2.6,mat='trim')
    for deg in (200,240,270,300,340):  # five haymow doors
        a=_m.radians(deg); u=-0.3+7.6*_m.cos(a); v=0.3+7.6*_m.sin(a)
        s.box(u-0.5,u+0.5,v-0.5,v+0.5,3.9,5.2,mat='accent')
    # STAGE3
    s.cyl(-0.3,0.3,8.66,3.5,3.85,mat='trim',seg=28)  # eave ring
    s.cyl(-0.3,0.3,8.66,0,0.55,mat='trim',seg=28)  # concrete foundation band
    s.cone(-0.3,0.3,2.0,10.7,11.25,mat='roof',seg=18)  # silo cap
    s.box(-2.1,1.5,-8.75,-8.1,0.05,3.1,mat='trim')  # large split door, south
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 10.7m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
