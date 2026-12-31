#!/usr/bin/env python3
"""Bullion Plaza School (00001591), 1000 Plaza Ave., Miami.
Evidence: 1923 Neo-Classical Revival reinforced-concrete school, central block higher parapet projecting with monumental Ionic portico/pediment and broad steps, lower wings, cornices, raised panels and circular emblems between bays, divided-light windows five per bay, flat/asphalt roof behind parapet. Photos viewed.
MATCH: Exact-name candidate 145.8m from offset NRHP point, area 2639.7m2; name convergence decisive, point evidently misplaced. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 70m at 116.5deg, v depth 45m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001591"; NAME="Bullion Plaza School"; GERS="9e1adce4-2d6e-4cb8-99a8-b2b4f2bd575a"
ANG=116.5; EAVE=8.0; TOTAL=11.6; W=70; D=45
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.3, 0.35, 0.4, 1]; TEXTURE="concrete"
ANCHOR=(-110.87952654,33.3940029)
FOOTPRINTS=[{'gersId':'9e1adce4-2d6e-4cb8-99a8-b2b4f2bd575a','version':2,'outline':[[-110.8796817, 33.3942354], [-110.8799571, 33.3942297], [-110.8799469, 33.3938897], [-110.8796714, 33.3938955], [-110.8796731, 33.3939516], [-110.8796077, 33.3939529], [-110.8796058, 33.3938929], [-110.8794245, 33.3935866], [-110.8792477, 33.3936592], [-110.8794066, 33.3939163], [-110.8793853, 33.3939166], [-110.8793859, 33.3939358], [-110.87939, 33.3939357], [-110.8793933, 33.3940447], [-110.8793885, 33.3940448], [-110.879389, 33.3940622], [-110.8794057, 33.3940619], [-110.8792762, 33.3943295], [-110.8794552, 33.3943939], [-110.8796093, 33.3940811], [-110.8796076, 33.3940247], [-110.8796753, 33.3940232], [-110.8796817, 33.3942354]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000f11879b44cb85bc076f63a4e76b240408398953751b85bc0524e6a1e76b24040dc6dcd0c51b85bc09add49fa6ab24040808e45894cb85bc05245f12a6bb24040f1ea66904cb85bc07b1a8b016db24040d333187e4bb85bc00ad5720c6db24040cd1720764bb85bc034d021156bb2404046b3b27d48b85bc06992b30b61b240405325259845b85bc080e2b66c63b24040bdb89e3248b85bc040ee6cd96bb24040520548d947b85bc0fe2cf1db6bb240401144ccdb47b85bc09fdc007d6cb240407c9bfeec47b85bc00a1d2a7c6cb2404094f4d5fa47b85bc0c1d4850e70b24040a0feb3e647b85bc056945c0f70b2404094ddcce847b85bc07fcb52a170b24040a05ad82e48b85bc0c08cce9e70b24040adc9ae0f46b85bc08c2c996379b24040049376fe48b85bc0f61ed37f7bb240407a30ce844bb85bc0613cde3f71b2404009d4ac7d4bb85bc07a28c0666fb240405626a1994cb85bc0c1ee2a5a6fb24040f11879b44cb85bc076f63a4e76b24040",-110.87952654,33.3940029)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: lower wings + higher projecting central block (not uniform slab)
    for u0,u1 in ((-W2,-11),(11,W2)):
        s.walls(u0,u1,-16,16,0,EAVE)
        s.box(u0,u1,-16,16,EAVE-0.1,EAVE+0.3,mat='roof')
        s.band(u0,u1,-16,16,EAVE-0.65,EAVE-0.2,mat='trim',off=0.09)  # cornice
    s.walls(-11,11,-16,19,0,10.4)  # central block projects to front
    s.box(-11,11,-16,19,10.3,10.7,mat='roof')
    s.band(-11,11,-16,19,9.7,10.3,mat='trim',off=0.1)
    # five-per-bay divided-light front windows on wings, two floors
    Fw1=((-W2,16),(-11,16)); Fw2=((11,16),(W2,16))
    for seg in (Fw1,Fw2):
        for bay in range(4):
            bc=(bay+0.5)/4
            for k in range(5):
                t=bc+(k-2)*0.028
                s.win(seg,t,0.42,1.0,3.6,'rect'); s.win(seg,t,0.42,4.9,7.4,'rect')
            # raised panel + circular emblem between bays
            if bay<3:
                u=seg[0][0]+(seg[1][0]-seg[0][0])*(bay+1)/4
                s.box(u-0.55,u+0.55,15.95,16.12,4.05,4.75,mat='trim')
                s.win(((u-0.4,16.14),(u+0.4,16.14)),0.5,0.55,4.12,4.68,'disc',mat='accent')
    for seg in (Lf,Rt):
        for t in (0.2,0.4,0.6,0.8):
            s.win(seg,t,1.4,1.0,3.6,'rect'); s.win(seg,t,1.4,4.9,7.4,'rect')
    # monumental Ionic portico: tall columns, entablature, pediment, broad steps
    [s.column(u,21.7,0.5,9.3,0.42) for u in (-7.5,-4.5,-1.5,1.5,4.5,7.5)]
    [s.box(u-0.55,u+0.55,21.15,22.25,9.3,9.75,mat='trim') for u in (-7.5,-4.5,-1.5,1.5,4.5,7.5)]  # capitals
    s.box(-8.6,8.6,18.8,22.4,9.75,10.35,mat='trim')   # entablature
    s.roof_gable(-8.6,8.6,18.8,22.4,10.35,11.6,axis='v',over=0.15)  # pediment gable to front
    s.box(-8.6,8.6,18.8,22.4,0.15,0.5,mat='trim')
    Fc=((-11,19),(11,19))
    s.win(Fc,0.5,2.6,0.5,4.2,'door')
    for t in (0.18,0.82):
        s.win(Fc,t,1.5,1.0,3.8,'rect'); s.win(Fc,t,1.5,5.4,8.6,'rect')
    s.steps(((-8.6,22.4),(8.6,22.4)),0.5,w=14.0,top=0.5,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 11.6m after stage-5 fix; nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
