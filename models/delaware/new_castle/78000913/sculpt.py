#!/usr/bin/env python3
"""Garrett Snuff Mill (Jct. DE 82 and Yorklyn Rd., Yorklyn).
Evidence: Nomination Sec.7: 'Fourteen structures still exist at the Upper Mills... Except for the two oldest extant mill structures, all of the buildings are of brick with similar detailing. Decorative elements are almost exclusively created by the use of brick'; Mill No.3 (1884) four-story brick, segmentally-arched windows between pilasters, gambrel slate roof; shipping/packing houses E and C 'very similar gable-roofed structures... similar detail to Mill No.3, but they do not have the elaborate cornice work'; Mill No.5 (1901) five-story brick, 125x85 ft. HAER text in nomination: Mills 1/2/4 were 60x60 ft stone. Photos 1-7 viewed (Mills 3, 1-2, 5, machine/carpenter shop).
MATCH: Top candidate accepted with major flag: score 64.7, dist 5.3 m, area 100.4 m2, polygon-overlap 1.00. NO candidate matches a major mill (60x60 ft stone Mills 1/2/4 = 335 m2, Mill 5 = 987 m2, four-story Mill 3): the major mills were largely demolished in 1986 (Marshall Steam Museum demolition exhibit) and are absent from Overture candidates. The four small candidates in a row are surviving small brick warehouse/shop buildings; this footprint is modelled as one such contributing gable-roofed brick warehouse/shop, NOT as Mill 1/2/3/5. Exact building letter/identity is unverified.
Form (stage 5): identifiable named mills compressed within the small footprint: west stone Mills 1/2/4 range with Gothic dormers and race arch, centre four-story brick Mill 3 with gambrel slate roof/pilasters/saw-tooth cornice, east five-story brick Mill 5 with pilasters/stepped cornice, tall brick stack.
Uncertainties: footprint is a small surviving warehouse/shop (identity unverified), NOT any major mill; stage-5 ensemble is plan-compressed to be identifiable within it and is not to scale in plan -- footprint fit remains the known problem.
Frame u at -47 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000913"; NAME="Garrett Snuff Mill"; GERS="5c0ccb18-2b38-461d-b36f-e8ad2b6fff25"
ANG=-47; EAVE=15.0; TOTAL=17.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.15, 0.19, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-75.673375575, 39.81047185)
FOOTPRINTS=[
 {'gersId': '5c0ccb18-2b38-461d-b36f-e8ad2b6fff25', 'version': 4, 'outline': [[-75.6732949, 39.8104579], [-75.6733626, 39.8105346], [-75.6734563, 39.8104858], [-75.6733885, 39.8104091], [-75.6732949, 39.8104579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000012047e4317eb52c076a49f15bde743405f56725f18eb52c062a30799bfe7434040f273e819eb52c0ab6faaffbde74340294014cc18eb52c0be70427cbbe7434012047e4317eb52c076a49f15bde74340",-75.673375575,39.81047185)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5: identifiable named mills compressed within the 10.2x9.6 m
    # footprint (the major mills are demolished/absent from Overture and far
    # larger in plan -- 60x60 ft stone, Mill 5 125x85 ft -- so plan is
    # compressed, story counts/roof forms/materials are as documented).
    # West: stone Mills 1/2/4 range; centre: gambrel Mill 3; east: Mill 5.
    s.box(-5.3,5.3,-5,5,0,0.35,mat="trim")
    s.walls(-5.1,-1.7,-4.8,4.8,0,9.0,mat="trim")  # stone Mills 1/2/4, 3 stories
    s.roof_gable(-5.1,-1.7,-4.8,4.8,9.0,12.6,axis="v",over=0.3,gable="trim")
    s.walls(-1.7,1.7,-4.8,4.8,0,11.0)  # Mill 3 (1884), four-story brick
    s.walls(1.7,5.1,-4.8,4.8,0,15.0)  # Mill 5 (1901), five-story brick
    s.roof_gable(1.7,5.1,-4.8,4.8,15.0,17.6,axis="v",over=0.3)
    # Mill 3 gambrel slate roof: steep lower slopes, shallow upper slopes
    for sgn in (-1,1):
        s.B.roof_quad("roof",(s.T(sgn*1.95,-5.05),11.0),(s.T(sgn*1.95,5.05),11.0),
                      (s.T(sgn*1.0,5.05),13.9),(s.T(sgn*1.0,-5.05),13.9))
        s.B.roof_quad("roof",(s.T(sgn*1.0,-5.05),13.9),(s.T(sgn*1.0,5.05),13.9),
                      (s.T(0,5.05),15.3),(s.T(0,-5.05),15.3))
    for v in (-4.8,4.8):  # gambrel gable ends
        for pts in (((-1.7,11.0),(1.7,11.0),(1.0,13.9)),((-1.7,11.0),(1.0,13.9),(-1.0,13.9)),
                    ((-1.0,13.9),(1.0,13.9),(0,15.3))):
            s.B.g.triangle("wall",*[P(s.T(u,v),h) for u,h in pts])

def openings(s):
    # Regular segmentally-arched bays per mill, story counts as documented:
    # stone range 3 rows, Mill 3 four rows, Mill 5 five rows (front + back).
    rows=[((-5.1,-1.7),(1.0,4.0,7.0)),((-1.7,1.7),(0.9,3.6,6.3,9.0)),
          ((1.7,5.1),(0.9,3.8,6.7,9.6,12.5))]
    for (u0,u1),zs in rows:
        for z in zs:
            for f in (0.28,0.72):
                s.win(((u0,-4.8),(u1,-4.8)),f,0.72,z,z+1.8,"arch")
                s.win(((u1,4.8),(u0,4.8)),1-f,0.72,z,z+1.8,"arch")
    for v in (-2.6,0,2.6):  # side bays, stone range + Mill 5 outer walls
        for z in (1.0,4.0,7.0):
            s.win(((-5.1,4.8),(-5.1,-4.8)),(4.8-v)/9.6,0.72,z,z+1.8,"arch")
        for z in (0.9,3.8,6.7,9.6,12.5):
            s.win(((5.1,-4.8),(5.1,4.8)),(v+4.8)/9.6,0.72,z,z+1.8,"arch")
    s.win(((-5.1,-4.8),(-1.7,-4.8)),0.5,1.5,0,2.6,"arch")  # race arch, stone mill
    s.win(((1.7,-4.8),(5.1,-4.8)),0.5,1.3,0,2.7,"door")  # Mill 5 platform door

def refine(s):
    # Brick pilasters + saw-tooth cornice bands (Mills 3 and 5, nomination)
    for u in (-1.55,0,1.55):
        s.box(u-0.2,u+0.2,-5.0,-4.72,0,11.0,mat="wall")
    for u in (1.9,3.4,4.9):
        s.box(u-0.2,u+0.2,-5.0,-4.72,0,15.0,mat="wall")
        s.box(u-0.2,u+0.2,4.72,5.0,0,15.0,mat="wall")
    s.band(-1.7,1.7,-4.8,4.8,10.55,11.0,mat="trim",off=0.13)  # Mill 3 saw-tooth
    s.band(1.7,5.1,-4.8,4.8,14.5,15.0,mat="trim",off=0.13)  # Mill 5 stepped cornice
    s.band(-5.1,-1.7,-4.8,4.8,8.6,9.0,mat="wall",off=0.1)  # stone range cornice
    # Gothic simulated dormers on stone range + Mill 3 gambrel (Photos 1,4)
    for v in (-2.8,0,2.8):
        s.dormer(-4.55,v,"W",9.7,w=0.85,h=1.25,depth=1.0)
        s.dormer(-2.25,v,"E",9.7,w=0.85,h=1.25,depth=1.0)
    for v in (-3.0,0,3.0):
        s.dormer(-1.55,v,"W",11.5,w=0.8,h=1.2,depth=0.95)
        s.dormer(1.55,v,"E",11.5,w=0.8,h=1.2,depth=0.95)
    s.cyl(-4.35,3.9,0.5,0,19.5,mat="wall",seg=12)  # tall brick stack (Photos 1-2)
    s.cyl(-4.35,3.9,0.62,18.9,19.5,mat="trim",seg=12)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 compressed named-mill ensemble within footprint: Mill 5 five-story eave 15.0 m, ridge 17.6 m; Mill 3 four-story gambrel to 15.3 m; stone Mills 1/2/4 to 12.6 m; stack 19.5 m excluded. Plan compressed -- major mills demolished/absent from Overture.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
