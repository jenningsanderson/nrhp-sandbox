#!/usr/bin/env python3
"""Perley, Moses P., House (100005432), Enosburg Falls, Franklin County, VT.
Evidence: Substitute nomination text via DocsLib/Wikipedia: 1903 Shingle + Colonial Revival house, 2.5-story wood frame, granite foundation, main block 51x35.5ft + rear ell 42ft.
Evidence: First story clapboard, second square-butt shingles flared over stringcourse; full-width facade porch, carriage/side porches, tapered Doric columns.
Evidence: Intersecting hipped asphalt roofs, hipped dormers all elevations, Palladian centre window, curved/canted bays; carriage house separate SW.
Match: confident: point-in footprint; house + ell in plan. Chosen c38ca35c-00f2-48c2-b9b4-0d9d65f576dc score 90.0 dist 0.0m.
Footprint problem: merged house/ell/porch footprint; separate carriage barn not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -18.6 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.60 HELD): porches with decks/rails/tapered columns, Palladian centre window, canted bay, hipped dormers, shingle flare over stringcourse."""
import sys
from pathlib import Path
REF="100005432"; NAME='Perley, Moses P., House'; GERS="c38ca35c-00f2-48c2-b9b4-0d9d65f576dc"
ANG=-18.6; EAVE=7.0; TOTAL=11.2
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.804133625, 44.910201074999996)
FOOTPRINTS=[
 {'gersId': 'c38ca35c-00f2-48c2-b9b4-0d9d65f576dc', 'version': 1, 'outline': [[-72.8038618, 44.9102357], [-72.8040281, 44.9102756], [-72.8040549, 44.9102195], [-72.8041316, 44.9102379], [-72.8041377, 44.910225], [-72.8042539, 44.9102529], [-72.8042806, 44.9101971], [-72.8042433, 44.9101882], [-72.8042486, 44.910177], [-72.8042105, 44.9101679], [-72.8042181, 44.9101521], [-72.8039344, 44.910084], [-72.8038618, 44.9102357]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000003d60c378723352c06a93799a8274464029a44632753352c0632c2ee98374464011ecaea2753352c03a5794128274464088eb62e4763352c0340aeeac82744640c3bef8fd763352c03480b740827446408d8b59e5783352c06a4bc22a83744640aa735655793352c0ffb4ac5681744640bce1e3b8783352c0411a040c81744640a4b61ecf783352c0234910ae807446406326512f783352c03b2fba61807446407b96314f783352c05ff12fdd7f744640480845a9733352c0724eeca17d7446403d60c378723352c06a93799a82744640",-72.804133625,44.910201074999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(5.0,19.1,-7.3,10.5,0,7.0)
    s.roof_hip(5.0,19.1,-7.3,10.5,7.0,10.2,4.5)
    s.walls(-10.8,5.0,-5.4,3.9,0,6.2)
    s.roof_hip(-10.8,5.0,-5.4,3.9,6.2,9.0,3.0)
    W(((5.0,-7.3),(19.1,-7.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2,'rect')
    W(((19.1,10.5),(5.0,10.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2,'rect')
    W(((5.0,10.5),(5.0,-7.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2,'rect')
    W(((19.1,-7.3),(19.1,10.5)),[0.167, 0.5, 0.833],1.05,1.0,3.2,'rect')
    W(((5.0,-7.3),(19.1,-7.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.3,6.6,'rect')
    W(((19.1,10.5),(5.0,10.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.3,6.6,'rect')
    W(((5.0,10.5),(5.0,-7.3)),[0.167, 0.5, 0.833],1.05,4.3,6.6,'rect')
    W(((19.1,-7.3),(19.1,10.5)),[0.167, 0.5, 0.833],1.05,4.3,6.6,'rect')
    W(((-10.8,-5.4),(5.0,-5.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.1,'rect')
    W(((5.0,3.9),(-10.8,3.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.1,'rect')
    W(((-10.8,3.9),(-10.8,-5.4)),[0.167, 0.5, 0.833],1.05,1.0,3.1,'rect')
    W(((5.0,-5.4),(5.0,3.9)),[0.167, 0.5, 0.833],1.05,1.0,3.1,'rect')
    W(((-10.8,-5.4),(5.0,-5.4)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,5.9,'rect')
    W(((5.0,3.9),(-10.8,3.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,5.9,'rect')
    W(((-10.8,3.9),(-10.8,-5.4)),[0.167, 0.5, 0.833],1.05,4.2,5.9,'rect')
    W(((5.0,-5.4),(5.0,3.9)),[0.167, 0.5, 0.833],1.05,4.2,5.9,'rect')
    s.win(((19.1,-7.3),(19.1,10.5)),0.5,1.25,0.25,2.85,'door')
    # full-width facade porch: deck, tapered Doric columns, rail, entablature
    s.box(17.8,20.3,-7.3,10.5,0,0.45,mat='trim')
    s.box(17.8,20.3,-7.3,10.5,3.15,3.5,mat='roof'); s.box(19.95,20.32,-7.3,10.5,2.82,3.16,mat='trim')
    for v in (-6.6,-3.2,0.2,3.6,7.0,9.9): s.column(20.0,v,0.45,3.15,r=0.17)
    s.rail(((20.15,-7.0),(20.15,10.2)),0.45,1.3,n=25)
    for u in (8,12,16):  # hipped dormers
        s.dormer(u,-6.2,'S',7.6,w=1.3,h=1.3,depth=1.4); s.roof_hip(u-0.8,u+0.8,-7.1,-5.4,9.55,10.25,0.55)
    # carriage/side porch on ell
    s.box(-10.8,-4.0,-7.1,-5.4,0,0.45,mat='trim'); s.roof_shed_v(-10.8,-4.0,-7.1,-5.4,2.8,3.35)
    for u in (-10.3,-7.4,-4.5): s.column(u,-6.85,0.45,2.85,r=0.14)
    s.rail(((-10.5,-7.0),(-4.3,-7.0)),0.45,1.3,n=15)
    for u,v in [(10,1.5),(15,1.5)]: s.chimney(u,v,9.4,11.2,w=0.8,mat='wall')
    s.band(5.0,19.1,-7.3,10.5,3.55,3.9,mat='trim',off=0.09)
    # Palladian centre window, facade upper floor
    s.win(((19.1,-7.3),(19.1,10.5)),0.5,1.7,4.25,6.75,'arch')
    s.win(((19.1,-7.3),(19.1,10.5)),0.415,0.8,4.35,6.1); s.win(((19.1,-7.3),(19.1,10.5)),0.585,0.8,4.35,6.1)
    # canted bay, side elevation, two stories
    s.prism([(8.2,-8.55),(11.8,-8.55),(12.6,-7.3),(7.4,-7.3)],0,6.7,mat='wall',cap='roof')
    for h0,h1 in ((1.0,3.2),(4.3,6.5)):
        s.win(((8.2,-8.55),(11.8,-8.55)),0.5,1.6,h0,h1)
        s.win(((7.4,-7.3),(8.2,-8.55)),0.5,0.85,h0,h1); s.win(((11.8,-8.55),(12.6,-7.3)),0.5,0.85,h0,h1)
    s.band(5.0,19.1,-7.3,10.5,3.9,4.18,mat='roof',off=0.1)  # shingle flare over stringcourse
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m; Overture height 8.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
