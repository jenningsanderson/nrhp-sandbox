#!/usr/bin/env python3
"""Harrington--Smith Block (86003367), 18--52 Hanover St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1881 Harrington-Smith Block, Queen Anne red pressed brick, 200ft Hanover St facade, originally 4-story main block 50ft deep with ells 98ft to Derryfield Lane and central Opera House; west ell + opera house fire-demolished 1985, certified rehab; symmetrical south facade, 8 storefront bays, brick piers full height with copper caps, central entrance pavilion + 2 subordinate pavilions corbelled to gabled pediments with finials, cast-iron storefront cornice, corbelled brackets + sandstone string course between 3rd/4th, reticulated red/buff frieze, pressed-metal cornice, 3 upper stories of patterned fenestration. Photo 1 west+south viewed.
MATCH: Chosen e1cb0b71 1304.5m2 score90 dist0 point-in-footprint, 61.9m facade = 200ft, east ell surviving to north, demolished west ell/opera notch in outline; adjacent 14bebb19 is Old Post Office Block (86003364), rejected here. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003367"; NAME="Harrington--Smith Block"; GERS="e1cb0b71-6932-4a07-bb54-d96267a46ff0"
ANG=0; EAVE=15.5; TOTAL=17.3
WALL=[0.52, 0.25, 0.19, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.7, 0.62, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-71.46206838285714,42.99116010857143)
FOOTPRINTS=[
 {'gersId': 'e1cb0b71-6932-4a07-bb54-d96267a46ff0', 'version': 1, 'outline': [[-71.462412, 42.991158], [-71.4624413, 42.991158], [-71.462441, 42.9910137], [-71.4623417, 42.9910138], [-71.462063, 42.991014], [-71.4617711, 42.9910145], [-71.4616798, 42.9910146], [-71.4616804, 42.9912684], [-71.4616807, 42.9914141], [-71.4618043, 42.9914139], [-71.461804, 42.9912863], [-71.4618555, 42.9912863], [-71.4618554, 42.991226], [-71.4618553, 42.9912006], [-71.4619281, 42.9912005], [-71.461928, 42.9911431], [-71.4619623, 42.9911431], [-71.4619624, 42.9911695], [-71.4620223, 42.9911694], [-71.4620222, 42.991125], [-71.4620393, 42.9911096], [-71.4620637, 42.9911096], [-71.4620962, 42.9911095], [-71.4620963, 42.9911459], [-71.4621192, 42.9911459], [-71.4621271, 42.9911539], [-71.4621532, 42.991154], [-71.4621603, 42.9911458], [-71.4621864, 42.9911458], [-71.4621864, 42.9911519], [-71.4622565, 42.9911518], [-71.4622565, 42.9911582], [-71.4623647, 42.9911581], [-71.462376, 42.9911655], [-71.4624008, 42.9911655], [-71.462412, 42.991158]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000024000000ca51802898dd51c09a95ed43de7e454076f464a398dd51c09a95ed43de7e454017d522a298dd51c0a9b17389d97e4540ee44a40197dd51c03d714a8ad97e4540446cb07092dd51c067f0f78bd97e45403b2f5fa88ddd51c04fae2990d97e4540538e6e298cdd51c0e46d0091d97e454012cdf22b8cdd51c075c707e2e17e454071ec342d8cdd51c08a2540a8e67e4540bd699f338edd51c060a692a6e67e45405e4a5d328edd51c086bc2f78e27e454093fe5e0a8fdd51c086bc2f78e27e4540c99ef3098fdd51c0f2785a7ee07e4540fe3e88098fdd51c0466348a9df7e45409ea6e03a90dd51c0b1a371a8df7e4540d446753a90dd51c0fa13f0c6dd7e4540099f52ca90dd51c0fa13f0c6dd7e4540d4febdca90dd51c076a565a4de7e45407421fbc591dd51c0e1e58ea3de7e4540aac18fc591dd51c0be9f1a2fdd7e4540dfbd480d92dd51c03660ebaddc7e4540cd0aa07392dd51c03660ebaddc7e4540c7a6f0fb92dd51c0a1a014addc7e454091065cfc92dd51c041086ddedd7e4540a3b6685c93dd51c041086ddedd7e45401a468b7d93dd51c0c4e68821de7e454079ef03eb93dd51c059a65f22de7e45409c80cb0894dd51c0ac4896dddd7e4540fb29447694dd51c0ac4896dddd7e4540fb29447694dd51c023efc110de7e45404277499c95dd51c08e2feb0fde7e45404277499c95dd51c0c4149b45de7e4540ca541c6297dd51c02f55c444de7e4540249d819197dd51c035b6d782de7e45403b6986f997dd51c035b6d782de7e4540ca51802898dd51c09a95ed43de7e4540",-71.46206838285714,42.99116010857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-30.3,31.6,-16.2,-1.0,0,15.5)  # 4-story main block, facade south
    s.box(-30.5,31.8,-16.4,-0.8,15.5,15.85,mat='roof')
    s.walls(21.5,31.6,-1.0,28.1,0,13.5)  # surviving east ell
    s.box(21.3,31.8,-1.2,28.3,13.5,13.8,mat='roof')
    s.walls(-2.3,17.3,-1.0,7.3,0,9.0)  # central rear rehab block in opera-house notch
    s.walls(11.4,21.5,7.3,13.9,0,9.0)
    for u,w in ((0.65,4.6),(-23.5,3.2),(24.8,3.2)):  # entrance pavilions, slight projection
        s.walls(u-w/2,u+w/2,-16.75,-16.2,0,15.5)
        s.roof_gable(u-w/2,u+w/2,-16.9,-15.6,15.5,17.3 if w>4 else 16.7,axis='v',over=0.12)

    F=((-30.3,-16.2),(31.6,-16.2))
    for i in range(24):
        u=-28.6+i*2.55; t=(u+30.3)/61.9
        s.win(F,t,1.15,5.4,8.2,'arch'); s.win(F,t,1.15,9.2,11.9); s.win(F,t,1.05,12.9,15.0)
    for i in range(8):
        u=-26.4+i*7.55; t=(u+30.3)/61.9
        s.win(F,t,4.6,0.5,4.3)
    for u in (0.65,-23.5,24.8):
        s.win(F,(u+30.3)/61.9,2.0,0.15,4.2,'door')
    for seg in (((31.6,-16.2),(31.6,28.1)),((-30.3,-1.0),(-30.3,-16.2))):
        for t in (0.12,0.3,0.48,0.66,0.84):
            s.win(seg,t,1.05,5.5,8.1,'arch'); s.win(seg,t,1.05,9.3,11.8); s.win(seg,t,1.0,12.9,14.9)

    for h0,h1 in ((4.7,5.1),(12.35,12.75),(14.95,15.5)):
        s.band(-30.3,31.6,-16.2,-1.0,h0,h1,mat='trim',off=0.13)
    s.brackets(((-30.3,-16.5),(31.6,-16.5)),15.45,n=40)
    for i in range(9):
        u=-30.1+i*7.7; s.box(u-0.4,u+0.4,-16.55,-16.1,0,15.5,mat='wall')  # full-height piers
        s.box(u-0.5,u+0.5,-16.6,-16.05,15.5,15.95,mat='accent')  # copper caps
    s.cone(0.65,-16.3,0.16,17.3,18.1)  # central finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.5m/total 17.3m central pediment (finial 18.1m), 4 stories from photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
