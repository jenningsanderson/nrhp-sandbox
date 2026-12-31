#!/usr/bin/env python3
"""Greeley County Courthouse (76000821), Harper and 3rd Sts., Tribune.
Evidence: NPS nomination Text + Photos read/viewed (photo 1 south front). Two-story rock-faced ashlar sandstone (Greeley Co. + white Hamilton Co. stone), galvanized-iron cornice/entablature with brackets, hipped-and-gabled asphalt-shingle roof (captain walk railing originally), 48x52 ft stated. South main entrance arched, projecting, recessed door with fanlight, two rectangular windows above, painted (white) pediment rising above ridge (painted clock originally). All apertures arched lintels with voussoirs/keystone; string courses at 1st-story keystone tops and 2nd-story keystone tops; quoined corners. Two windows each story either side of south projection incl. basement, fanlight in each flanking gable. East/west facades: two projecting gabled wings, centered stone chimney turning red brick above cornice, pilasters with galvanized triangular caps, eight windows across each story, exterior fire escapes. North: modern addition, large blocked arched opening, gable above, two windows each story either side.
MATCH: Chosen GERS score 62.6, dist 0.5 m, area 427.4 m2, OSM name "Old Greeley County Courthouse" (name-sim 0.93); margin 19.7 over the modern "Greeley County Court House" 21.6 m west (score 42.9) and sheriff office south-west (33.2) - both explicitly rejected as the modern/adjacent buildings the nomination mentions. Identity confident. Footprint bbox 20.5x22.5 m is larger than the stated 48x52 ft core, consistent with projecting wings + north addition in the outline; model uses footprint plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (angle 0, footprint axes are cardinal). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000821"; NAME="Greeley County Courthouse"; GERS="39a844f8-168b-4c1a-b0b1-ec853d6db1eb"
ANG=0.0; EAVE=8.8; TOTAL=13.2
WALL=[0.72, 0.63, 0.5, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.23, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-101.75047218333333,38.471344)
FOOTPRINTS=[
 {'gersId': '39a844f8-168b-4c1a-b0b1-ec853d6db1eb', 'version': 1, 'outline': [[-101.7503554, 38.4713891], [-101.7503554, 38.4714431], [-101.7505901, 38.4714431], [-101.7505901, 38.4713906], [-101.750572, 38.4713906], [-101.750572, 38.4713014], [-101.7505854, 38.4713014], [-101.7505854, 38.47124], [-101.7503574, 38.47124], [-101.7503574, 38.4712998], [-101.7503728, 38.4712998], [-101.7503728, 38.4713891], [-101.7503554, 38.4713891]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000021d8a7d2057059c06f18607a563c434021d8a7d2057059c062365c3f583c4340e30c0fab097059c062365c3f583c4340e30c0fab097059c02752f586563c4340c652245f097059c02752f586563c4340c652245f097059c08ec7b19a533c4340ba765897097059c08ec7b19a533c4340ba765897097059c09548a297513c4340f1530bdb057059c09548a297513c4340f1530bdb057059c040ce458d533c4340b5f3a21b067059c040ce458d533c4340b5f3a21b067059c06f18607a563c434021d8a7d2057059c06f18607a563c4340",-101.75047218333333,38.471344)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Fix round: massing shrunk to documented 48x52 ft core (14.6x15.8 m) plus
    # projecting wings/south projection/north addition, all INSIDE the Overture
    # outline (bbox 20.5x22.5 m with side notches). Steep hipped-and-gabled roof.
    CU,CU1,CV,CV1=-7.3,7.3,-7.9,7.9  # core
    s.walls(CU,CU1,CV,CV1,0,EAVE)
    s.roof_hip(CU,CU1,CV,CV1,EAVE,TOTAL,5.0,over=0.35)  # steep hip, rise 4.4 m
    # South entrance projection with its own steep gable
    s.box(-2.6,2.6,-9.6,CV,0,9.6,mat='wall')
    s.roof_gable(-2.6,2.6,-9.6,-5.5,9.6,12.2,axis='v',over=0.25)
    # Two projecting gabled wings on EACH east/west facade (Section 7), outer
    # faces at u=+-8.6 inside the outline notches; gables steep, axis u.
    for sx in (-1,1):
        for v0,v1 in ((-6.2,-1.8),(1.8,6.2)):
            a,b=sorted((sx*CU1,sx*8.6))
            s.box(a,b,v0,v1,0,EAVE,mat='wall')
            s.roof_gable(a-0.6 if sx<0 else a,b if sx<0 else b+0.6,v0,v1,EAVE,11.4,axis='u',over=0.2)
    # Modern north addition inside outline
    s.box(-2.2,2.2,CV1,10.8,0,3.2,mat='wall')
    # Stage 2: openings. South 2+2 per story flanking projection + basement.
    P=((2.6,-9.6),(-2.6,-9.6))
    s.win(P,0.5,2.0,0.4,3.6,'arch'); s.win(P,0.32,1.0,4.6,7.4,'arch'); s.win(P,0.68,1.0,4.6,7.4,'arch')
    for u in (-5.9,-3.9,3.9,5.9):
        seg=((u+0.9,CV),(u-0.9,CV))
        s.win(seg,0.5,1.15,0.7,3.4,'arch'); s.win(seg,0.5,1.15,4.5,7.6,'arch'); s.win(seg,0.5,0.95,0.0,0.65)
    # East/west: eight windows across EACH story, placed on the wing outer face
    # where a wing projects and on the core wall between/around wings, so all
    # eight read (none hidden inside wing boxes).
    for sx in (-1,1):
        for i in range(8):
            v=-6.9+i*1.97
            in_wing=(-6.2<=v<=-1.8) or (1.8<=v<=6.2)
            u=sx*(8.6 if in_wing else CU1)
            seg=((u,v-0.9),(u,v+0.9)) if sx>0 else ((u,v+0.9),(u,v-0.9))
            s.win(seg,0.5,1.05,0.8,3.5,'arch'); s.win(seg,0.5,1.05,4.6,7.7,'arch')
    N=((CU,CV1),(CU1,CV1))
    for t in (0.14,0.32,0.68,0.86):
        s.win(N,t,1.1,0.8,3.5,'arch'); s.win(N,t,1.1,4.6,7.7,'arch')
    s.win(N,0.5,2.2,4.4,8.2,'arch')  # blocked north arch
    # Stage 3: string courses/entablature on core, pediment+clock, fanlight
    # gables seated on south wall, tall centered chimneys, steps, fire escapes.
    s.band(CU,CU1,CV,CV1,3.75,4.05,mat='trim',off=0.09)
    s.band(CU,CU1,CV,CV1,7.95,8.25,mat='trim',off=0.09)
    s.band(CU,CU1,CV,CV1,8.55,8.8,mat='accent',off=0.14)  # iron entablature
    # White pediment crowning south projection: stepped triangle + clock disc
    s.box(-2.4,2.4,-9.72,-9.6,9.7,10.5,mat='trim')
    s.box(-1.7,1.7,-9.72,-9.6,10.5,11.2,mat='trim')
    s.box(-0.9,0.9,-9.72,-9.6,11.2,11.9,mat='trim')
    s.win(((-1.0,-9.72),(1.0,-9.72)),0.5,0.9,9.85,10.75,'disc',mat='accent')  # painted clock
    # Fanlights in flanking south gables: gable cheeks on the south wall line
    for u in (-4.9,4.9):
        s.box(u-1.6,u+1.6,CV-0.25,CV,8.8,10.1,mat='wall')
        s.roof_gable(u-1.6,u+1.6,CV-0.6,CV+1.6,10.1,11.3,axis='v',over=0.15)
        s.win(((u-0.8,CV-0.25),(u+0.8,CV-0.25)),0.5,0.9,9.05,9.95,'disc')
    # Tall centered stone-to-red-brick chimneys breaking the entablature E/W
    s.chimney(8.0,0,7.8,12.6,0.95,mat='accent'); s.chimney(-8.0,0,7.8,12.6,0.95,mat='accent')
    # Wing pilasters with galvanized triangular caps (stepped)
    for sx in (-1,1):
        for vc in (-4.0,4.0):
            a,b=sorted((sx*8.6,sx*8.85)); s.box(a,b,vc-0.3,vc+0.3,0,8.8,mat='wall')
            s.box(a,b,vc-0.45,vc+0.45,8.8,9.15,mat='accent')
    s.steps(P,0.5,w=3.0,top=0.5,n=3)
    s.rail(((8.75,-6.0),(8.75,6.0)),4.2,5.1,n=10); s.rail(((-8.75,6.0),(-8.75,-6.0)),4.2,5.1,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 13.2m (steep hip); see README evidence/heights note.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
