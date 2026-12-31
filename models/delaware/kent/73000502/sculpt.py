#!/usr/bin/env python3
"""Christ Church (3rd and Church Sts., Milford).
Evidence: NPS Text Sec.7 + Photos pp.3 (west front + tower),5 (south side). 'rectangular nave with side aisles, an east altar... sacristy to the northeast, a chancel to the east, a square tower to the southeast, and an entry porch to the southwest... large triple-lancet Gothic window... in the west wall... brick laid in English garden-wall bond. On the north and south walls the lancet windows are set in pairs; a triple lancet window graces the east wall... sandal belt courses... Shallow buttresses occur on the tower and entry'. Photos: steep nave gable, pyramid-spired tower with cross, louvered belfry lancets, paired side lancets.
MATCH: Top candidate accepted: score 35.1, dist 4.9 m, 236.5 m2 rectangle 18.2x13.0 m. No Overture name; identity by proximity to NRHP point at 3rd/Church + church-scale rectangle. Rectangle is a simplified merged outline (nave+aisles+chancel+tower+porch); Stage-5 decomposed within it: central nave with stepped north AND south aisles, SW entry porch, slimmed SE tower, east chancel + NE sacristy; triple lancets as three lights, 3+3 side pairs. Internal divisions inferred - flagged. Second candidate (75.7 m2, 10 m) rejected as too small for the whole church.
Frame u at 10.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000502"; NAME="Christ Church"; GERS="507cca7f-be61-475f-bf19-32c032c9ec65"
ANG=10.5; EAVE=5.5; TOTAL=16.2
WALL=[0.55, 0.33, 0.27, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.2, 0.25, 0.35, 1]; TEXTURE="brick"
ANCHOR=(-75.43166395, 38.91565555)
FOOTPRINTS=[
 {'gersId': '507cca7f-be61-475f-bf19-32c032c9ec65', 'version': 4, 'outline': [[-75.4315469, 38.9156127], [-75.4315747, 38.9157284], [-75.431781, 38.9156984], [-75.4317532, 38.9155827], [-75.4315469, 38.9156127]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002c8ce3769edb52c0b02605cc32754340fc917deb9edb52c05b029596367543403082c64ca2db52c0f07fec9a35754340607c2cd8a1db52c046a45cd0317543402c8ce3769edb52c0b02605cc32754340",-75.43166395,38.91565555)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5: nave narrowed to v -3..3 with STEPPED aisles both sides
    # (Sec.7 side aisles; Photo p.3 west front = nave gable flanked by
    # lower aisle walls, not one broad gable wall to the north edge).
    s.walls(-9.1,4.0,-3.0,3.0,0,5.5)  # nave, west front at u=-9.1
    s.roof_gable(-9.1,4.0,-3.0,3.0,5.5,10.0,axis="u",over=0.4)  # steep slate gable
    s.walls(-9.1,4.0,3.0,6.5,0,3.8)  # north side aisle (stepped down)
    s.roof_shed_v(-9.1,4.0,3.0,6.5,5.1,3.8,over=0.25)
    s.walls(-4.0,4.0,-6.5,-3.0,0,3.8)  # south side aisle
    s.roof_shed_v(-4.0,4.0,-6.5,-3.0,3.8,5.1,over=0.25)
    s.walls(4.0,9.1,-2.0,3.0,0,4.6)  # east chancel
    s.roof_gable(4.0,9.1,-2.0,3.0,4.6,7.4,axis="u",over=0.35)
    s.walls(4.0,9.1,3.0,6.5,0,3.8)  # NE sacristy, aisle height
    s.roof_shed_v(4.0,9.1,3.0,6.5,5.0,3.8,over=0.25)
    s.walls(4.6,9.1,-6.5,-2.0,0,11.0)  # square SE tower, slimmed 4.5x4.5
    s.pyramid(6.85,-4.25,2.55,2.55,11.0,15.2)  # steep pyramid spire
    s.walls(-9.1,-4.0,-6.5,-3.0,0,3.2)  # SW entry porch
    s.roof_gable(-9.1,-4.0,-6.5,-3.0,3.2,5.2,axis="v",over=0.3)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="gothic": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    # west triple lancet as THREE lights (Photo p.3), centre taller
    for v,h1 in ((-0.95,7.9),(0.0,8.6),(0.95,7.9)):
        s.win(((-9.1,v+0.35),(-9.1,v-0.35)),0.5,0.62,3.0,h1,"gothic")
    for v in (5.3,4.35,-4.35,-5.3): s.win(((-9.1,v+0.4),(-9.1,v-0.4)),0.5,0.55,1.1,3.2,"gothic")  # paired lancets on aisle west ends
    s.win(((-9.1,-0.75),(-9.1,-1.95)),0.5,1.1,0.15,2.9,"door")  # west door (Photo p.3)
    # side paired lancets: 3 pairs south (Photo p.5), 3 pairs north aisle
    # (was an invented regular 5 on the unseen north wall)
    for cu in (-2.2,0.4,3.0):
        for du in (-0.38,0.38): s.win(((cu+du-0.35,-6.5),(cu+du+0.35,-6.5)),0.5,0.52,1.1,3.35,"gothic")
    for cu in (-6.2,-2.6,1.0):
        for du in (-0.38,0.38): s.win(((cu+du+0.35,6.5),(cu+du-0.35,6.5)),0.5,0.52,1.1,3.35,"gothic")
    for v,h1 in ((-0.45,5.0),(0.5,5.7),(1.45,5.0)):  # east triple lancet, 3 lights
        s.win(((9.1,v-0.35),(9.1,v+0.35)),0.5,0.62,1.4,h1,"gothic")
    W((4.6,-6.5),(9.1,-6.5),[0.5],1.35,8.6,10.65)  # tower belfry, south louvered lancet
    W((9.1,-6.5),(9.1,-2.0),[0.5],1.35,8.6,10.65)  # tower belfry, east
    W((4.6,-2.0),(4.6,-6.5),[0.5],1.15,8.6,10.65)  # tower belfry, west
    W((4.6,-6.5),(9.1,-6.5),[0.38,0.62],0.55,6.4,7.9)  # tower paired lancets below belfry
    W((4.6,-6.5),(9.1,-6.5),[0.5],0.85,2.8,5.4)  # tower lower lancet
    W((-9.1,-6.5),(-4.0,-6.5),[0.5],1.1,0.15,2.8,"door")  # entry porch south door
    W((-9.1,-3.0),(-9.1,-6.5),[0.35,0.65],0.55,1.1,2.9)  # porch west lancets

def refine(s):
    s.band(-9.1,4.0,-3.0,3.0,3.62,3.82,mat='trim',off=0.07)  # sandal belt course, nave
    s.band(-9.1,4.0,-3.0,3.0,5.28,5.5,mat='trim',off=0.09)  # eave course
    s.band(-9.1,4.0,3.0,6.5,3.55,3.8,mat='trim',off=0.07)  # north aisle eave course
    s.band(-4.0,4.0,-6.5,-3.0,3.55,3.8,mat='trim',off=0.07)  # south aisle eave course
    for h0,h1 in ((5.85,6.05),(8.3,8.5),(10.78,11.0)): s.band(4.6,9.1,-6.5,-2.0,h0,h1,mat='trim',off=0.08)  # tower belt courses
    for u,v in ((4.75,-6.35),(8.95,-6.35),(8.95,-2.15)):
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,2.4,mat='wall'); s.box(u-0.32,u+0.32,v-0.32,v+0.32,2.4,4.6,mat='wall')  # shallow tower buttresses
    for v in (2.85,-2.85): s.box(-9.45,-8.75,v-0.4,v+0.4,0,3.2,mat='wall')  # nave west buttresses
    s.box(6.78,6.92,-4.32,-4.18,15.2,16.2,mat='trim')  # spire cross, vertical
    s.box(6.55,7.15,-4.32,-4.18,15.75,15.89,mat='trim')  # spire cross, arm
    s.chimney(-6.2,1.6,8.2,10.9,w=0.6)  # small nave chimney (Photo p.3)
    s.steps(((-9.1,-6.5),(-4.0,-6.5)),0.5,w=1.8,top=0.35,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.5 m, ridge 10.0 m; tower walls 11.0 m, pyramid spire 15.2 m, cross 16.2 m from Photos pp.3,5 proportions. Overture height 5.59 m approx nave eave only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
