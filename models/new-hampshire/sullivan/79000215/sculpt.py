#!/usr/bin/env python3
"""Rossiter, William, House (79000215), 11 Mulberry St., Claremont.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. Three connected buildings: c.1813 Federal I-house one room deep, 2.5 stories, five bays, roof altered Greek Revival to monumental tetrastyle Doric portico two stories with full entablature over southeast elevation, eight-panel door with sidelights/transom/fluted pilasters, 12/12 sash (lower replaced 12/1), two chimneys behind ridge, asphalt shingles; Greek Revival ell on northwest, four rooms square two stories central stove chimney, smaller stairwell/porch addition; early-20th-c. two-stall garage. Photos front SE, front+SW, rear NW+NE viewed (garage west, ell centre, main east, rear sunporch).
MATCH: Chosen b9771f8d nearest (6.9m,269.6m2,score33.1) at 11 Mulberry St; long L footprint matches main+ell+garage composite. Assumptive nearest <=25m, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 1deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000215"; NAME="Rossiter, William, House"; GERS="b9771f8d-0840-43ec-9842-0019bf8d175d"
ANG=1; EAVE=7.0; TOTAL=9.8
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.37, 0.37, 1]; ACCENT=[0.94, 0.93, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-72.34411675,43.372561617)
FOOTPRINTS=[
 {'gersId': 'b9771f8d-0840-43ec-9842-0019bf8d175d', 'version': 4, 'outline': [[-72.3443003, 43.3724946], [-72.3439775, 43.372497], [-72.343979, 43.3726062], [-72.3440712, 43.3726055], [-72.3440709, 43.3725841], [-72.3443016, 43.3725823], [-72.3443003, 43.3724946]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000031202004091652c0e3772ee7adaf4540d44334ba031652c0d76d50fbadaf4540b1e07ec0031652c0b7a4598fb1af4540b6df3543051652c0a5677a89b1af454057c0f341051652c03a41f6d5b0af454078fd9309091652c0c3c8dcc6b0af454031202004091652c0e3772ee7adaf4540",-72.34411675,43.372561617)
T,_th=uv_transform(ANG)
F=((0,-7.2),(11.1,-7.2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(0,11.1,-4.6,3.0,0,EAVE)  # original I-house, east; front wall behind open portico
    s.roof_gable(0,11.1,-4.6,3.0,EAVE,9.8,axis='u',over=0.35)
    s.walls(-9,0,-5.2,2.5,0,6.2)  # Greek Revival ell
    s.roof_gable(-9,0,-5.2,2.5,6.2,8.6,axis='u',over=0.3)
    s.walls(-15,-9,-6.2,2.0,0,3.6)  # two-stall garage, west
    s.roof_gable(-15,-9,-6.2,2.0,3.6,5.6,axis='v',over=0.3)
    for u in (1.6,3.7,7.4,9.5): s.win(((0,-4.6),(11.1,-4.6)),u/11.1,1.05,1.0,3.3); s.win(((0,-4.6),(11.1,-4.6)),u/11.1,1.05,4.1,6.4)
    s.win(((0,-4.6),(11.1,-4.6)),0.5,1.35,0.25,3.5,'door')
    for du in (-0.95,0.95): s.win(((0,-4.6),(11.1,-4.6)),(5.55+du)/11.1,0.45,0.5,3.3)  # door sidelights
    s.win(((0,-4.6),(11.1,-4.6)),0.5,1.5,3.55,4.0)  # transom
    for u in (-7.5,-4.5,-1.5): s.win(((-9,-5.2),(0,-5.2)),(u+9)/9,1.0,1.0,3.1); s.win(((-9,-5.2),(0,-5.2)),(u+9)/9,1.0,3.9,5.8)
    for u in (-13.4,-10.6): s.win(((-15,-6.2),(-9,-6.2)),(u+15)/6,1.9,0.15,2.7,'door')
    for t in (0.3,0.7): s.win(((11.1,-4.6),(11.1,3.0)),t,1.0,1.0,3.3); s.win(((11.1,-4.6),(11.1,3.0)),t,1.0,4.1,6.4)
    # Monumental tetrastyle Doric portico: deck, columns w/ bases+capitals,
    # stepped full entablature, triangular pediment facing front (-v).
    s.box(-0.3,11.4,-7.3,-4.55,0,0.28,mat='trim')  # portico deck
    for u in (0.7,3.9,7.2,10.4):
        s.column(u,-6.85,0.28,6.35,0.27)
        s.box(u-0.34,u+0.34,-7.19,-6.51,0.28,0.62,mat='trim')  # base
        s.box(u-0.36,u+0.36,-7.21,-6.49,6.05,6.42,mat='trim')  # capital
    s.box(-0.25,11.35,-7.3,-6.4,6.42,6.72,mat='trim')  # architrave
    s.box(-0.35,11.45,-7.38,-6.32,6.72,7.02,mat='accent')  # frieze
    s.box(-0.45,11.55,-7.48,-6.22,7.02,7.28,mat='trim')  # cornice
    s.roof_gable(-0.35,11.45,-7.42,-4.5,7.28,9.05,axis='v',over=0.18,gable='trim')  # pediment + portico roof
    s.win(((-0.35,-7.45),(11.45,-7.45)),0.5,0.85,7.55,8.35,'disc')  # tympanum roundel
    s.band(0,11.1,-7.2,3.0,0,0.6,mat='accent',off=0.06)
    s.chimney(3.2,1.8,8.6,10.5,0.85); s.chimney(8.4,1.8,8.6,10.5,0.85); s.chimney(-4.5,-1.3,7.6,9.3,0.75)
    s.walls(2.5,7.5,3.0,4.7,0.4,3.1)  # rear sunporch in rear photo
    s.roof_shed_v(2.5,7.5,3.0,4.7,3.55,3.1,over=0.2)
    s.steps(F,0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/portico entablature 7.0m, ridge 9.8m from 2.5-story I-house and photos.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
