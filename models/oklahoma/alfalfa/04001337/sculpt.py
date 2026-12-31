#!/usr/bin/env python3
"""Cherokee Friends Church (04001337), 120 S. Pennsylvania, Cherokee.
Evidence: 1919/20 two-story red-brick Craftsman church, irregular L footprint square center with two gabled wings at 90 degrees, square pyramidal-roof entry tower inset in crotch with canted arched entry, pyramidal center/rear roofs, exposed rafter tails/knee braces, 50+ stained-glass windows regular ranks, corbelled crosses, brick buttresses limestone caps, upper tower/core lighter siding. Photos 1-4 viewed.
MATCH: identity_held assumptive nearest 7.7m score32.3; footprint is 81m2 fragment of church (ML split/truncated), full L modelled anchored on fragment extending SE toward NRHP point; other candidates are neighbouring houses. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="04001337"; NAME="Cherokee Friends Church"; GERS="1d88e79c-cf55-4b88-bd1c-251072923d3e"
ANG=0; EAVE=7.4; TOTAL=10.2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-98.35425677,36.75700810)
FOOTPRINTS=[
 {'gersId': '1d88e79c-cf55-4b88-bd1c-251072923d3e', 'version': 4, 'outline': [[-98.3541981, 36.7570173], [-98.3541991, 36.7570473], [-98.3543277, 36.7570445], [-98.3543249, 36.7569608], [-98.3542445, 36.7569625], [-98.3542463, 36.7570162], [-98.3541981, 36.7570173]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008bf3812eab9658c0cc0061f1e560424073b1b332ab9658c0378309ede660424048e4164ead9658c0ef8e8cd5e6604240246a5842ad9658c0502d6c17e46042406c921ff1ab9658c032e6ae25e4604240a84eacf8ab9658c067c526e8e56042408bf3812eab9658c0cc0061f1e5604240",-98.35425677,36.75700810)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: L wings + square center + entry tower
    s.walls(-12,2,-3,6,0,EAVE); s.roof_gable(-12,2,-3,6,EAVE,9.6,axis='u',over=0.55)
    s.walls(2,14,-14,-2,0,EAVE); s.roof_gable(2,14,-14,-2,EAVE,9.6,axis='v',over=0.55)
    s.walls(-2,8,-8,2,0,8.4); s.pyramid(3,-3,5.4,5.4,8.4,11.0)
    s.walls(0,6,-6,0,0,9.4); s.pyramid(3,-3,3.6,3.6,9.4,11.8)
    # stage2 openings: stained-glass ranks south/west wings, tower entry
    S=((14,-14),(2,-14)); W=((-12,6),(-12,-3)); N=((-12,6),(2,6)); E=((14,-2),(14,-14))
    for seg,ts in ((S,(0.2,0.42,0.62,0.84)),(W,(0.25,0.5,0.75)),(N,(0.25,0.5,0.75)),(E,(0.3,0.55,0.8))):
        for t in ts:
            s.win(seg,t,1.15,1.1,3.2,'arch'); s.win(seg,t,1.15,4.5,6.9,'arch')
    s.win(((0,-6),(6,-6)),0.5,1.7,0.2,3.4,'arch')
    s.win(((0,-6),(6,-6)),0.5,1.0,4.6,6.6,'arch')
    for t in (0.35,0.65): s.win(((0,0),(6,0)),t,0.95,7.4,9.0)
    # stage3 buttresses, belt courses, vents, chimney
    for u,v in ((-12,-3),(-12,6),(14,-14),(14,-2),(2,-14)):
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,2.4,mat='wall'); s.box(u-0.55,u+0.55,v-0.55,v+0.55,2.4,2.65,mat='trim')
    s.band(-12,2,-3,6,3.55,3.8,mat='accent',off=0.07); s.band(2,14,-14,-2,3.55,3.8,mat='accent',off=0.07)
    s.win(S,0.42,0.8,8.0,8.9,'arch'); s.win(S,0.62,0.8,8.0,8.9,'arch')
    s.chimney(12,-4,8.4,10.6,0.8)


    # stage5 fix (judge: inset tower/canted arched entry + stained-glass ranks do not read; fragment footprint unchanged)
    s.box(1.7,4.3,-7.35,-5.9,0,3.7,mat='wall')
    s.pyramid(3,-6.6,1.55,0.95,3.7,4.65)
    s.win(((1.7,-7.45),(4.3,-7.45)),0.5,1.8,0.12,3.45,'arch')
    s.win(((0,-6.12),(6,-6.12)),0.5,1.25,4.45,6.95,'arch',mat='roof')
    s.win(((0,-6.12),(6,-6.12)),0.5,1.05,7.25,9.15,'arch',mat='roof')
    S5=((14,-14.12),(2,-14.12)); W5=((-12.12,6),(-12.12,-3))
    N5=((-12,6.12),(2,6.12)); E5=((14.12,-2),(14.12,-14))
    for seg,ts in ((S5,(0.14,0.32,0.5,0.68,0.86)),(W5,(0.18,0.42,0.66,0.88)),(N5,(0.18,0.42,0.66,0.88)),(E5,(0.18,0.42,0.66,0.88))):
        for t in ts:
            s.win(seg,t,1.3,0.95,3.35,'arch',mat='roof')
            s.win(seg,t,1.3,4.35,7.05,'arch',mat='roof')
    for u,v in ((-12,-3),(-12,6),(14,-14),(14,-2),(2,-14),(-12,1.5),(8,-14)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,3.1,mat='wall')
        s.box(u-0.68,u+0.68,v-0.68,v+0.68,3.1,3.42,mat='trim')
    for u,v in ((-12,1.5),(8,-14)):
        s.box(u-0.09,u+0.09,v-0.09,v+0.09,9.3,10.25,mat='trim')
        s.box(u-0.42,u+0.42,v-0.09,v+0.09,9.75,9.93,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
