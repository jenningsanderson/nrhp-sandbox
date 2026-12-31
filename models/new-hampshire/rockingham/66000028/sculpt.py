#!/usr/bin/env python3
""" MacPheadris--Warner House (66000028), Chapel and Daniel Sts., Portsmouth.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1718-23 MacPheadris-Warner, 2.5-story brick Flemish bond 15in walls, belt course, modillion cornice slightly overhanging eaves, main doorway segmental pediment Corinthian pilasters, west pair brick chimneys joined parapet above roofline, single east stack, low gambrel (replaced parallel gables) balustrade at break + cupola, center-hall plan, scullery wing north. Photo viewed: west/front brick elevation, 5 bays, gambrel, cupola, end chimneys.
MATCH: confident: top score92.8 dist2.2 area218.2; L footprint main block + north scullery wing; second 144.3 NW neighbour rejected by score/distance. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -68deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="66000028"; NAME="MacPheadris--Warner House"; GERS="2c972dff-7647-49ff-953a-5956ce6ce9c3"
ANG=-68; EAVE=7.2; TOTAL=10.5
WALL=[0.47, 0.25, 0.19, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"  # deeper brick (stage5)
ANCHOR=(-70.7548947250,43.0779246625)
FOOTPRINTS=[{'gersId': '2c972dff-7647-49ff-953a-5956ce6ce9c3', 'version': 2, 'outline': [[-70.7550227, 43.0779907], [-70.7549404, 43.0778367], [-70.754862, 43.077859], [-70.7548298, 43.0778682], [-70.7547619, 43.0778875], [-70.7548187, 43.0779937], [-70.7549484, 43.0779568], [-70.7549739, 43.0780047], [-70.7550227, 43.0779907]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000350fbb4a52b051c032f26899fb894540771b8af150b051c0db76908df689454090bfb4a84fb051c08159a148f7894540f542a6214fb051c0fe32ce95f78945401431db044eb051c034a2b437f889454031ba17f34eb051c0a36593b2fb894540b90a181351b051c01b40097dfa89454059750c7e51b051c097b7d90efc894540350fbb4a52b051c032f26899fb894540",-70.7548947250,43.0779246625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-10.5,7.7,-7.0,1.8,0,EAVE)
    # low gambrel (stage5, was hip): steep lower slope to break at 8.9, shallow upper slope to ridge
    s.roof_gable(-10.5,7.7,-7.0,1.8,EAVE,8.9,axis='u',over=0.4)
    s.roof_gable(-10.5,7.7,-5.55,0.35,8.88,9.7,axis='u',over=0.1,gable='roof')
    s.walls(-4.7,7.8,1.8,8.4,0,5.8)
    s.roof_gable(-4.7,7.8,1.8,8.4,5.8,8.0,axis='u',over=0.3)
    s.box(-2.6,0.2,-3.9,-1.3,9.55,9.85,mat='trim')
    s.cyl(-1.2,-2.6,1.15,9.85,10.15,mat='wall',seg=8)
    s.cone(-1.2,-2.6,1.4,10.15,10.5,mat='roof',seg=8)

    F=((-10.5,-7.0),(7.7,-7.0)); Bk=((7.7,8.4),(-4.7,8.4)); E=((7.7,-7.0),(7.7,8.4)); W=((-10.5,1.8),(-10.5,-7.0))
    s.win(F,0.5,1.35,0.4,3.0,'door')  # centre door, regular 5-bay centre-hall facade (stage5)
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,1.0,1.0,3.4); s.win(F,t,1.0,4.1,6.5)  # flat/segmental openings, not full arches
    s.win(F,0.5,1.0,4.1,6.5)
    for t in (0.2,0.5,0.8):
        s.win(E,t,1.0,1.0,3.3); s.win(E,t,1.0,4.1,6.4); s.win(Bk,t,1.0,1.0,3.2)
    for t in (0.3,0.7): s.win(W,t,1.0,1.0,3.3); s.win(W,t,1.0,4.1,6.4)

    s.band(-10.5,7.7,-7.0,1.8,3.65,3.95,mat='trim',off=0.09)
    s.band(-10.5,7.7,-7.0,1.8,6.8,7.2,mat='trim',off=0.1)
    s.brackets(((-10.5,-7.35),(7.7,-7.35)),7.15,n=14)
    s.box(-2.75,-0.05,-7.45,-7.0,3.15,3.55,mat='trim')  # segmental pediment over centre door
    s.chimney(-9.6,-4.6,7.0,10.2,w=1.0,mat='wall'); s.chimney(-9.6,-0.6,7.0,10.2,w=1.0,mat='wall')
    s.box(-10.15,-9.05,-4.6,-0.6,9.2,10.2,mat='wall')
    s.chimney(6.8,-2.6,7.0,10.0,w=1.0,mat='wall')
    s.rail(((-9.8,-5.5),(7.0,-5.5)),8.9,9.45,n=18); s.rail(((-9.8,0.3),(7.0,0.3)),8.9,9.45,n=18)  # balustrade at gambrel break
    s.steps(F,0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.5m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
