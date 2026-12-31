#!/usr/bin/env python3
"""McClintock House (82000857), 43 Magnolia, Marianna, Arkansas.
Evidence: c.1912 Charles L. Thompson bungalow, weatherboard, low sweeping gable/hip roof enclosing full-length front porch on paired box columns over low brick balustrade with brick corner piers, broad dormer with long multi-paned casement group and low clipped gable, symmetrical window groups, front door set to one side. Photo in Text PDF viewed.
MATCH: 4d943c67 score 90.0 point-in-footprint but 356.4m2 / 28.9x19.5m is oversize for this small bungalow - likely merged with neighbour/yard structures. Modelled house massing (16x13m) centred in footprint frame; footprint_problem merged/oversize flagged. Identity of point confident, footprint fit held.
Frame: u width 28.9m at 0deg, v depth 19.5m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82000857"; NAME="McClintock House"; GERS="4d943c67-ce06-482a-8ab9-60ac80140536"
ANG=0; EAVE=3.6; TOTAL=6.4; W=28.9; D=19.5
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.45, 0.28, 0.22, 1]; TEXTURE="weatherboard"
ANCHOR=(-90.76048558,34.77503560)
FOOTPRINTS=[
 {'gersId': '4d943c67-ce06-482a-8ab9-60ac80140536', 'version': 4, 'outline': [[-90.7605293, 34.7749388], [-90.7602905, 34.7749398], [-90.7602912, 34.7750565], [-90.7605139, 34.7750556], [-90.7605142, 34.7751151], [-90.7606081, 34.7751147], [-90.7606076, 34.775032], [-90.7605298, 34.7750323], [-90.7605293, 34.7749388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000096c91583acb056c06433d13131634140683d7c99a8b056c034af343a31634140f1db6b9ca8b056c0af06280d35634140d2297e42acb056c0744a9b05356341403149c043acb056c06191baf836634140a7a498cdadb056c00e935ff536634140b3c57fcbadb056c03fada23f346341408aa82e85acb056c0fdeb26423463414096c91583acb056c06433d13131634140",-90.76048558,34.77503560)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8,8,-6.5,4.0,0,3.6); s.roof_hip(-8,8,-6.5,6.5,3.6,6.4,4.6,over=0.55)
    F=((-8,4.0),(8,4.0))
    for t in (0.18,0.34,0.66,0.82): s.win(F,t,1.25,0.9,2.9)
    s.win(F,0.5,1.15,0.2,2.9,'door')
    for seg in (((8,-6.5),(8,4.0)),((-8,4.0),(-8,-6.5))):
     for t in (0.3,0.55,0.8): s.win(seg,t,1.05,1.0,2.8)
    s.win(((8,-6.5),(-8,-6.5)),0.4,1.1,0.2,2.8,'door'); s.win(((8,-6.5),(-8,-6.5)),0.65,1.1,1.0,2.8)
    s.box(-8,8,4.0,6.5,0,0.55,mat='accent')
    for u in (-7.6,-3.8,3.8,7.6):
     s.box(u-0.42,u+0.42,5.95,6.45,0,3.55,mat='accent')
    for u in (-1.15,-0.55,0.55,1.15): s.box(u-0.16,u+0.16,6.05,6.38,0.55,3.55,mat='trim')
    s.rail(((-7.2,6.42),(-1.5,6.42)),0.55,1.25,n=11); s.rail(((1.5,6.42),(7.2,6.42)),0.55,1.25,n=11)
    s.walls(-3.4,3.4,2.2,5.4,4.35,5.75,sides='NEW'); s.roof_gable(-3.4,3.4,2.2,5.4,5.75,6.55,axis='v',over=0.3)
    for t in (0.2,0.38,0.5,0.62,0.8): s.win(((-3.4,5.4),(3.4,5.4)),t,0.8,4.65,5.55)
    s.steps(((-8,6.5),(8,6.5)),0.5,w=2.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
