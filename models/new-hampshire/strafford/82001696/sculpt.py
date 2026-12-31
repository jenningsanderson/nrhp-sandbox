#!/usr/bin/env python3
"""First Parish Church (82001696), 218 Central Ave. Dover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Rectangular brick church 86.5x68ft, 30.5ft to eaves; each side four tall arched recesses with elongated arched windows; east front pavilion projecting 6.5ft, three arched recesses (door below, arched window above), stepped parapets ~5ft above slate roof, pediment with lunette; wooden steeple: square clock stage (dials N/S/E), balustrade with urn finials, octagonal Ionic belfry louvered, octagonal lantern glazed, octagonal spire, total 146ft, pineapple finial+weathervock; rear brick chapel/parish house 1888-89. Photo viewed: front+north side, clock tower, parish house behind.
MATCH: REJECTED all five tranche candidates (79-160m2 houses around NRHP point 43.1822, ~1km south of Church/Central corner): wrong identity/size for 86.5x68ft church. Reassigned to named footprint dfb6d9f8 First Parish Congregational Church 1256m2 (church+parish house merged) from same tranche file (Wyatt candidate list), at Church/Central corner diagonally across from Wyatt House per its nomination; identity confident by name, footprint merged so identity_held/footprint fit flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 149.4deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82001696'; NAME='First Parish Church'; GERS='dfb6d9f8-ab5c-4a07-931e-9606102be0ab'
ANG=149.4; EAVE=9.3; TOTAL=44.5
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.3, 0.32, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE='brick'
ANCHOR=(-70.87396692222222, 43.191177116666665)
FOOTPRINTS=[
 {'gersId': 'dfb6d9f8-ab5c-4a07-931e-9606102be0ab', 'version': 2, 'outline': [[-70.8740049, 43.1910824], [-70.8737981, 43.1909928], [-70.8737775, 43.1910181], [-70.8737515, 43.1910068], [-70.8736548, 43.1911256], [-70.8736768, 43.1911352], [-70.8736537, 43.1911635], [-70.873925, 43.191281], [-70.8739435, 43.1912584], [-70.8740406, 43.1913005], [-70.8740172, 43.1913291], [-70.8740768, 43.1913549], [-70.8740987, 43.1913281], [-70.8742151, 43.1913785], [-70.874349, 43.1912143], [-70.874157, 43.1911311], [-70.8742031, 43.1910746], [-70.8740613, 43.1910132], [-70.8740049, 43.1910824]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000013000000cd823fb2efb751c0ac6b596375984540a5b3dd4eecb751c0bfe2ba7372984540c39e76f8ebb751c0d738f647739845402e55698bebb751c024a82be972984540947fd2f5e9b751c0d5b6bccd7698454088d11852eab751c0a58e441e77984540e26135f1e9b751c02e58aa0b78984540098a1f63eeb751c04fac53e57b98454050c3b7b0eeb751c0eb8abe277b9845401418fc47f0b751c0ae9ae7887c9845400e89d6e5efb751c0f5a2d1787d9845404f8cd1dff0b751c0f5b63e517e984540797eac3bf1b751c025276e707d984540d70ae423f3b751c02a5437177f98454094128255f5b751c08683ceb57998454072a43330f2b751c0cfdfdffb76984540f5238ff1f2b751c0530ceb2175984540c08cce9ef0b751c05a8ddb1e73984540cd823fb2efb751c0ac6b596375984540',-70.87396692222222,43.191177116666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-24,2,-10.3,10.3,0,9.3); s.roof_gable(-24,2,-10.3,10.3,9.3,14.2,axis='u',over=0.4)
    s.walls(-26.2,-24,-7,7,0,10.6); s.box(-26.2,-24,-7,7,10.6,11.4,mat='wall')
    s.walls(2,22,-8,8,0,7.2); s.roof_hip(2,22,-8,8,7.2,10.4,4.5,over=0.35)
    s.walls(-26,-20,-3.2,3.2,9.3,18.0,mat='trim'); s.cyl(-23,0,2.7,18.0,24.0,mat='trim',seg=8)
    s.cyl(-23,0,1.85,24.0,28.6,mat='trim',seg=8); s.cone(-23,0,2.0,28.6,43.6,mat='roof',seg=8)
    for t in (0.16,0.4,0.64,0.88):
     s.win(((-24,-10.3),(2,-10.3)),t,1.7,1.6,7.8,'arch'); s.win(((2,10.3),(-24,10.3)),t,1.7,1.6,7.8,'arch')
    for t in (0.2,0.5,0.8):
     s.win(((-26.2,7),(-26.2,-7)),t,1.5,0.15,3.4,'door'); s.win(((-26.2,7),(-26.2,-7)),t,1.5,4.6,8.6,'arch')
    s.win(((-26.2,7),(-26.2,-7)),0.5,1.8,11.6,13.0,'disc')
    for f,sg in [(((-26,3.2),(-20,3.2)),1),(((-20,-3.2),(-26,-3.2)),1),(((-26,3.2),(-26,-3.2)),1)]:
     s.win(f,0.5,2.6,13.2,16.6,'disc')
    for t in (0.15,0.35,0.55,0.75,0.92):
     s.win(((2,-8),(22,-8)),t,1.3,1.4,5.6,'arch'); s.win(((22,8),(2,8)),t,1.3,1.4,5.6,'arch')
    s.band(-24,2,-10.3,10.3,8.7,9.3,mat='trim',off=0.12)
    for vv in (-6.5,6.5): s.box(-26.4,-23.8,vv-0.5,vv+0.5,10.6,12.6,mat='wall')
    s.box(-26.2,-19.8,-3.5,3.5,17.7,18.15,mat='trim')
    for uu in (-25.7,-20.3):
     for vv in (-2.9,2.9): s.cyl(uu,vv,0.32,18.15,19.1,mat='trim',seg=8)
    s.cyl(-23,0,0.16,43.6,44.5,mat='accent',seg=6); s.box(-23.55,-22.45,-0.06,0.06,44.15,44.35,mat='accent')
    s.steps(((-26.2,7),(-26.2,-7)),0.5,w=11,top=0.75,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.3m/total 44.5m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
