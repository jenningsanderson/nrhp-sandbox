#!/usr/bin/env python3
"""Curtis Paper Mill Workers' Houses (284-298 Curtis Lane, Newark).
Evidence: NPS Text Sec.7 + Photos 33-39 viewed. Three 2.5-story frame/weatherboard buildings on
stone rubble foundations, 6/6 sash (2/2 at No.298), interior chimneys, shed-roof frame porches at
central entries, 1-story rear sheds per unit. South building 284/286+288/290 (four units) with two
cross gables, pair of end windows over each entry; middle 294/296 (two units) continuous gable
parallel to Curtis Lane; north No.298 superintendent's house, 3-bay north facade, portico with
scroll brackets, SW porch, east 1-story addition. MATCH REASSIGNED (all three): matches-file top
candidate 99baf4d2 (score 49.6, dist 20.4 m, 201.6 m2) sits ~240 m SW of the houses -- NRHP
point/polygon are displaced. Chosen the three Overture footprints actually named 'Curtis Paper Mill
Workers' Houses' at Curtis Lane (39.6908,-75.7489): 6751c36b v2 214.5 m2 (south, four-unit),
def902c4 v2 192.3 m2 (middle), 8480c1d8 v2 134.0 m2 (north superintendent). Identity confident by
exact name x3 + form/size order. Anchor = primary (south) ring vertex-mean, unverified.
Frame u at -10 deg from east, v 90 deg CCW; anchor = primary footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import sys
from pathlib import Path
REF="82002340"; NAME="Curtis Paper Mill Workers' Houses"; GERS="6751c36b-7350-4ad0-9712-e2161bfbde49"
ANG=-10; EAVE=6.0; TOTAL=8.8
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.2, 0.22, 0.26, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.74886404615384, 39.690726738461535)
FOOTPRINTS=[
 {'gersId': '6751c36b-7350-4ad0-9712-e2161bfbde49', 'version': 2, 'outline': [[-75.7489222, 39.6908235], [-75.7489823, 39.6906552], [-75.7488974, 39.6906353], [-75.7488911, 39.6906531], [-75.7488241, 39.6906397], [-75.7488055, 39.6906914], [-75.7488737, 39.6907037], [-75.7488605, 39.6907379], [-75.7487932, 39.6907223], [-75.748776, 39.690773], [-75.7488442, 39.6907852], [-75.7488402, 39.6908038], [-75.7489222, 39.6908235]]},
 {'gersId': 'def902c4-6217-45f0-9ae2-137a08e48e3a', 'version': 2, 'outline': [[-75.7488648, 39.6910116], [-75.7489172, 39.690847], [-75.7488008, 39.6908251], [-75.7487484, 39.6909896], [-75.7488648, 39.6910116]]},
 {'gersId': '8480c1d8-7b59-491f-a626-83f4c04a168f', 'version': 2, 'outline': [[-75.7487157, 39.6911116], [-75.7488704, 39.6911319], [-75.7488901, 39.6910431], [-75.7487354, 39.6910227], [-75.7487157, 39.6911116]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e50f6157eeef52c075e789e76cd843401af27453efef52c0fb67bc6367d84340ce435cefedef52c0487bcdbc66d84340fdb0efd4edef52c0c5b01e5267d8434039fdeabbecef52c0dd68b6e166d843402864e76decef52c07150679368d843406995f48bedef52c0f45c95fa68d843400a319754edef52c0ca4d79196ad84340e65d503aecef52c0178f9c9669d84340e7012cf2ebef52c0dbfae93f6bd8434027333910edef52c0c94741a66bd84340873b72ffecef52c0ec7948426cd84340e50f6157eeef52c075e789e76cd84340',-75.74886404615384,39.690726738461535)
T,_th=uv_transform(ANG)

def massing(s):
    # u ESE (west front at low u), v NNE along Curtis Lane. Three buildings south->north
    # south four-unit row 284-290: main block + two rear (east) shed blocks in footprint
    s.box(-8.8,6.7,-10.7,9.9,0,0.35,mat='trim')
    s.walls(-8.6,0.5,-10.5,9.7,0,6.0)
    s.roof_gable(-8.6,0.5,-10.5,9.7,6.0,8.8,axis="v",over=0.4)  # ridge parallel to lane
    for v0,v1 in ((-8.9,-2.7),(0.6,6.7)):
        s.walls(0.5,6.3,v0,v1,0,3.0)  # 1-story rear sheds per unit
        s.roof_shed_u(0.5,6.3,v0,v1,3.6,2.9,over=0.25)
    # middle two-unit row 294/296: stage-5 carves the documented 1-story rear
    # sheds out of the merged rectangle so the rear elevation reads (text).
    s.walls(-6.8,2.2,11.6,31.0,0,6.0)
    s.roof_gable(-6.8,2.2,11.6,31.0,6.0,8.8,axis="v",over=0.4)  # continuous gable parallel to lane (text)
    for v0,v1 in ((12.6,20.6),(21.8,30.0)):
        s.walls(2.2,4.7,v0,v1,0,3.0)  # 1-story rear shed per unit
        s.roof_shed_u(2.2,4.7,v0,v1,3.6,2.9,over=0.25)
    # north superintendent's house No.298 + documented east 1-story addition
    s.walls(-8.3,2.9,34.1,44.1,0,6.2)
    s.roof_gable(-8.3,2.9,34.1,44.1,6.2,9.0,axis="u",over=0.45)  # gable at each wing, ridge E-W (Photo 38)
    s.walls(2.9,5.2,34.1,44.1,0,3.0)  # east 1-story addition (text/Photo 38)
    s.roof_shed_u(2.9,5.2,34.1,44.1,3.6,2.9,over=0.25)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    # south row west front: regularly spaced 6/6 sash, two central entries
    for v in (-8.5,-5.5,-1.5,1.5,5.5,8.0):
        W(((-8.6,-10.5),(-8.6,9.7)),[(v+10.5)/20.2],0.95,1.0,2.9); W(((-8.6,-10.5),(-8.6,9.7)),[(v+10.5)/20.2],0.95,3.9,5.7)
    for v in (-3.5,3.5): W(((-8.6,-10.5),(-8.6,9.7)),[(v+10.5)/20.2],1.05,0.15,2.6,"door")
    # middle row west front
    for v in (14.5,17.5,21.3,25.0,28.5):
        W(((-6.8,11.6),(-6.8,31.0)),[(v-11.6)/19.4],0.95,1.0,2.9); W(((-6.8,11.6),(-6.8,31.0)),[(v-11.6)/19.4],0.95,3.9,5.7)
    for v in (19.4,23.2): W(((-6.8,11.6),(-6.8,31.0)),[(v-11.6)/19.4],1.05,0.15,2.6,"door")
    # gable ends of rows, both floors
    for u in (-6.0,-2.0):
        W(((u,-10.5),(u+0.9,-10.5)),[0.5],0.85,1.0,2.9); W(((u,-10.5),(u+0.9,-10.5)),[0.5],0.85,3.9,5.7)
        W(((u,11.6),(u+0.9,11.6)),[0.5],0.85,1.0,2.9); W(((u,11.6),(u+0.9,11.6)),[0.5],0.85,3.9,5.7)
        W(((u,31.0),(u+0.9,31.0)),[0.5],0.85,1.0,2.9); W(((u,31.0),(u+0.9,31.0)),[0.5],0.85,3.9,5.7)
    # REAR (east) elevations, stage-5: regular sash rhythm mirrored from fronts.
    # south row: upper sash on main east wall above shed roofs + shed openings
    for v in (-8.5,-5.5,-1.5,1.5,5.5,8.0):
        W(((0.5,-10.5),(0.5,9.7)),[(v+10.5)/20.2],0.95,3.9,5.7)
    for v0,v1 in ((-8.9,-2.7),(0.6,6.7)):
        for t in (0.25,0.75): W(((6.3,v0),(6.3,v1)),[t],0.9,0.9,2.5)
        W(((6.3,v0),(6.3,v1)),[0.5],1.0,0.15,2.5,"door")  # rear shed door per pair of units
        W(((0.5,v0),(6.3,v0)),[0.5],0.85,0.9,2.5); W(((0.5,v1),(6.3,v1)),[0.5],0.85,0.9,2.5)
    # middle row: upper sash above rear sheds + shed windows/doors
    for v in (14.5,17.5,21.3,25.0,28.5):
        W(((2.2,11.6),(2.2,31.0)),[(v-11.6)/19.4],0.95,3.9,5.7)
    for v0,v1 in ((12.6,20.6),(21.8,30.0)):
        for t in (0.22,0.78): W(((4.7,v0),(4.7,v1)),[t],0.9,0.9,2.5)
        W(((4.7,v0),(4.7,v1)),[0.5],1.0,0.15,2.5,"door")
        W(((2.2,v0),(4.7,v0)),[0.5],0.8,0.9,2.5); W(((2.2,v1),(4.7,v1)),[0.5],0.8,0.9,2.5)
    # superintendent: 3-bay north facade (v=44.1), centre door; west + east sides
    W(((-8.3,44.1),(5.2,44.1)),[0.2,0.8],1.0,1.0,3.0); W(((-8.3,44.1),(5.2,44.1)),[0.16,0.42,0.66],1.0,4.0,5.8)
    W(((-8.3,44.1),(5.2,44.1)),[0.5],1.1,0.15,2.7,"door")
    for v in (36.5,39.1,41.7):
        W(((-8.3,34.1),(-8.3,44.1)),[(v-34.1)/10.0],0.95,1.0,3.0); W(((-8.3,34.1),(-8.3,44.1)),[(v-34.1)/10.0],0.95,4.0,5.8)
        W(((5.2,34.1),(5.2,44.1)),[(v-34.1)/10.0],0.95,0.9,2.6)  # east addition sash
        W(((2.9,34.1),(2.9,44.1)),[(v-34.1)/10.0],0.95,4.0,5.8)  # main east upper sash above addition
    W(((5.2,34.1),(5.2,44.1)),[0.5],1.0,0.15,2.5,"door")  # addition rear door
    for u in (-6.0,-2.0): W(((u,34.1),(u+0.9,34.1)),[0.5],0.9,1.0,3.0); W(((u,34.1),(u+0.9,34.1)),[0.5],0.9,4.0,5.8)
def refine(s):
    # two cross gables on south row over entries (text), pair of end windows each
    for cv in (-3.5,3.5):
        s.roof_gable(-9.1,-1.2,cv-2.6,cv+2.6,6.0,8.6,axis="u",over=0.25)  # projecting cross gable
        s.win(((-9.1,cv-2.6),(-9.1,cv+2.6)),0.36,0.75,6.3,7.9); s.win(((-9.1,cv-2.6),(-9.1,cv+2.6)),0.64,0.75,6.3,7.9)
    # shed-roof porches at central entries, square/turned posts
    for (u,v) in ((-8.6,-3.5),(-8.6,3.5),(-6.8,19.4),(-6.8,23.2)):
        s.roof_shed_u(u-2.0,u,v-1.9,v+1.9,2.85,3.35,over=0.12)
        s.column(u-1.8,v-1.7,0.35,2.85,0.09); s.column(u-1.8,v+1.7,0.35,2.85,0.09)
        s.box(u-2.0,u,v-1.9,v+1.9,0,0.35,mat='trim')
    # superintendent north portico + SW porch
    s.box(-3.6,0.5,44.1,46.1,3.15,3.45,mat='trim')  # molded cornice portico roof
    for u in (-3.3,0.2): s.column(u,45.8,0.35,3.15,0.11)
    s.steps(((-8.3,44.1),(5.2,44.1)),0.5,w=2.0,top=0.4,n=3)
    s.roof_shed_u(-10.3,-8.3,34.3,38.5,2.9,3.4,over=0.12)
    for v in (34.6,38.2): s.column(-10.0,v,0.35,2.9,0.09)
    # interior chimneys centre/ends (text; Photos 34-38)
    for (u,v) in ((-4.0,-9.0),(-4.0,0.0),(-4.0,8.7),(-1.0,13.0),(-1.0,29.5),(-1.5,39.1)):
        s.chimney(u,v,7.6,9.6,w=0.75)
    s.band(-8.3,2.9,34.1,44.1,5.9,6.2,mat='trim',off=0.09)  # molded box cornice, No.298 main block

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m (2.5 stories), ridge 8.8 m from Photos 33-39; Overture heights 4.2-4.9 m are below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
