#!/usr/bin/env python3
"""Second Free Baptist Church (90000387), Main St., S of Church St., Alton.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). 1853-54 Italianate church, NE gable front to Main St: main block flush-boarded front/clapboard sides, bracketed box cornice, front side bays tall frames 6/6 sash below louvred blinds above, 3 tall 16/16 windows each lateral facade; tall 3-storey square tower projecting centre front, double doors+transom, very tall triple louver front, double louvers other sides, Gothic-arch parapet with quatrefoil projections, tall pyramidal spire with knob; rear organ+rear shed additions; 1.5-storey chapel wing SE, hip SE/gable NW, double 4/4 windows, exterior brick chimney SE end, small closet+vestibule on street facade. Text read; photo render incomplete.
MATCH: confident: top score 39.2 dist 0.8m (margin over 18.2), 370.6m2 L-outline = main+chapel+rear additions. GERS 5b6e21ff-d3e0-4bbc-9e42-f7f3e8d3329c v2 score 39.2 dist 0.8m area 370.6m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor=footprint ring vertex-mean, never NRHP point [-71.22006337299996, 43.455049528000075].
Frame u at -57deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="90000387"; NAME="Second Free Baptist Church"; GERS="5b6e21ff-d3e0-4bbc-9e42-f7f3e8d3329c"
ANG=-57; EAVE=5.8; TOTAL=20.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.26, 0.26, 0.28, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.22019436000001,43.454981329999995)
FOOTPRINTS=[{'gersId': '5b6e21ff-d3e0-4bbc-9e42-f7f3e8d3329c', 'version': 2, 'outline': [[-71.2201385, 43.4550603], [-71.2201771, 43.4550839], [-71.220297, 43.4550189], [-71.2202848, 43.4549968], [-71.220362, 43.4549585], [-71.220232, 43.4548139], [-71.2201263, 43.4548625], [-71.2201893, 43.4549363], [-71.2200429, 43.4550101], [-71.2200937, 43.4550721], [-71.2201385, 43.4550603]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000cb85cabf16ce51c09e1a796a3fba454000f5b06117ce51c0d3b7713040ba45400b9a965819ce51c0ec472f0f3eba454094f36a2519ce51c070e4cb553dba4540fed137691ace51c0c34483143cba45401762f54718ce51c01322855737ba454054df9e8c16ce51c0a1d634ef38ba4540779bdc9417ce51c0b221495a3bba4540e3cdd02e15ce51c0c36c5dc53dba454090e3e20316ce51c0396975cd3fba4540cb85cabf16ce51c09e1a796a3fba4540",-71.22019436000001,43.454981329999995)
T,_th=uv_transform(ANG)
F=((-8.7,12.3),(4.0,12.3)); Lf=((-8.7,-5.2),(-8.7,12.3)); Rt=((4.0,12.3),(4.0,-5.2)); CF=((4.0,-2.5),(14.0,-2.5)); CE=((14.0,-12.6),(14.0,-2.5)); CB=((14.0,-12.6),(4.0,-12.6))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.7,4.0,-5.2,12.3,0,EAVE); s.roof_gable(-8.7,4.0,-5.2,12.3,EAVE,9.6,axis='v',over=.35)
    s.walls(4.0,14.0,-12.6,-2.5,0,4.6); s.roof_hip(4.0,14.0,-12.6,-2.5,4.6,7.4,3.2,over=.3)
    s.walls(-5.3,4.4,-12.7,-5.2,0,3.4); s.roof_shed_v(-5.3,4.4,-12.7,-5.2,3.1,4.0,over=.2)
    s.walls(-4.6,-.2,9.8,13.1,0,13.4); s.box(-4.95,-.2+.35,9.45,13.45,13.4,14.1,mat='trim')
    s.pyramid(-2.4,11.45,2.0,1.5,14.1,19.6,mat='wall'); s.cone(-2.4,11.45,.3,19.6,TOTAL,mat='accent',seg=8)
    s.win(F,.13,1.3,.9,5.0); s.win(F,.87,1.3,.9,5.0)
    for t in (.24,.5,.76): s.win(Lf,t,1.4,1.1,5.0); s.win(Rt,t,1.4,1.1,5.0)
    TF=((-4.6,13.1),(-.2,13.1)); s.win(TF,.5,2.0,0,3.6,'door'); s.win(TF,.5,2.2,6.2,12.6)
    for seg in [((-.2,9.8),(-4.6,9.8)),((-4.6,9.8),(-4.6,13.1)),((-.2,13.1),(-.2,9.8))]: s.win(seg,.5,1.6,10.2,12.8)
    s.win(CF,.72,1.8,1.2,3.6); s.win(CF,.3,1.1,0,2.6,'door')
    for t in (.3,.7): s.win(CE,t,1.8,1.2,3.6)
    for t in (.22,.5,.78): s.win(CB,t,1.8,1.2,3.6)
    s.band(-8.7,4.0,-5.2,12.3,5.25,EAVE,mat='trim',off=.12); s.brackets(((-8.7,12.65),(4.0,12.65)),5.75,n=12)
    s.band(4.0,14.0,-12.6,-2.5,4.15,4.6,mat='trim',off=.1); s.band(-8.7,4.0,-5.2,12.3,0,.65,mat='accent',off=.05)
    s.box(13.7,14.35,-8.2,-6.9,0,7.8,mat='accent'); s.chimney(9.0,-10.5,5.8,8.0,.7,mat='accent')
    s.box(-4.9,.1,13.1,14.0,0,.5,mat='trim'); s.steps(((-4.6,14.0),(-.2,14.0)),.5,w=3.6,top=.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 20.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
