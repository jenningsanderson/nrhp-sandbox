#!/usr/bin/env python3
"""Cummins Prison Chapel (100010309), 2540 Highway 388, Grady.
Evidence: Nomination Text+Photos PDFs not digitized (placeholder PDFs in cache). Secondary: Arkansas Heritage 2024 listing summary - designed Raymond Branton, built c.1973-1977, modern design rounded forms and central metal spire. Overture/OSM footprint itself is rounded north lobe with angular south/west wings (53-pt outline), modelled as footprint prism. Stage-5 fix (judge HELD): invented regular tall openings, entry canopy and spire drum removed; only footprint prism, single entry and documented central metal spire retained, neutral grey palette; openings/materials/colors otherwise unknown, flagged; no Mapillary within 400m.
MATCH: score 90.0 point-in-footprint, area 798.4m2, margin 65.3; complex footprint is the chapel complex (3 contributing buildings), identity of footprint high, form evidence thin. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 34.2m at 0deg, v depth 36.9m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100010309"; NAME='Cummins Prison Chapel'; GERS="3f5baa43-bb5d-459c-a3c2-b1673f5736fa"
ANG=0; EAVE=4.5; TOTAL=11.0; W=34.2; D=36.9
WALL=[0.72, 0.72, 0.72, 1]; ROOF=[0.45, 0.45, 0.45, 1]; ACCENT=[0.35, 0.35, 0.35, 1]; TEXTURE="concrete"
ANCHOR=(-91.58486522,34.05275122)
FOOTPRINTS=[
 {'gersId': '3f5baa43-bb5d-459c-a3c2-b1673f5736fa', 'version': 2, 'outline': [[-91.5847286, 34.0526662], [-91.5847329, 34.0526824], [-91.5847411, 34.0526959], [-91.584677, 34.0527144], [-91.5846963, 34.0527565], [-91.5847563, 34.0527624], [-91.5847553, 34.0528197], [-91.584735, 34.0528188], [-91.5847322, 34.0528382], [-91.5847342, 34.0528661], [-91.584745, 34.0528926], [-91.5847594, 34.0529113], [-91.5847783, 34.052927], [-91.5848008, 34.052939], [-91.5848258, 34.0529469], [-91.5848523, 34.0529501], [-91.5848789, 34.0529487], [-91.5849047, 34.0529426], [-91.5849282, 34.0529321], [-91.5849486, 34.0529177], [-91.5849648, 34.0529001], [-91.5849761, 34.05288], [-91.5849821, 34.0528584], [-91.584986, 34.0528391], [-91.5849586, 34.0528365], [-91.5849626, 34.0527776], [-91.5850165, 34.0527801], [-91.585048, 34.0527422], [-91.5850023, 34.0527142], [-91.5850112, 34.0527], [-91.5850146, 34.0526842], [-91.5850123, 34.0526683], [-91.5850043, 34.0526537], [-91.5849916, 34.0526416], [-91.5849751, 34.0526333], [-91.5849563, 34.0526293], [-91.584937, 34.0526301], [-91.5849188, 34.0526355], [-91.5849034, 34.0526452], [-91.5848945, 34.0526563], [-91.5848886, 34.0526535], [-91.5848739, 34.0526365], [-91.5848565, 34.05265], [-91.5848498, 34.0526521], [-91.5848437, 34.052642], [-91.5848305, 34.0526277], [-91.5848151, 34.0526198], [-91.5847957, 34.0526167], [-91.5847761, 34.0526187], [-91.5847581, 34.0526254], [-91.5847433, 34.0526363], [-91.5847332, 34.0526503], [-91.5847286, 34.0526662]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000350000004c8281316ce556c0634d1bc4bd0641404c998a436ce556c09389004cbe0641402248ef656ce556c010913fbdbe0641404c6e14596be556c09e037058bf064140e7a507aa6be556c0621399b9c00641405128b0a56ce556c0af3a17ebc0064140696a7ea16ce556c0d20ac2cbc2064140e674594c6ce556c0964e35c4c2064140c3fa9a406ce556c0607df266c30641409376fe486ce556c09648fd50c4064140f8df4a766ce556c0a799492fc5064140d4c1b0b26ce556c05f8b27ccc5064140457af6016de556c0a609db4fc60641402dab55606de556c06bd784b4c6064140da3631c96de556c059f6c9f6c6064140625f57386ee556c0f3e8a111c7064140b6e7e8a76ee556c0d06ee305c7064140b5711f146fe556c059c8b7d2c60641408560b0766fe556c04d34a37ac6064140d3b540cc6fe556c09570d701c6064140ea53331070e556c042ba336ec5064140449c983f70e556c0664e97c5c4064140b50fc35870e556c0d1a86510c40641408ba71e6970e556c09c397f6ec3064140e42032f66fe556c07ec4af58c30641408518f90670e556c00efb986ac1064140b4c70be970e556c097b0917fc1064140c6a52a6d71e556c03e0fa441c00641406da57cad70e556c07484c256bf064140ccf2d0d270e556c0e63fa4dfbe064140aeab13e170e556c00a021a5bbe0641407f106ed770e556c09904b9d5bd0641403d21e0b570e556c0b7c13f5bbd064140d29b9b8070e556c05e34bff5bc0641405bde663b70e556c01c171fb0bc064140b5858cec6fe556c0db27918ebc0641401a4e999b6fe556c082244795bc0641403234434f6fe556c0e78d93c2bc0641406e94ab0e6fe556c04c25f213bd0641400f4757e96ee556c0d5360f71bd064140683398d06ee556c08d429259bd0641402d32f0926ee556c0b709f7cabc0641409816f5496ee556c03411363cbd0641409e04db2d6ee556c06ac8d34dbd064140623145146ee556c0b1321af9bc06414003cde7dc6de556c08e2e2581bc0641403f2d509c6de556c0a00fe03ebc064140da95f14a6de556c09adcde24bc064140e03ebcf86ce556c03ad4a535bc0641408de43cad6ce556c02ef8d96dbc0641408783296f6ce556c08e8a49c9bc064140abb8cc446ce556c0f34fba3ebd0641404c8281316ce556c0634d1bc4bd064140",-91.58486522,34.05275122)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    pts=[(p[0],p[1]) for p in PTS]
    s.prism(pts,0,EAVE,mat='wall',cap='roof')
    # Stage 2: openings/features
    Sseg=((-8,-13.5),(10,-13.5))
    s.win(Sseg,0.5,2.2,0.2,3.2,'door')  # single entry only; window rhythm undocumented, not invented
    # Stage 3: materials/refinement
    s.cone(0,3,1.25,EAVE,TOTAL,mat='accent',seg=16)  # central metal spire, documented; height inferred
    s.steps(Sseg,0.5,w=3.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.5m inferred single tall volume; total 11.0m central spire inferred (no height in sources).',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
