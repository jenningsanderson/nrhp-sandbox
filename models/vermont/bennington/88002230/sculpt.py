""" Hard, Zera, House (88002230), Manchester, Bennington County, VT.
c.1840 Greek Revival farmhouse: 2.5-story main block, gable end west to road, 3-bay front with sidehall entrance in southern bay, 6/6 sash with dark-green shutters, grey slate roof (Sec.7).
Attic story set forward over full portico on four slender fluted Doric columns, pediment with semi-elliptical window; lower south ell (raised c.1880, near-flat roof) and rear additions; T-plan.
Match: matched score 106.2, point-in-footprint, name 'Hard Farm Homestead'. Footprint problem: footprint merges main block, ell and additions; Soper-Hard Cape across River Rd not modelled.
Frame u at -12.5 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='88002230'; NAME='Hard, Zera, House'; GERS='9455afa4-55d6-4f6c-8952-416ee1732257'
ANG=-12.5; EAVE=7.6; TOTAL=10.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.08161403125,43.13027670625)
FOOTPRINTS=[{"gersId":'9455afa4-55d6-4f6c-8952-416ee1732257',"version":1,"outline":[[-73.0815839, 43.1303975], [-73.081739, 43.1304224], [-73.0817596, 43.1303544], [-73.0817097, 43.1303463], [-73.081735, 43.1302623], [-73.0816746, 43.1302525], [-73.0816896, 43.1302028], [-73.0815831, 43.1301857], [-73.0815899, 43.1301631], [-73.081533, 43.130154], [-73.08152, 43.1301973], [-73.0815159, 43.1301967], [-73.0814939, 43.1302696], [-73.0815662, 43.1302812], [-73.0815403, 43.1303667], [-73.0815908, 43.1303748], [-73.0815839, 43.1303975]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000110000005498adab384552c076fd82ddb0904540b2f336363b4552c03a5563aeb190454094089e8c3b4552c0e271f673af904540065152bb3a4552c0cad30330af90454011fc6f253b4552c06c335f6fac9045407dfa19283a4552c072dc291dac904540181b04673a4552c07fec3f7caa904540019a52a8384552c014f4cdeca9904540c50bd8c4384552c0afd2382fa9904540dd2230d6374552c0c7b8e2e2a8904540137ea99f374552c085c31c4eaa904540a826778e374552c008461449aa904540b4d43032374552c0ddd49bacac904540605d7061384552c04ea4ea0dad9045409673cef4374552c0657e24dbaf904540e3699ec8384552c07c1c171fb09045405498adab384552c076fd82ddb0904540',-73.08161403125,43.13027670625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-12.02,1.8,1.37,12.81,0,7.6,mat='wall')
    s.walls(1.8,8.31,2.4,11.8,0,6.4,mat='wall')
    s.roof_gable(-12.02,1.8,1.37,12.81,7.6,10.4,axis="u")
    s.roof_shed_u(1.8,8.31,2.4,11.8,6.4,7.2)
    s.walls(-7.5,5.5,-9.6,1.37,0,5.1,mat='wall')
    s.roof_shed_v(-7.5,5.5,-9.6,1.37,5.45,5.1)    # identity / openings
    s.win(((-12.02,2.29),(-12.02,11.89)),0.167,1.05,0.6,3.6,kind='rect')
    s.win(((-12.02,2.29),(-12.02,11.89)),0.833,1.05,0.6,3.6,kind='rect')
    s.win(((-12.02,2.29),(-12.02,11.89)),0.167,1.05,4.4,7.4,kind='rect')
    s.win(((-12.02,2.29),(-12.02,11.89)),0.5,1.05,4.4,7.4,kind='rect')
    s.win(((-12.02,2.29),(-12.02,11.89)),0.833,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.125,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.375,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.625,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.875,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.125,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.375,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.625,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,1.37),(6.68,1.37)),0.875,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.125,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.375,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.625,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.875,1.05,0.6,3.6,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.125,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.375,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.625,1.05,4.4,7.4,kind='rect')
    s.win(((-10.39,12.81),(6.68,12.81)),0.875,1.05,4.4,7.4,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.125,1.05,0.6,3.6,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.375,1.05,0.6,3.6,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.625,1.05,0.6,3.6,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.875,1.05,0.6,3.6,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.125,1.05,4.4,7.4,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.375,1.05,4.4,7.4,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.625,1.05,4.4,7.4,kind='rect')
    s.win(((8.31,2.29),(8.31,11.89)),0.875,1.05,4.4,7.4,kind='rect')
    s.win(((-12.02,2.06),(-12.02,12.12)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-12.02,1.8,1.37,12.81,0,0.55,mat="accent",off=0.06)
    s.band(-12.02,1.8,1.37,12.81,7.15,7.6,mat="trim",off=0.10)
    s.box(-14.62,-12.02,2.51,11.67,6.75,7.0,mat="trim")
    s.column(-14.37,2.74,0.0,6.75,r=0.16,mat="trim")
    s.column(-14.37,5.64,0.0,6.75,r=0.16,mat="trim")
    s.column(-14.37,8.54,0.0,6.75,r=0.16,mat="trim")
    s.column(-14.37,11.44,0.0,6.75,r=0.16,mat="trim")
    s.roof_gable(-14.62,-12.02,2.51,11.67,7.0,8.6,axis="u",gable="trim")
    s.chimney(-1.86,0.87,8.2,10.0,w=0.85)
    s.steps(((-12.02,2.06),(-12.02,12.12)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: pediment window, Doric capitals/fluting, dark-green shutters
    s.win(((-14.62,4.6),(-14.62,9.6)),0.5,2.6,7.15,8.35,kind="arch")  # semi-elliptical pediment window
    for v in (2.74,5.64,8.54,11.44):
        s.box(-14.65,-14.1,v-0.3,v+0.3,6.35,6.78,mat="trim")  # Doric capitals
        s.box(-14.62,-14.5,v-0.05,v+0.05,0.3,6.35,mat="accent")  # fluting shadow
    for v in (3.9,7.09,10.28):
        for z0,z1 in [(0.7,3.4),(4.5,7.1)]:
            s.box(-12.1,-11.96,v-1.0,v-0.68,z0,z1,mat="accent"); s.box(-12.1,-11.96,v+0.68,v+1.0,z0,z1,mat="accent")  # shutters
    for u in (-9,-5,-1):
        s.win(((u-1.3,-9.6),(u+1.3,-9.6)),0.5,0.95,0.9,3.2); s.win(((u-1.3,-9.6),(u+1.3,-9.6)),0.5,0.95,3.7,4.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 10.4m; Overture height 8.5; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
