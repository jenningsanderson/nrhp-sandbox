#!/usr/bin/env python3
"""Pyle, Howard, Studios (1305 and 1307 N. Franklin St., Wilmington).
Evidence: Nomination Sec.7: 'The Howard Pyle Studios consist of two buildings... in 1883, he built his studio in the tudor cottage style... mainly of brick and was set back eighty feet from the street. The roof of the building is steeply pitched extending to the first floor level. One of the gable ends forms the main facade... Heavy brackets support the half-timbered gable... Beneath it is a large triple casement window and an entry porch. An engaged chimney stack protrudes from the roofline... slate with skylights... A second rectangular brick studio-school building built in 1900 along the south side of the property and fronting on the street... gable end facade quite similar... Large windows and skylights on the north side.' Photos 4-7 viewed: 1305 school left/SW, 1307 studio right/NE, half-timbered gables, tall chimneys.
MATCH: REASSIGNED from top candidate: NRHP locator point is ~150 m NE of the studios (top ML candidates ba2e5514/0882f8d2 are unrelated buildings there). Chosen candidate 700af75f is Overture-named 'Howard Pyle Studios', score 18.4 (name-sim 0.74, dist 118.9 m from the erroneous point), area 663.0 m2, at the 1305/1307 Franklin St location; duplicate named candidate d94a8f46 immediately SW is the adjacent row/duplicate name and is not modelled. Footprint merges both studios (and possibly party-wall neighbours); split inferred: school SW fronting street, studio NE set back.
Form: Two brick Tudor-cottage studio buildings in one merged footprint: SW 1900 studio-school fronting Franklin St (SE) and NE 1883 studio set back NW, both steep slate gables to first-floor eaves, half-timbered projecting gable facades with brackets, triple casements, entry porch, engaged tall chimneys, north skylights.
Uncertainties: Split between the two studios inside merged footprint inferred from Photo 5 (1305 left, 1307 right) and text setbacks; footprint may include neighbouring row fabric at the ends; skylights modelled as raised roof boxes.
Frame u at 40 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000911"; NAME="Pyle, Howard, Studios"; GERS="700af75f-7442-4cb4-a9af-768693908a8c"
ANG=40; EAVE=3.4; TOTAL=9.8
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.15, 0.19, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-75.55773265333333, 39.75475492333333)
FOOTPRINTS=[
 {'gersId': '700af75f-7442-4cb4-a9af-768693908a8c', 'version': 2, 'outline': [[-75.557904, 39.7547956], [-75.5580095, 39.7547269], [-75.5578739, 39.7546037], [-75.5578294, 39.7546327], [-75.5578412, 39.7546435], [-75.5578169, 39.7546593], [-75.5578074, 39.7546506], [-75.5577764, 39.7546707], [-75.5577699, 39.7546648], [-75.5577316, 39.7546897], [-75.5577429, 39.7546999], [-75.557713, 39.7547194], [-75.5577045, 39.7547117], [-75.5576711, 39.7547333], [-75.5576875, 39.7547483], [-75.557673, 39.7547577], [-75.5576625, 39.7547481], [-75.5576288, 39.75477], [-75.5576246, 39.7547662], [-75.5575928, 39.7547869], [-75.5576036, 39.7547967], [-75.5575677, 39.7548201], [-75.5575574, 39.7548107], [-75.5575257, 39.7548313], [-75.5576516, 39.7549457], [-75.5577488, 39.7548824], [-75.5577574, 39.7548902], [-75.55781, 39.7548559], [-75.5578015, 39.7548483], [-75.557895, 39.7547874], [-75.557904, 39.7547956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001f000000af93fab2b4e352c0159568249de04340de567a6db6e352c0ab741ce49ae04340b0f2ba34b4e352c06578a2da96e04340d46f157ab3e352c0007fe7cd97e04340219793abb3e352c0ca51802898e04340fea9a745b3e352c0a68f0aad98e04340e01dcf1db3e352c011740f6498e04340c21ec99bb2e352c0eddfab0c99e043405dcc8580b2e352c0a0b82ddb98e04340877ce1dfb1e352c064100eac99e04340e0c4460fb2e352c0b1659e019ae0434076e3dd91b1e352c0105432a59ae043404015376eb1e352c04cb49a649ae04340281b20e2b0e352c0e059cc199be04340d578e926b1e352c0169ba0979be043402e3718eab0e352c0bcf37ae69be0434029ed0dbeb0e352c0ec1bf3959be04340b2d3b430b0e352c03f00a94d9ce043407c1c171fb0e352c02790c82d9ce043400b1fb699afe352c080796ddb9ce04340708802c7afe352c07ad0a22d9de0434095336f30afe352c086eeedf19de0434023a93b05afe352c0df9513a39de043407d0b4680aee352c0a3bfe14f9ee04340f9235690b0e352c0bfe0890fa2e0434087d80528b2e352c0ba298afc9fe043408706184cb2e352c01389f83da0e043406fd8b628b3e352c0a9d83d1e9fe04340390a1005b3e352c079f87cde9ee0434086e63a8db4e352c068379fdf9ce04340af93fab2b4e352c0159568249de04340",-75.55773265333333,39.75475492333333)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5: narrow (9 m) gable facades per Photos 4-6, not 15-17 m blank
    # triangles; merged-footprint neighbour fabric between/around them omitted.
    s.walls(-16,-7,-5,8,0,3.4)  # 1900 studio-school, fronting street (v-)
    s.roof_gable(-16,-7,-5,8,3.4,9.0,axis="v",over=0.45,gable="trim")
    s.walls(4,13,-0.5,12.5,0,3.4)  # 1883 studio, set back 4.5 m from school front
    s.roof_gable(4,13,-0.5,12.5,3.4,9.8,axis="v",over=0.45,gable="trim")

def openings(s):
    # Triple casement directly beneath each projecting gable (offset left of
    # centre, Photos 4-6); entry door to its right, clear of the casement.
    for cu,vf in ((-11.5,-5),(8.5,-0.5)):
        for du in (-2.4,-0.9,0.6):
            s.win(((cu-4.5,vf),(cu+4.5,vf)),(du+4.5)/9,1.15,0.85,2.6)
        s.win(((cu-4.5,vf),(cu+4.5,vf)),0.86,1.15,0.15,2.6,"door")
        s.win(((cu-3.4,vf-0.65),(cu+1.6,vf-0.65)),0.5,0.85,6.0,7.2)  # gable casement on projection
    for v in (-1,3,6.5):  # large side studio windows, regular rhythm
        s.win(((-7,-5),(-7,8)),(v+5)/13,1.7,0.9,3.1)
        s.win(((13,-0.5),(13,12.5)),(v+4.5)/13,1.7,0.9,3.1)
        s.win(((-16,8),(-16,-5)),(8-v)/13,1.2,0.9,2.9)
        s.win(((4,12.5),(4,-0.5)),(12.5-v-4.5)/13,1.2,0.9,2.9)
    for cu,vb in ((-11.5,8),(8.5,12.5)):
        for du in (-2.2,0,2.2):
            s.win(((cu+4.5,vb),(cu-4.5,vb)),(4.5-du)/9,1.2,0.9,2.9)

def _projecting_gable(s,cu,vf,ridge):
    pc=cu-0.9  # projecting half-timbered gable, left of centre (Photos 4-6)
    s.box(pc-2.5,pc+2.5,vf-0.65,vf+0.05,3.35,5.6,mat="trim")  # jettied upper front
    s.B.g.triangle("trim",P(s.T(pc-2.5,vf-0.65),5.6),P(s.T(pc+2.5,vf-0.65),5.6),
                   P(s.T(pc,vf-0.65),ridge-0.7))
    for sgn in (-1,1):  # its own roof slopes running back into main roof
        s.B.roof_quad("roof",(s.T(pc+sgn*2.7,vf-0.8),5.55),
                      (s.T(pc+sgn*2.7,vf+1.6),5.55),
                      (s.T(pc,vf+1.6),ridge-0.6),(s.T(pc,vf-0.8),ridge-0.6))
    for du in (-2.5,-1.25,0,1.25,2.5):  # dark timber studs
        s.box(pc+du-0.09,pc+du+0.09,vf-0.74,vf-0.62,3.35,5.6,mat="accent")
    for h in (3.35,4.45,5.42):  # timber rails
        s.box(pc-2.55,pc+2.55,vf-0.74,vf-0.62,h,h+0.18,mat="accent")
    s.box(pc-0.09,pc+0.09,vf-0.74,vf-0.62,5.6,ridge-0.85,mat="accent")  # king stud
    for du in (-2.2,-0.75,0.75,2.2):  # heavy brackets carrying the jetty
        s.box(pc+du-0.17,pc+du+0.17,vf-0.68,vf-0.02,2.6,3.35,mat="accent")

def refine(s):
    _projecting_gable(s,-11.5,-5,9.0)
    _projecting_gable(s,8.5,-0.5,9.8)
    # Entry porches over the doors only, clear of the triple casements
    for cu,vf in ((-11.5,-5),(8.5,-0.5)):
        s.box(cu+2.2,cu+4.4,vf-1.5,vf,2.85,3.12,mat="roof")
        for u in (cu+2.45,cu+4.15): s.column(u,vf-1.3,0,2.85,0.1)
    s.chimney(-7.2,6.5,0,11.0,w=1.15)  # engaged tall stacks at side walls
    s.chimney(12.8,10.5,0,11.6,w=1.15)
    # Flush north skylights lying in the east roof slopes (not floating boxes)
    for cu,v0,v1,ridge in ((-11.5,-1,5,9.0),(8.5,3.5,9.5,9.8)):
        def h_at(u): return ridge-(u-cu)/4.95*(ridge-3.4)+0.07
        s.B.roof_quad("accent",(s.T(cu+1.1,v0),h_at(cu+1.1)),
                      (s.T(cu+3.4,v0),h_at(cu+3.4)),
                      (s.T(cu+3.4,v1),h_at(cu+3.4)),
                      (s.T(cu+1.1,v1),h_at(cu+1.1)))

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Steep Tudor-cottage roofs: eave 3.4 m at first-floor level, ridge 9.8 m (text + Photos 4-7; Overture height 8.3 m).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
