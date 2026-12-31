#!/usr/bin/env python3
"""Frey Ranch (1140 W. Peckham Ln., Reno).
Evidence: c.1870-75 large Folk Victorian main ranch house 3,400 sq ft, wood-frame red brick veneer American bond, irregular L plan four phases, L-shaped porch north+east slender square posts scroll brackets pendants turned balusters, east balcony gabled dormer door, 2/2 windows segmental arches later sections, steep cedar-shake roof boxed eaves, two interior brick chimneys; cookhouse/creamery/garage separate not modelled (Section 7; photo front through trees).
MATCH: ACCEPT top: score 37, 3.4 m, 288 m2 vs main floor ~158 m2 + porch/additions.
Frame u at 184 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="99000267"; NAME="Frey Ranch"; GERS="8d24b9c3-dd03-40fb-9cc2-e00e28308fe5"
ANG=184; EAVE=6.4; TOTAL=9.4
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-119.80833231428572, 39.48723928571428)
FOOTPRINTS=[
 {'gersId': '8d24b9c3-dd03-40fb-9cc2-e00e28308fe5', 'version': 2, 'outline': [[-119.8084255, 39.4871438], [-119.8082983, 39.4871462], [-119.8082996, 39.4871855], [-119.8082873, 39.4871857], [-119.8082903, 39.4872844], [-119.8082929, 39.487366], [-119.8084323, 39.4873634], [-119.8084255, 39.4871438]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000028f04e3ebdf35dc07eb960ba5abe434065faca28bbf35dc072af82ce5abe4340acd73e2ebbf35dc0efca2e185cbe43406bd1a7fabaf35dc0184adc195cbe4340230b3d07bbf35dc0edecd0555fbe4340b2c52412bbf35dc05797530262be4340ed61d45abdf35dc0392284ec61be434028f04e3ebdf35dc07eb960ba5abe4340",-119.80833231428572,39.48723928571428)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-3.25,7.62,-8.80,4.99,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-3.04,7.41,-8.66,4.84,0.45,6.4)  # main block rooted in footprint
    s.roof_gable(-3.04,7.41,-8.66,4.84,6.4,9.4,axis='u',over=0.4)
    W((-3.04,-8.66),(7.41,-8.66),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,0.90,2.89,'rect')  # front floor 1
    W((7.41,4.84),(-3.04,4.84),[0.12, 0.5, 0.88],1.19,0.90,2.89,'rect')  # rear floor 1 (documented rhythm)
    W((7.41,-8.66),(7.41,4.84),[0.12, 0.5, 0.88],0.95,0.90,2.89,'rect')  # side E floor 1
    W((-3.04,4.84),(-3.04,-8.66),[0.12, 0.5, 0.88],0.95,0.90,2.89,'rect')  # side W floor 1
    W((-3.04,-8.66),(7.41,-8.66),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,4.26,5.86,'rect')  # front floor 2
    W((7.41,4.84),(-3.04,4.84),[0.12, 0.5, 0.88],1.19,4.26,5.86,'rect')  # rear floor 2 (documented rhythm)
    W((7.41,-8.66),(7.41,4.84),[0.12, 0.5, 0.88],0.95,4.26,5.86,'rect')  # side E floor 2
    W((-3.04,4.84),(-3.04,-8.66),[0.12, 0.5, 0.88],0.95,4.26,5.86,'rect')  # side W floor 2
    W((-3.04,-8.66),(7.41,-8.66),[0.5],1.02,0.45,3.10,'door')  # main entrance front centre
    s.column(-1.99,-9.93,0.45,3.1,r=0.18)  # porch column
    s.column(0.79,-9.93,0.45,3.1,r=0.18)  # porch column
    s.column(3.58,-9.93,0.45,3.1,r=0.18)  # porch column
    s.column(6.36,-9.93,0.45,3.1,r=0.18)  # porch column
    s.roof_shed_v(-1.99,6.36,-9.93,-8.66,3.25,3.75,over=0.25)  # porch shed roof
    s.rail(((-1.99,-9.93),(6.36,-9.93)),0.55,1.35,n=8)
    s.column(8.77,-6.63,0.45,3.1,r=0.18)  # wrap porch side column
    s.column(8.77,-3.66,0.45,3.1,r=0.18)  # wrap porch side column
    s.column(8.77,-0.69,0.45,3.1,r=0.18)  # wrap porch side column
    s.roof_shed_u(7.41,9.02,-8.66,-0.29,3.75,3.25,over=0.2)  # wrap porch side roof
    s.dormer(0.93,-8.25,'S',5.70,w=1.15,h=1.35,depth=0.87)  # front dormer 1
    s.dormer(3.44,-8.25,'S',5.70,w=1.15,h=1.35,depth=0.87)  # front dormer 2
    s.chimney(-0.95,-1.91,6.00,10.10,w=0.85)  # chimney
    s.chimney(5.32,-1.91,6.00,10.10,w=0.85)  # chimney
    s.band(-3.04,7.41,-8.66,4.84,5.98,6.32,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-3.04,7.41,-8.66,4.84,3.27,3.45,mat='trim',off=0.055)  # stringcourse floor 2
    s.box(-3.28,-2.80,-8.82,-8.49,0.45,6.40,mat='trim')  # corner quoin/pilaster
    s.box(7.17,7.65,-8.82,-8.49,0.45,6.40,mat='trim')  # corner quoin/pilaster
    s.box(-3.28,-2.80,4.68,5.00,0.45,6.40,mat='trim')  # corner quoin/pilaster
    s.box(7.17,7.65,4.68,5.00,0.45,6.40,mat='trim')  # corner quoin/pilaster
    s.brackets(((-3.04,-8.66),(7.41,-8.66)),6.35,n=5)  # eave brackets/dentils front
    # stage-5: east balcony, segmental-arch side windows, scroll brackets
    s.box(2.60,7.00,-9.35,-8.66,3.30,3.55,mat='trim')  # east balcony slab
    s.rail(((2.60,-9.35),(7.00,-9.35)),3.55,4.35,n=8)
    W((7.41,-8.66),(7.41,4.84),[0.25,0.55,0.85],1.10,0.90,2.90,'arch')  # segmental-arch windows
    s.brackets(((-3.04,-8.66),(7.41,-8.66)),3.55,n=9)  # porch scroll brackets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m, total 9.4 m from Section 7 story count/dimensions + photo proportion; Overture height 5.406939506530762 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
