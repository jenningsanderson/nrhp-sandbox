#!/usr/bin/env python3
"""All Saints' Episcopal Church (18 Olive Ave., Rehoboth Beach).
Evidence: NPS Text Sec.7 pp.1-4 + Photos pp.1,3,5,7 viewed. 'small Arts and Crafts building, constructed in 1893 at 18 Olive Avenue...hand-molded brick, board-and-batten wainscotting, shingle walls, fish-scale shingle gables, ribbon windows, and a low-pitched roof...rectangular in plan, 100 x 30 feet, with the narrow, gable entrance oriented to the north. The church is adjoined through the former southeast portico to a Parish House...rectangular building...oriented perpendicular to the church. A chapel...southwest corner...extended to create a side aisle [west, 1962]...brick foundation...board-and-batten wainscotting on the bottom with shingle on the top...heavy cornice...composite shingles...bell cote rises from the peak of the roof on the southern end above the altar...replaced by a slender metal spire with a much smaller base covered with weatherboarding [1942]...gable entrance...large eave filled with fish-scale shingles. The rose window in the gable end was removed...two porches raised on three steps flank the church vestibule...long ribbon window facing Olive Avenue...side aisle...paired, pivoted, ribbon windows...north end of the aisle is lighted by two round arched windows, and the aisle wall is supported by brick buttresses...south elevation...Two small round arched windows...height of the wall to the eaves is about 12 feet...east elevation...paired ribbon windows.' Photos show a steep main gable (not low in effect), slender white spire near south end, west aisle cross-gables, parish house lower perpendicular block SE.
MATCH: Top candidate chosen: score 63.6, dist 1.4 m, area 741.4 m2, exact name 'All Saints Episcopal Church'. Footprint problem (merged): outline spans 41x24 m, far larger than the 30.5x9.1 m church; it merges church + west aisle + SE parish house and apparently neighbouring masses west and NE. Modelled: central church block + west aisle + SE parish house within outline; west/NE merged lobes left unmodelled rather than inventing neighbours. Identity confident by exact name; anchor unverified, footprint fit poor.
Frame u at 11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91000910"; NAME="All Saints' Episcopal Church"; GERS="0e75786b-e8c9-44a7-9e6f-4263ed5552db"
ANG=11; EAVE=3.7; TOTAL=15.5
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.07800660625, 38.7187521875)
FOOTPRINTS=[
 {'gersId': '0e75786b-e8c9-44a7-9e6f-4263ed5552db', 'version': 3, 'outline': [[-75.0780815, 38.7187165], [-75.078109, 38.7188237], [-75.0782262, 38.7188054], [-75.0782221, 38.7187892], [-75.0782651, 38.7187825], [-75.0782245, 38.7186246], [-75.078076, 38.7186478], [-75.0780675, 38.7186147], [-75.0777837, 38.7186591], [-75.0777962, 38.7187079], [-75.0777643, 38.7187129], [-75.0778006, 38.7188543], [-75.0778755, 38.7188426], [-75.0778815, 38.7188662], [-75.0779806, 38.7188507], [-75.0779514, 38.7187369], [-75.0780815, 38.7187165]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000000c3b8c49ffc452c03c4cfbe6fe5b43407d21e4bcffc452c07c8b3d6a025c43402fac76a801c552c01798bad0015c4340c454449701c552c0e85bd548015c4340c33a9f4b02c552c0f437a110015c4340be4f55a101c552c0f08c11e4fb5b43408fa67a32ffc452c0d22bafa6fc5b43405ad8d30effc452c062760591fb5b43405cea7b68fac452c085bc7905fd5b434032b0e99cfac452c03cf0d69efe5b4340f7521d17fac452c04e5bc8c8fe5b4340fd265eaffac452c0638bee6a035c4340386a85e9fbc452c05efcc808035c4340a9ddaf02fcc452c09399c1ce035c43403dae57a2fdc452c0759abb4c035c43405b6bde27fdc452c0d7f61b92ff5b43400c3b8c49ffc452c03c4cfbe6fe5b4340",-75.07800660625,38.7187521875)
T,_th=uv_transform(ANG)

def massing(s):
    s.prism([(-7.2,-13.2),(4.6,-13.2),(4.6,9.7),(-7.2,9.7)],0,0.3,mat='trim',cap='trim')
    s.walls(-4.5,4.4,-13.0,9.5,0,3.7)  # church nave-chancel, 100x30 ft nominal, north gable v=9.5
    s.roof_gable(-4.5,4.4,-13.0,9.5,3.7,10.6,axis="v",over=0.55)  # steep shingle gable, wide eaves
    s.walls(-7.1,-4.5,-12.5,7.5,0,3.1)  # west side aisle (1962, ex-chapel)
    s.roof_shed_u(-7.1,-4.5,-12.5,7.5,3.1,4.6,over=0.3)
    s.walls(4.4,18.0,-13.6,-4.6,0,3.5)  # parish house, perpendicular, SE
    s.roof_gable(4.4,18.0,-13.6,-4.6,3.5,6.2,axis="u",over=0.4)
def openings(s):
    N=((-4.5,9.5),(4.4,9.5))
    s.win(N,0.5,4.6,1.2,2.7)  # long ribbon window facing Olive Ave (vestibule)
    s.win(N,0.08,1.1,0.3,2.6,"door"); s.win(N,0.92,1.1,0.3,2.6,"door")  # porch doors flanking vestibule
    for v in (-9.0,-4.5,0.0,4.5): s.win(((4.4,v-1.5),(4.4,v+1.5)),0.5,2.6,1.3,2.8)  # east paired ribbon windows
    for v in (-8.0,-3.0,2.0): s.win(((-7.1,v-1.4),(-7.1,v+1.4)),0.5,2.4,1.2,2.6)  # west aisle ribbon windows
    s.win(((-7.1,7.5),(-4.5,7.5)),0.32,0.75,1.1,2.7,"arch"); s.win(((-7.1,7.5),(-4.5,7.5)),0.68,0.75,1.1,2.7,"arch")  # aisle north round-arch pair
    s.win(((-4.5,-13.0),(4.4,-13.0)),0.22,0.75,1.1,2.7,"arch"); s.win(((-4.5,-13.0),(4.4,-13.0)),0.78,0.75,1.1,2.7,"arch")  # south round-arch pair
    for u in (7.0,10.5,14.0): s.win(((u,-4.6),(u+1.8,-4.6)),0.5,1.5,1.2,2.8)  # parish house north windows
    s.win(((9.5,-13.6),(11.5,-13.6)),0.5,1.4,0.3,2.7,"door")
    for u in (7.0,14.5): s.win(((u,-13.6),(u+1.8,-13.6)),0.5,1.5,1.2,2.8)
def refine(s):
    s.band(-4.5,4.4,-13.0,9.5,0.3,1.15,mat='accent',off=0.07)  # board-and-batten wainscot zone (pale band)
    s.band(-4.5,4.4,-13.0,9.5,3.42,3.7,mat='accent',off=0.1)  # heavy cornice
    # slender metal spire on weatherboarded bell-cote base, southern end of ridge
    s.box(-0.62,0.62,-9.62,-8.38,9.6,10.35,mat='accent')  # small weatherboarded bell-cote base
    s.box(-0.52,0.52,-9.52,-8.48,10.35,12.15,mat='accent')  # tall narrow bell stage (Photos 3-5)
    for seg in [((-0.52,-8.48),(0.52,-8.48)),((0.52,-9.52),(-0.52,-9.52)),((-0.52,-9.52),(-0.52,-8.48)),((0.52,-8.48),(0.52,-9.52))]:
        s.win(seg,0.5,0.55,10.65,11.95,"arch")  # tall bell openings
    s.box(-0.68,0.68,-9.68,-8.32,12.15,12.38,mat='accent')  # spire eave flare
    s.pyramid(0.0,-9.0,0.42,0.42,12.38,15.05,mat='accent')  # slender needle spire, not stubby pyramid
    s.box(-0.035,0.035,-9.035,-8.965,15.05,15.5,mat='accent')  # finial cross stem
    s.box(-0.22,0.22,-9.035,-8.965,15.28,15.36,mat='accent')
    for v in (-10.5,-5.5,-0.5,4.5): s.box(-7.55,-7.05,v-0.35,v+0.35,0,2.6,mat='wall')  # brick buttresses, west aisle
    # north porches: brick-arch ends simplified as side walls + steps
    s.box(-4.5,-3.4,9.5,10.6,0,2.9,mat='wall'); s.box(3.3,4.4,9.5,10.6,0,2.9,mat='wall')
    s.win(((-4.5,9.5),(-4.5,10.6)),0.5,0.7,0.9,2.6,"arch"); s.win(((4.4,9.5),(4.4,10.6)),0.5,0.7,0.9,2.6,"arch")  # brick porch arches (Photo 6)
    s.roof_hip(-4.6,-3.3,9.4,10.7,2.9,3.35,inset=0.55,over=0.08); s.roof_hip(3.2,4.5,9.4,10.7,2.9,3.35,inset=0.55,over=0.08)
    s.steps(((-4.5,10.6),(4.4,10.6)),0.5,w=3.0,top=0.45,n=3)
    s.band(4.4,18.0,-13.6,-4.6,3.22,3.5,mat='accent',off=0.09)  # parish cornice
    for v in (-11.5,-9.1,-6.7): s.win(((18.0,v-0.9),(18.0,v+0.9)),0.5,1.1,1.2,2.8)  # parish east gable-end sash, regular
    s.win(((18.0,-10.0),(18.0,-8.2)),0.5,0.8,4.0,5.2,"arch")  # parish gable window
    # west aisle cross-gable dormers, Photo p.7
    s.dormer(-6.2,-2.0,"W",3.0,w=2.2,h=1.6,depth=1.6); s.dormer(-6.2,4.5,"W",3.0,w=2.2,h=1.6,depth=1.6)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7 m (12 ft documented) / ridge 10.6 m from steep gable Photos pp.3,5 / slender spire total 15.5 m; Overture height 5.54 m is between eave and ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
