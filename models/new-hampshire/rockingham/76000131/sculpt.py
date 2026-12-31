#!/usr/bin/env python3
"""Gilman Garrison House (76000131), 12 Water St., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
Two-story T-shaped log garrison house: earliest rectangular garrison stem E-W medium gable parallel Water St, gabled east end on Clifford; north wing N-S gable with hipped north end, south wing same orientation, wings five bays together; 1-story 2-bay hip addition west of north wing, 2-story lean-to porch south wing rear; red clapboard (south garrison unpainted), asphalt roofs, granite/fieldstone foundation, four brick chimneys, 5-bay north garrison facade central paneled door, yellow surrounds/cornice. Photo: dark red, shutters, three chimneys visible.
MATCH: confident: top 198109f6 named 'Gilman Garrison House' score61.6 dist3.4 area251.1, T footprint matches text.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 61deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000131"; NAME="Gilman Garrison House"; GERS="198109f6-a7e2-4cb8-8cbc-f7de4ae26263"
ANG=61; EAVE=6.2; TOTAL=9.0
WALL=[0.48, 0.16, 0.13, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.72, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-70.944727305,42.980689290)
FOOTPRINTS=[
 {'gersId': '198109f6-a7e2-4cb8-8cbc-f7de4ae26263', 'version': 2, 'outline': [[-70.9446332, 42.9805872], [-70.9445898, 42.9806438], [-70.9446519, 42.9806693], [-70.9446613, 42.9806732], [-70.9446694, 42.9806765], [-70.9447178, 42.9806964], [-70.9446955, 42.9807255], [-70.9446708, 42.9807578], [-70.9446647, 42.9807657], [-70.9447369, 42.9807954], [-70.9447583, 42.9807675], [-70.9447638, 42.9807697], [-70.9447692, 42.980772], [-70.9448007, 42.9807309], [-70.9447898, 42.9807264], [-70.9448759, 42.9806142], [-70.9447961, 42.9805814], [-70.9447809, 42.9806011], [-70.9447737, 42.9805981], [-70.9447464, 42.9806337], [-70.9446332, 42.9805872]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000d02dcfde74bc51c02870a1e1837d4540a7c8c62874bc51c039036dbc857d4540ac263e2d75bc51c07ad85592867d45400053ab5475bc51c026080db3867d45400ba2a47675bc51c056babbce867d4540bebca54176bc51c008a7aa75877d45406a4b1de475bc51c0376dc669887d45401ddf837c75bc51c00126ba78897d4540e20bee6275bc51c0ef44ffba897d4540c334c29176bc51c09b8823b48a7d4540f94784eb76bc51c066bd18ca897d454076dc950277bc51c031348ddc897d454028113c1977bc51c0906ad8ef897d45403aef5a9d77bc51c09cd61297887d45400a26a36f77bc51c073295371887d4540d451c4d878bc51c0217f1fc4847d4540dbb80f8a77bc51c06f08fab0837d4540abd84e4a77bc51c0f8753b56847d4540bde71b2c77bc51c08702113d847d4540e1c09ab976bc51c0806db367857d4540d02dcfde74bc51c02870a1e1837d4540",-70.944727305,42.980689290)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: brick chimneys (wall=dark-red, accent stays yellow for
    # surrounds/cornice), north wing hipped end, 1-story hip addition,
    # 2-story lean-to porch, dark shutters.
    s.walls(-13,1,-1.5,6.6,0,6.2); s.roof_gable(-13,1,-1.5,6.6,6.2,9.0,axis='u',over=0.3)
    s.walls(1,9.9,-0.4,6.4,0,6.0); s.roof_hip(1,9.9,-0.4,6.4,6.0,8.6,3.0,over=0.3)  # hipped north end
    s.walls(-6,1,-12.2,-1.5,0,5.8); s.roof_gable(-6,1,-12.2,-1.5,5.8,8.4,axis='v',over=0.3)
    # 1-story 2-bay hip addition west of north wing (footprint strip v>6.4)
    s.walls(1.2,6.2,6.4,7.45,0,3.0); s.roof_hip(1.2,6.2,6.4,7.45,3.0,3.9,1.6,over=0.18)
    for t in (0.28,0.72): s.win(((1.2,7.45),(6.2,7.45)),t,0.8,0.9,2.5)
    # 2-story lean-to porch on south wing rear (E face): open posts,
    # shed roof, upper rail; porch sits outside footprint, as documented
    s.box(1.0,3.1,-11.2,-4.2,0,0.25,mat='trim')
    for v in (-11.0,-7.7,-4.4): s.column(2.95,v,0.25,5.4,0.09)
    s.roof_shed_u(1.0,3.25,-11.4,-4.0,5.9,5.3,over=0.15)
    s.box(1.0,3.1,-11.2,-4.2,2.85,3.05,mat='trim')
    s.rail(((3.05,-11.2),(3.05,-4.2)),3.05,3.95,n=10)
    F=((-13,6.6),(1,6.6)); Bk=((1,-1.5),(-13,-1.5)); Lf=((-13,-1.5),(-13,6.6))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.9,1.0,3.0); s.win(F,t,0.9,3.9,5.8)
    s.win(F,0.5,1.1,0.6,3.0,'door'); s.win(F,0.5,0.9,3.9,5.8)
    for u in (-11.32,-8.66,-3.34,-0.68):
        for h0,h1 in ((1.0,3.0),(3.9,5.8)):
            s.box(u-0.65,u-0.47,6.6,6.74,h0,h1,mat='roof'); s.box(u+0.47,u+0.65,6.6,6.74,h0,h1,mat='roof')
    for t in (0.25,0.55,0.85): s.win(Lf,t,0.85,1.0,3.0); s.win(Lf,t,0.85,3.9,5.8); s.win(Bk,t,0.85,1.0,3.0)
    for t in (0.25,0.6): s.win(((9.9,-0.4),(9.9,6.4)),t,0.85,1.0,3.0); s.win(((9.9,-0.4),(9.9,6.4)),t,0.85,3.8,5.6)
    for t in (0.2,0.5,0.8): s.win(((1,-12.2),(1,-1.5)),t,0.85,1.0,3.0); s.win(((1,-12.2),(1,-1.5)),t,0.85,3.7,5.5)
    s.band(-13,1,-1.5,6.6,5.85,6.2,mat='accent',off=0.09); s.band(-13,1,-1.5,6.6,0,0.6,mat='trim',off=0.06)
    s.chimney(-9,2.5,7.6,10.0,w=0.95,mat='wall'); s.chimney(-3,2.5,7.6,10.0,w=0.95,mat='wall')
    s.chimney(5.5,3,7.4,9.8,w=0.9,mat='wall'); s.chimney(-2.5,-10.5,7.2,9.6,w=0.9,mat='wall')
    s.steps(F,0.5,w=1.7,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
