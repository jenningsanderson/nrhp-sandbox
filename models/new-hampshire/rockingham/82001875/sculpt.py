#!/usr/bin/env python3
"""Adams Memorial Building (82001875), West Broadway, Derry.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. Flat-roofed brick 2 stories over architectural basement, 3-bay south facade, central projecting pavilion with stilted arch, paired Tuscan columns, granite steps, 2/2 windows + bull's-eyes above, flanking bays broad arched 2nd-floor windows, modillioned cornice, panelled parapet, triangular pediment; east 1-story vestibule/porte-cochere wing; west semicircular 1st-story projection; rear chimney. Photo 1 viewed.
MATCH: Chosen named 'Adams Memorial Building' 628df82c score115 point-in-footprint 499.7m2. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 36.0deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="82001875"; NAME="Adams Memorial Building"; GERS="628df82c-7852-484f-b95f-b36a52faf0ef"
ANG=36.0; EAVE=11.0; TOTAL=12.4
WALL=[0.42, 0.19, 0.15, 1]  # stage-5: red-brown brick, not pale tan
ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-71.328343971,42.880172824)
FOOTPRINTS=[{'gersId': '628df82c-7852-484f-b95f-b36a52faf0ef', 'version': 2, 'outline': [[-71.3283195, 42.880333], [-71.3284833, 42.8802451], [-71.3284075, 42.8801692], [-71.328418, 42.8801627], [-71.3284217, 42.880154], [-71.3284217, 42.880142], [-71.3284169, 42.8801318], [-71.328409, 42.8801253], [-71.3283968, 42.8801188], [-71.3283836, 42.8801162], [-71.3283716, 42.8801164], [-71.328356, 42.8801176], [-71.3282899, 42.8800514], [-71.3280775, 42.8801653], [-71.3281532, 42.8802411], [-71.3282018, 42.8802151], [-71.3283195, 42.880333]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000e7c8ca2f03d551c0774b72c0ae7045400fb2d1de05d551c06d7b16dfab704540b610e4a004d551c026796462a9704540bc5aeecc04d551c05cd4dd2ba9704540fe3273dc04d551c0c7b8e2e2a8704540fe3273dc04d551c003eb387ea8704540093d51c804d551c0b695a828a870454092ad2ea704d551c0ecf021f2a77045401b07037404d551c0214c9bbba7704540bca2a53c04d551c004d7cba5a7704540dabb500a04d551c02d5679a7a7704540815ce2c803d551c027518ab1a7704540db06a4b302d551c046e63686a57045406c43c538ffd451c07a49ad41a9704540fa84477600d551c02b8c88bdab704540415f1f4201d551c002f96de3aa704540e7c8ca2f03d551c0774b72c0ae704540",-71.328343971,42.880172824)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-4.5,12.0,-3.0,13.2,0,EAVE)  # main block, front v=-3
    # stage-5: small attached east vestibule/porte-cochere at SE corner only
    # (was a detached-looking block to v=-13.5; modelled at nomination scale
    # inside the footprint's front strip, which is not built out)
    s.walls(12.0,15.4,-6.8,-3.0,0,4.4)
    s.box(11.8,15.7,-7.1,-2.8,4.4,4.85,mat='trim')
    for u in (12.4,15.0): s.column(u,-6.9,0.2,4.4,0.16)  # porte-cochere posts
    s.cyl(-5.6,-0.9,1.9,0,4.2)  # west semicircular projection (in footprint bulge)
    s.band(-4.5,12.0,-3.0,13.2,EAVE,EAVE+0.5,mat='trim',off=0.18)  # panelled parapet rim
    s.box(-4.1,11.6,-2.6,12.8,EAVE-0.15,EAVE+0.12,mat='roof')  # inset flat roof, not pale slab
    for u in (-3.0,0.2,7.3,10.6): s.box(u-0.5,u+0.5,-3.35,-3.05,EAVE,EAVE+0.5,mat='wall')  # parapet panels
#STAGE2
    F=((-4.5,-3.0),(12.0,-3.0))
    s.win(F,0.5,3.2,1.2,5.6,'arch')  # pavilion arch + recessed door
    s.win(F,0.5,1.7,1.0,3.8,'door')
    for du in (-2.6,-1.9,1.9,2.6): s.column(3.75+du,-3.9,1.0,5.9,0.2)
    s.box(0.6,6.9,-4.3,-3.0,5.9,6.5,mat='trim')
    s.steps(F,0.5,w=3.6,top=1.1,n=5)
    for u in (2.4,5.1):
        s.win(F,(u+4.5)/16.5,1.15,6.9,9.2,'rect'); s.win(F,(u+4.5)/16.5,0.75,9.7,10.5,'disc')
    for u in (-2.2,9.7):  # flanking bays
        s.win(F,(u+4.5)/16.5,2.6,6.7,10.0,'arch')
        s.win(F,(u-1.1+4.5)/16.5,1.0,2.2,4.8,'rect'); s.win(F,(u+1.1+4.5)/16.5,1.0,2.2,4.8,'rect')
    s.win(((12.0,-6.8),(15.4,-6.8)),0.5,1.9,0.6,3.5,'arch')  # vestibule front
    s.win(((15.4,-6.8),(15.4,-3.0)),0.5,1.2,1.2,3.4,'arch')
    for seg in [((-4.5,-3.0),(-4.5,13.2)),((12.0,13.2),(12.0,-3.0))]:
        for t in (0.25,0.55,0.85):
            s.win(seg,t,2.2,6.7,9.8,'arch'); s.win(seg,t,1.0,2.2,4.8,'rect')
    for t in (0.3,0.6): s.win(((-4.5,13.2),(12.0,13.2)),t,1.1,2.2,4.8,'rect')
#STAGE3
    s.band(-4.5,12.0,-3.0,13.2,5.9,6.35,mat='trim',off=0.1)
    s.band(-4.5,12.0,-3.0,13.2,10.55,11.0,mat='trim',off=0.12)
    s.roof_gable(0.1,7.4,-3.75,-2.55,EAVE+0.5,TOTAL,axis='v',over=0.12,gable='trim')  # triangular pediment, gable to front
    s.box(0.1,7.4,-3.8,-3.55,EAVE+0.28,EAVE+0.52,mat='trim')  # pediment entablature
    s.chimney(3.75,12.4,EAVE,13.2,1.4,mat='wall')
    for u in (-4.5,0.2,7.3,12.0): s.box(u-0.35,u+0.35,-3.25,-2.95,0,EAVE,mat='wall')  # pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.4m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
