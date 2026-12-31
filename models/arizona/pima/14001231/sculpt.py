#!/usr/bin/env python3
"""Shrine of Santa Rita in the Desert (14001231), 13260 E. Colossal Cave Rd., Vail.
Evidence: 1935 Mission/Spanish Colonial Revival lime-plaster adobe (now white), red clay tile gable, NW bell tower with bronze bell+cross, arched tripartite lancet windows sides, large south tripartite, rose windows, north double doors, pilasters/buttresses, side rooms at altar end, east chimney. Section 7 read.
MATCH: identity_held: point-in merged 1599m2 footprint incl rectory/new church; shrunk to documented nave 36x27ft+altar rooms at anchor. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 11m at 90deg, v depth 8.2m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14001231"; NAME="Shrine of Santa Rita in the Desert"; GERS="a7d0e788-c061-4d33-badb-7cf9b3b4dfda"
ANG=90; EAVE=4.2; TOTAL=8.2; W=11; D=8.2
WALL=[0.93, 0.9, 0.84, 1]; ROOF=[0.64, 0.32, 0.22, 1]; ACCENT=[0.11, 0.16, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.71156478,32.04974154)
FOOTPRINTS=[{'gersId': 'a7d0e788-c061-4d33-badb-7cf9b3b4dfda', 'version': 2, 'outline': [[-110.7117185, 32.0496647], [-110.7117177, 32.0495461], [-110.7115013, 32.0495471], [-110.7115008, 32.0496595], [-110.7115008, 32.0496707], [-110.711501, 32.0497154], [-110.71138, 32.0497158], [-110.7113211, 32.0497172], [-110.711323, 32.0500103], [-110.7113742, 32.0500101], [-110.7117397, 32.0500083], [-110.7117376, 32.0498149], [-110.7117378, 32.0497271], [-110.7116325, 32.0497276], [-110.711632, 32.0496652], [-110.7117185, 32.0496647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000535dc0cb8cad5bc00122b3695b064040ff5e65c88cad5bc07a92cf8657064040efa3bf3c89ad5bc04a0e338f57064040fbc4a63a89ad5bc0c537143e5b064040fbc4a63a89ad5bc0e308089c5b06404090847d3b89ad5bc0c48d00135d064040d3c1fa3f87ad5bc0188c5b165d0640401b5def4886ad5bc03c061a225d0640402079e75086ad5bc0487bcdbc66064040f60da72787ad5bc01ffc1fbb66064040f3b0ab248dad5bc0a88306ac6606404059d5dc1b8dad5bc0402dab5560064040ed94b31c8dad5bc0ca1c26755d06404053910a638bad5bc0b2da57795d0640405fb2f1608bad5bc0e9dfe46d5b064040535dc0cb8cad5bc00122b3695b064040",-110.71156478,32.04974154)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # documented nave 36x27 ft = 11x8.2 m; tower total 8.2 m incl cross
    s.walls(-5.5,5.5,-4.1,4.1,0,4.2)
    s.walls(-8.2,-5.5,-4.1,-1.2,0,3.4); s.walls(-8.2,-5.5,1.2,4.1,0,3.4)  # altar rooms, west end
    s.roof_gable(-5.5,5.5,-4.1,4.1,4.2,6.3,axis='u',over=0.45)
    s.roof_gable(-8.2,-5.5,-4.1,-1.2,3.4,4.7,axis='u',over=0.3)
    s.roof_gable(-8.2,-5.5,1.2,4.1,3.4,4.7,axis='u',over=0.3)
    s.walls(4.2,6.8,2.2,4.8,0,6.9)  # NW/front bell tower
    s.pyramid(5.5,3.5,1.55,1.55,6.9,7.85,mat='roof')
    # tripartite lancets: three narrow gothic lights per bay, both sides
    for cu in (-3.4,0,3.0):
        for dx in (-0.75,0,0.75):
            s.win(((-5.5,4.1),(5.5,4.1)),(cu+dx+5.5)/11,0.55,1.3,3.9,'gothic')
            s.win(((5.5,-4.1),(-5.5,-4.1)),1-(cu+dx+5.5)/11,0.55,1.3,3.9,'gothic')
    s.win(Rt,0.5,1.7,0.15,3.2,'door'); s.win(Rt,0.5,1.15,4.55,5.7,'disc')  # rose window
    s.win(((-5.5,-1.2),(-5.5,1.2)),0.5,1.6,1.2,3.8,'gothic')
    # bell openings with bronze bell (roof-mat cone) visible in arch
    s.win(((4.2,4.8),(6.8,4.8)),0.5,1.35,5.3,6.75,'arch')
    s.win(((6.8,2.2),(6.8,4.8)),0.5,1.35,5.3,6.75,'arch')
    s.cone(5.5,4.82,0.42,5.55,6.35,mat='roof',seg=12)
    for u in (-4.6,-1.7,1.5):  # stepped buttresses
        for sgn in (1,-1):
            s.box(u-0.38,u+0.38,sgn*4.1,sgn*4.75,0,2.6,mat='wall')
            s.box(u-0.32,u+0.32,sgn*4.1,sgn*4.5,2.6,3.6,mat='wall')
    s.chimney(-7,-2.6,3.8,5.4,0.85)
    s.column(5.5,3.5,7.8,8.2,0.05,mat='accent'); s.box(5.18,5.82,3.43,3.57,7.98,8.1,mat='accent')
    s.band(-5.5,5.5,-4.1,4.1,3.85,4.2,mat='trim',off=0.07)
    s.steps(Rt,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.2m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
