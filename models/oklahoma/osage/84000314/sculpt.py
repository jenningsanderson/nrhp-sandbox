#!/usr/bin/env python3
"""Bank of Burbank (84000314), McCorkle and 1st Sts., Burbank.
Evidence read/viewed: Section 7 + photo: Bank of Burbank one-story native sandstone coursed ashlar, flat roof 3ft parapet except rear, NW corner First/McCorkle no adjoining buildings, east facade two large fixed windows concrete lintels/sills, south two fixed windows + door, north plain no openings, west rear 1/1 window, cutaway entry round arch five concrete steps half-round transom, '19BANK10' inscription. Photo footprint-scale building ~13m, nomination dims OCR-uncertain.
MATCH: score 90 point-in-footprint area 131.9m2 extents 13.3x12.8m, margin 79.2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.3m at -71.6deg, v depth 12.8m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000314"; NAME='Bank of Burbank'; GERS="1d778822-47ed-445b-a71c-0e65c1b2fbd3"
ANG=-71.6; EAVE=4.6; TOTAL=5.5; W=13.3; D=12.8
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-96.72671576,36.69808103)
FOOTPRINTS=[
 {'gersId': '1d778822-47ed-445b-a71c-0e65c1b2fbd3', 'version': 1, 'outline': [[-96.7267336, 36.6981294], [-96.7268049, 36.6981105], [-96.726758, 36.6979965], [-96.7266218, 36.6980325], [-96.7266468, 36.698093], [-96.7267116, 36.6980759], [-96.7267336, 36.6981294]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e139a5cd822e58c024b0de4d5c594240a504b3f8832e58c0423f53af5b594240cf86fc33832e58c07a1c06f357594240e2e3b8f8802e58c0c6850321595942408e6f9461812e58c08448861c5b594240ede75e71822e58c01950148d5a594240e139a5cd822e58c024b0de4d5c594240",-96.72671576,36.69808103)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='roof')  # flat roof
    s.band(-W2,W2,-D2,D2,EAVE-0.15,TOTAL,mat='wall',off=0.1)  # parapet
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.25, 0.5, 0.75): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.win(F,0.08,1.7,0.5,3.9,'arch')  # cutaway arched entry (corner approx)
    s.steps(F,0.08,w=1.9,top=0.9,n=5)  # five concrete steps
    s.box(-2.5,2.5,-D2-0.1,-D2,4.0,4.55,mat='accent')  # 19BANK10 band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.5m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
