""" Henry, William, House (88001302), Bennington, Bennington County, VT.
1769 5-bay centre-hall main block 38ft8 x 29ft4, 2.5-story wood frame clapboard on fieldstone, 12/12 first-floor and 6/6 second-floor sash (Sec.7).
c.1797 projecting 3-bay north section and shallower east roof slope framing 2-story front porch on monumental posts; 1-story shed-roof rear addition west; ballroom above.
Match: matched score 67.0, 3.0m, polygon-overlap 1.00 on River Rd. Footprint problem: oversize rectangular footprint (593m2, 25.7x22.9m) merges house, porch and additions and may include adjacent outbuilding; masses inset within it; Overture height 4.7m disagrees.
Frame u at -4.2 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='88001302'; NAME='Henry, William, House'; GERS='3bd2753b-18b5-423f-bdc9-c23e00810fce'
ANG=-4.2; EAVE=7.0; TOTAL=10.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.25529235,42.9084047)
FOOTPRINTS=[{"gersId":'3bd2753b-18b5-423f-bdc9-c23e00810fce',"version":1,"outline":[[-73.2554394, 42.9085167], [-73.2554593, 42.9083097], [-73.2551454, 42.9082927], [-73.2551253, 42.9084997], [-73.2554394, 42.9085167]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('0103000000010000000500000008477f1e595052c0572f75464a74454061bdf671595052c0dd11047e43744540642e5f4d545052c007d968ef4274454076f810f9535052c081f6d9b74974454008477f1e595052c0572f75464a744540',-73.25529235,42.9084047)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(2.38,11.32,-5.89,5.89,0,7.0,mat='wall')
    s.roof_gable(2.38,11.32,-5.89,5.89,7.0,10.2,axis="v")
    s.walls(2.38,10.29,5.89,9.6,0,6.4,mat='wall')
    s.roof_gable(2.38,10.29,5.89,9.6,6.4,9.2,axis="v")
    s.walls(-3.6,2.38,-4.6,4.6,0,3.6,mat='wall')
    s.roof_shed_v(-3.6,2.38,-4.6,4.6,3.6,4.6)    # identity / openings
    s.win(((11.32,-6.17),(11.32,6.17)),0.1,0.95,0.9,3.3,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.3,0.95,0.9,3.3,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.7,0.95,0.9,3.3,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.9,0.95,0.9,3.3,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.1,0.95,4.6,6.6,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.3,0.95,4.6,6.6,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.5,0.95,4.6,6.6,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.7,0.95,4.6,6.6,kind='rect')
    s.win(((11.32,-6.17),(11.32,6.17)),0.9,0.95,4.6,6.6,kind='rect')
    s.win(((-0.99,-7.34),(10.25,-7.34)),0.25,0.95,0.9,3.3,kind='rect')
    s.win(((-0.99,-7.34),(10.25,-7.34)),0.75,0.95,0.9,3.3,kind='rect')
    s.win(((-0.99,-7.34),(10.25,-7.34)),0.25,0.95,4.6,6.6,kind='rect')
    s.win(((-0.99,-7.34),(10.25,-7.34)),0.75,0.95,4.6,6.6,kind='rect')
    s.win(((-0.99,7.34),(10.25,7.34)),0.25,0.95,0.9,3.3,kind='rect')
    s.win(((-0.99,7.34),(10.25,7.34)),0.75,0.95,0.9,3.3,kind='rect')
    s.win(((-0.99,7.34),(10.25,7.34)),0.25,0.95,4.6,6.6,kind='rect')
    s.win(((-0.99,7.34),(10.25,7.34)),0.75,0.95,4.6,6.6,kind='rect')
    s.win(((-2.06,-6.17),(-2.06,6.17)),0.25,0.95,0.9,3.3,kind='rect')
    s.win(((-2.06,-6.17),(-2.06,6.17)),0.75,0.95,0.9,3.3,kind='rect')
    s.win(((-2.06,-6.17),(-2.06,6.17)),0.25,0.95,4.6,6.6,kind='rect')
    s.win(((-2.06,-6.17),(-2.06,6.17)),0.75,0.95,4.6,6.6,kind='rect')
    s.win(((11.32,-6.46),(11.32,6.46)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(2.38,11.32,-5.89,5.89,0,0.55,mat="accent",off=0.06)
    s.band(2.38,11.32,-5.89,5.89,6.55,7.0,mat="trim",off=0.10)
    s.box(11.32,13.52,-5.87,5.87,3.35,3.6,mat="trim")
    s.column(13.27,-5.58,0.0,3.35,r=0.16,mat="trim")
    s.column(13.27,-2.79,0.0,3.35,r=0.16,mat="trim")
    s.column(13.27,0.0,0.0,3.35,r=0.16,mat="trim")
    s.column(13.27,2.79,0.0,3.35,r=0.16,mat="trim")
    s.column(13.27,5.58,0.0,3.35,r=0.16,mat="trim")
    s.chimney(0.0,0.0,7.6,9.8,w=0.85)
    s.steps(((11.32,-6.46),(11.32,6.46)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: documented-size masses (above) + 2-story porch on monumental posts
    s.box(11.32,13.7,-5.89,5.89,3.45,3.7,mat="trim")  # upper porch deck
    s.roof_shed_u(11.32,13.85,-6.1,6.1,7.15,6.35)  # shallower east roof slope over porch
    for v in (-5.58,-2.79,0.0,2.79,5.58):
        s.column(13.45,v,0,6.35,r=0.27,mat="trim")  # monumental posts, both storeys
        s.box(13.2,13.7,v-0.32,v+0.32,3.45,3.85,mat="trim")
    s.rail(((13.45,-5.58),(13.45,5.58)),3.7,4.6,n=17)  # upper porch rail
    s.band(2.38,11.32,-5.89,5.89,0,0.8,mat="accent",off=0.08)  # fieldstone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.2m; Overture height 4.7; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
