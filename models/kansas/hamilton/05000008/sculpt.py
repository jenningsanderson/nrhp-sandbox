#!/usr/bin/env python3
"""Northup Theater (05000008), 116 N. Main St., Syracuse.
Evidence: NPS nomination Section 7 + Photos viewed (east facade, rear/side). Northrup Theater: two-and-a-half-story masonry two-part commercial block, 50 ft wide, extends depth of block sidewalk (east) to alley (west), brick/hollow clay tile on concrete, steel trusses, barrel/bow-truss roof hidden by stepped parapet with terra-cotta coping. Textured blond brick east facade six bays, six symmetrically arranged rectangular second-story windows (2/2, 1948) with terra-cotta swag lintels, soldier-brick course, long rectangular parapet panel with floral medallions/cartouches/scrolls. Ground floor asymmetrical (1948): two storefronts flanking offset recessed entrance, curvilinear glass-block ticket booth, north storefront full-height windows+glass door, south storefront windows over brick bulkhead. Large polygonal metal marquee with Native American patterning (brown/orange/yellow/turquoise), vertical perpendicular blade sign "Northrup" brown/orange/white. Party walls north/south; west rear brick wall single metal door near SW corner.
MATCH: Chosen GERS score 36.8, dist 3.2 m, area 2825.2 m2 - but bbox 51.7x73.2 m trapezoid is a MERGED Microsoft-ML blob of the Main Street block extending ~73 m south over neighbouring storefronts (theater is 15.2 m wide). Next candidate 8279 m2 east is worse. No separate theater footprint; identity of containing footprint confident (point 3.2 m from north edge, address convergence), footprint fit held/merged. Model at north end of footprint, documented width. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (angle 0, footprint axes are cardinal). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000008"; NAME="Northup Theater"; GERS="4e66a38d-88a9-471f-ba1f-669a98dcc040"
ANG=0.0; EAVE=8.6; TOTAL=10.6
WALL=[0.76, 0.64, 0.47, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.45, 0.28, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-101.752566125,37.983782525)
FOOTPRINTS=[
 {'gersId': '4e66a38d-88a9-471f-ba1f-669a98dcc040', 'version': 1, 'outline': [[-101.7526583, 37.9834483], [-101.7524478, 37.9834565], [-101.7522754, 37.9839407], [-101.7522835, 37.9840694], [-101.7524713, 37.9841109], [-101.7526736, 37.9841031], [-101.7528642, 37.9836395], [-101.7528549, 37.9834918], [-101.7526583, 37.9834483]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000007e4b78d2b7059c045e746a2e1fd42409e3cd11a287059c0f24410e7e1fd42407625b847257059c007dad3c4f1fd42408274b169257059c047ff70fcf5fd42406e2b627d287059c08d919158f7fd42400124e4cd2b7059c034322317f7fd4240125553ed2e7059c0e3c62de6e7fd4240898851c62e7059c02d712e0fe3fd424007e4b78d2b7059c045e746a2e1fd4240",-101.752566125,37.983782525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 (fix round): theatre shifted +13 m east within the merged footprint
    # so the Main Street facade/marquee/blade sign sit on the footprint's east
    # edge (u=25, edge u~25 at this latitude), keeping 50 ft width + north-end
    # placement. Barrel/bow-truss roof kept LOW behind the parapet (shallow
    # rise to 9.1 m, below parapet steps), not a visible gable.
    s.walls(-13,25,21,36.2,0,EAVE)
    s.roof_gable(-13,24.4,21,36.2,EAVE-0.3,9.1,axis='u',over=0.15)
    for i,hh in enumerate((8.9,9.5,10.1,10.6,10.1,9.5,8.9)):  # stepped east parapet
        v0=21+i*(15.2/7); s.box(24.55,25.05,v0,v0+15.2/7,EAVE,hh,mat='wall')
    # Stage 2: six upper windows; documented two-window storefronts each side
    E=((25,21),(25,36.2)); W=((-13,36.2),(-13,21))
    for i in range(6):
        s.win(E,(i+0.5)/6,1.1,5.2,7.6)
    # south storefront (t<0.5): two windows over brick bulkhead + door
    s.win(E,0.07,1.15,0.15,3.4,'door'); s.win(E,0.20,1.7,1.0,3.6); s.win(E,0.34,1.7,1.0,3.6)
    # north storefront (t>0.5): two full-height windows + glass door
    s.win(E,0.66,1.7,0.3,3.6); s.win(E,0.80,1.7,0.3,3.6); s.win(E,0.93,1.15,0.15,3.6,'door')
    s.box(23.6,25.0,26.2,29.6,0,3.9,mat='accent')  # recessed entrance vestibule block
    s.win(E,0.5,2.2,0.15,3.7,'door')
    s.cyl(25.35,28.6,0.75,0,2.6,mat='trim',seg=10)  # ticket booth centred on entrance
    s.win(W,0.12,1.1,0.15,2.6,'door')  # rear metal door near SW
    # Stage 3: marquee, blade sign, terra-cotta trim (all on the u=25 facade)
    s.box(25.0,27.6,25.2,31.2,3.9,4.75,mat='accent')  # marquee (pattern/lettering not modelled)
    s.box(25.0,27.6,25.2,31.2,4.75,5.0,mat='trim')
    s.box(25.9,27.3,28.05,28.35,5.0,9.6,mat='accent')  # vertical blade sign, lettering not modelled
    s.band(-13,25,21,36.2,7.75,8.0,mat='trim',off=0.09)  # soldier-brick/terra-cotta course
    s.box(25.02,25.14,24.5,32.9,8.15,9.3,mat='trim')  # parapet panel
    for vv in (22.2,25.4,31.8,35.0):
        s.box(25.02,25.16,vv,vv+0.45,8.3,8.75,mat='trim')  # medallions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 10.6m; see README evidence/heights note.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
