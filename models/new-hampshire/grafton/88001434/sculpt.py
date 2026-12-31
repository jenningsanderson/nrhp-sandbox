#!/usr/bin/env python3
"""Minot--Sleeper Library (88001434), 14 Pleasant St., Bristol.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1884 one-story brick library, irregular form: gable main block north gable to Pleasant St, shallow wide east projecting bay gable same height, 5ft-deep west projection north half under extended west roof slope, asymmetrical street facade entry west end under one-story gable open wood porch; Gothic arched windows/entry, bracketed overhanging cornice, Stick gable trusses/vergeboards, common-bond brick on cut granite, slate roofs copper ridge, tall brick chimney west slope near rear inner corner of west projection; paired tall arched windows each gable end, lateral arched 2/2 windows (east 1N+2S of bay, west projection 2, west main 3), basement 2-pane windows. Photo (north/east, porch right) viewed.
MATCH: Confident identity by exact name 'Minot-Sleeper Library' score50.1 14.9m, but 532.8m2 OSM outline is merged/oversize (35x24m incl. neighbouring mass east); library modelled in western/central portion per nomination plan, footprint_problem merged. Nearer 019eb7ca 238.8m2 fragment rejected (unnamed ML, no east bay/porch plan).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 8.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001434"; NAME="Minot--Sleeper Library"; GERS="3e12da71-3c71-4c64-b87f-61938396b47c"
ANG=8.0; EAVE=4.6; TOTAL=8.3
WALL=[0.5, 0.27, 0.2, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.15, 0.15, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-71.73792369,43.590878544999995)
FOOTPRINTS=[
 {'gersId': '3e12da71-3c71-4c64-b87f-61938396b47c', 'version': 1, 'outline': [[-71.7380536, 43.5907809], [-71.7380456, 43.5907465], [-71.7377558, 43.5907818], [-71.7377663, 43.5908272], [-71.7376781, 43.5908379], [-71.7377073, 43.5909636], [-71.7377711, 43.5909558], [-71.7377761, 43.5909773], [-71.7378244, 43.5909714], [-71.7378066, 43.5908948], [-71.7379302, 43.5908798], [-71.7379385, 43.5909154], [-71.7379616, 43.5909125], [-71.7379651, 43.5909274], [-71.7380532, 43.5909167], [-71.7380573, 43.5909345], [-71.7381097, 43.5909281], [-71.7380851, 43.5908223], [-71.7380992, 43.5908205], [-71.738089, 43.5907765], [-71.7380536, 43.5907809]]},
]
F=((-9.0,7.0),(1.0,7.0)); Bk=((1.0,-11.0),(-9.0,-11.0)); Lf=((-9.0,-11.0),(-9.0,7.0)); Rt=((1.0,7.0),(1.0,-11.0))
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000007cac2a453cef51c0fc4c62b59ecb45403bbd9c233cef51c0fddcd0949dcb4540cc5b1a6437ef51c03809efbc9ecb4540d2a5249037ef51c02bcbc639a0cb45406d9e341e36ef51c060de8893a0cb45404fe1ad9836ef51c02f90fbb1a4cb4540c69b46a437ef51c0d6308d70a4cb45404f513fb937ef51c0d516e824a5cb4540360cd58338ef51c088ef69f3a4cb454078712c3938ef51c030b0d870a2cb4540c4ee963f3aef51c0fb6e04f3a1cb454065fd66623aef51c0f4d9a61da3cb45400c6d4ac33aef51c018265305a3cb4540b885f8d13aef51c0b8a75082a3cb4540522d7d433cef51c083948e28a3cb4540bd84af543cef51c000cadfbda3cb4540109777303def51c0cae42f88a3cb45408e8a49c93cef51c0ae1fac10a0cb45400a4d6d043def51c037a79201a0cb45406422a5d93cef51c0675f79909ecb45407cac2a453cef51c0fc4c62b59ecb4540",-71.73792369,43.590878544999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.0,1.0,-11.0,7.0,0,EAVE)
    s.roof_gable(-9.0,1.0,-11.0,7.0,EAVE,TOTAL,axis='v',over=0.55)
    s.walls(1.0,5.6,-3.2,3.2,0,EAVE)
    s.roof_gable(1.0,5.6,-3.2,3.2,EAVE,TOTAL-0.5,axis='u',over=0.5)
    s.walls(-11.4,-9.0,-0.5,7.0,0,3.9)
    s.roof_shed_u(-11.4,-9.0,-0.5,7.0,3.9,5.4,over=0.35)
    s.box(-11.6,-6.2,7.0,9.6,0.25,0.55,mat='trim')
    s.roof_gable(-11.6,-6.2,7.0,9.6,3.5,5.0,axis='v',over=0.35,gable='trim')
    for u in (-5.2,-2.8):
        s.win(F,(u+9.0)/10.0,1.05,1.0,3.9,'gothic')
        s.win(Bk,(1.0-u)/10.0,1.05,1.0,3.9,'gothic')
    for v in (-1.3,1.3): s.win(((5.6,-3.2),(5.6,3.2)),(v+3.2)/6.4,1.05,1.0,3.9,'gothic')
    for v in (5.2,-5.2,-8.2): s.win(Rt,(7.0-v)/18.0,0.95,1.2,3.6,'gothic')
    for v in (-3.5,-6.5,-9.5): s.win(Lf,(v+11.0)/18.0,0.95,1.2,3.6,'gothic')
    for v in (2.0,5.0): s.win(((-11.4,7.0),(-11.4,-0.5)),(7.0-v)/7.5,0.95,1.2,3.4,'gothic')
    s.win(((-11.4,7.0),(-6.2,7.0)),0.28,1.7,0.55,3.35,'gothic')
    s.band(-9.0,1.0,-11.0,7.0,0,0.7,mat='trim',off=0.07)
    s.brackets(((-9.4,7.45),(1.4,7.45)),EAVE+0.5,n=10)
    s.brackets(((6.05,-3.6),(6.05,3.6)),EAVE+0.5,n=7)
    for u,v in ((-11.3,9.3),(-6.5,9.3),(-11.3,7.3),(-6.5,7.3)): s.column(u,v,0.55,3.5,0.14)
    s.rail(((-11.5,7.2),(-11.5,9.5)),0.55,1.45,n=6)
    s.rail(((-6.3,9.5),(-6.3,7.2)),0.55,1.45,n=6)
    s.chimney(-8.2,-1.2,4.5,8.9,w=0.95,mat='wall')
    s.box(-7.6,-0.4,7.35,7.6,6.15,6.45,mat='trim')  # Stick truss collar
    s.box(-4.15,-3.85,7.35,7.6,6.45,7.9,mat='trim')  # king post
    for i in range(6):  # diagonal truss struts + vergeboards, stepped along gable slopes
        t=i/6
        s.box(-8.3+3.9*t,-7.95+3.9*t,7.35,7.6,4.95+2.35*t,5.3+2.35*t,mat='trim')
        s.box(0.3-3.9*t,0.65-3.9*t,7.35,7.6,4.95+2.35*t,5.3+2.35*t,mat='trim')
        s.box(-4.0+3.2*t,-3.72+3.2*t,7.35,7.58,6.35+0.85*t,6.62+0.85*t,mat='trim')
        s.box(-4.28+0.0-3.2*t,-4.0-3.2*t,7.35,7.58,6.35+0.85*t,6.62+0.85*t,mat='trim')
    s.box(-4.18,-3.82,-11.2,7.3,TOTAL-0.12,TOTAL+0.14,mat='accent')  # copper ridge cap
    s.cyl(-4.0,7.0,.09,TOTAL,8.85,mat='accent',seg=8)  # gable finial
    for u in (-7.5,-4.0,-0.5): s.win(F,(u+9.0)/10.0,0.85,0.12,0.68)  # basement windows, regular
    for v in (-8.0,-4.0,0.0,4.0): s.win(Rt,(7.0-v)/18.0,0.8,0.12,0.68); s.win(Lf,(v+11.0)/18.0,0.8,0.12,0.68)
    s.brackets(((-9.45,-11.0),(-9.45,7.0)),EAVE+0.45,n=14); s.brackets(((1.45,7.0),(1.45,-11.0)),EAVE+0.45,n=14)  # bracketed cornice, lateral eaves
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/ridge 8.3m one-story tall library, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
