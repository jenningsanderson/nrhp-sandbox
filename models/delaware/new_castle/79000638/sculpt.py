#!/usr/bin/env python3
"""79000638 U.S. Post Office, Courthouse, and Customhouse (New Castle County, Delaware).
Evidence: NPS Text Sec.7 + Photos 9-14 exterior (1-8 interior) viewed. Three-story cut-stone neoclassical building fronting Rodney Square/11th St: first+second stories form main block, third floor in a clerestory set back from the primary mass, six large stone pillars across main entrance flanked by bronze lights, entrance steps from Eleventh Street, composition/tile roof, court exterior walls cream brick, loading dock at rear. MATCH REASSIGNED: top candidate is the 12-story Wilmington Trust Headquarters (point-in-footprint, wrong building); chosen second candidate carries the exact historic name.
Footprint UV (ang -27): U-plan around open court - south bar u-29.78..29.13 v-31.4..-9.6, west wing u-29.78..-19.4 v-9.6..20.7, east wing u19.1..29.13 v-9.6..20.1; facade v- (south).
Anchor = footprint ring vertex-mean, never the NRHP point. Bespoke
sculpt.py, no procedural generator; explicit dimensions from evidence.
Stages: massing / openings / refine (stage-1/2/3 in rounds/)."""
import sys
from pathlib import Path
REF="79000638"; NAME="U.S. Post Office, Courthouse, and Customhouse"; GERS="b0243563-99bd-4a83-b0cf-b8482b7afed0"
ANG=-27; EAVE=11.0; TOTAL=15.2
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-75.5464454, 39.7467004)
FOOTPRINTS=[
 {'gersId': 'b0243563-99bd-4a83-b0cf-b8482b7afed0', 'version': 3, 'outline': [[-75.5467004, 39.7467042], [-75.5465339, 39.7469481], [-75.546636, 39.7469847], [-75.5469203, 39.7465722], [-75.5463169, 39.7463309], [-75.5460352, 39.7467434], [-75.5461224, 39.7467764], [-75.5462981, 39.7465433], [-75.5467004, 39.7467042]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000073adac23fde252c09764d30094df4340f1a95269fae252c098a7cefe9bdf43403eb48f15fce252c0628ed4319ddf43402f8100be00e352c0288d87ad8fdf434022b028dbf6e252c043bf5bc587df4340c09d9f3df2e252c07ec0a84995df43403ce75dabf3e252c05ab67b5e96df43407c574e8cf6e252c0224619bb8edf434073adac23fde252c09764d30094df4340",-75.5464454,39.7467004)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-29.78,29.13,-31.4,-9.6,0,11.0)  # south main bar, two tall stories
    s.walls(-29.78,-19.4,-9.6,20.7,0,11.0)  # west wing
    s.walls(19.1,29.13,-9.6,20.1,0,11.0)  # east wing
    s.box(-30.0,29.35,-31.62,-9.38,11.0,11.65,mat='trim')  # main cornice/parapet
    s.box(-30.0,-19.18,-9.82,20.92,11.0,11.65,mat='trim')
    s.box(18.88,29.35,-9.82,20.32,11.0,11.65,mat='trim')
    # set-back third clerestory story
    s.walls(-26.5,25.9,-28.4,-12.2,11.0,14.6)
    s.walls(-26.9,-21.6,-12.2,17.8,11.0,14.6)
    s.walls(21.3,26.2,-12.2,17.3,11.0,14.6)
    s.box(-26.7,26.1,-28.6,-12.0,14.6,15.2,mat='roof')
    s.box(-27.1,-21.4,-12.4,18.0,14.6,15.2,mat='roof')
    s.box(21.1,26.4,-12.4,17.5,14.6,15.2,mat='roof')
def openings(s):
    bays=[-26.5,-22.1,-17.7,-13.3,-8.9,-4.45,0.0,4.45,8.9,13.3,17.7,22.1,26.5]
    for u in bays:  # south facade
        if u!=0.0: s.win(((u-0.95,-31.4),(u+0.95,-31.4)),0.5,1.8,1.3,5.2)
        s.win(((u-0.95,-31.4),(u+0.95,-31.4)),0.5,1.8,6.3,10.2)
        s.win(((u-0.7,-28.4),(u+0.7,-28.4)),0.5,1.3,12.0,14.0)  # clerestory
    s.win(((-1.3,-31.4),(1.3,-31.4)),0.5,2.4,0.4,4.6,"door")  # main entrance
    for v in (-24,-18,-12,-4,2,8,14):  # King/Market side wings, outer faces
        s.win(((-29.78,v-0.95),(-29.78,v+0.95)),0.5,1.8,1.3,5.2)
        s.win(((-29.78,v-0.95),(-29.78,v+0.95)),0.5,1.8,6.3,10.2)
        s.win(((29.13,v-0.95),(29.13,v+0.95)),0.5,1.8,1.3,5.2)
        s.win(((29.13,v-0.95),(29.13,v+0.95)),0.5,1.8,6.3,10.2)
    for u in (-24.6,24.1):  # wing end walls (north)
        s.win(((u-0.95,20.7 if u<0 else 20.1),(u+0.95,20.7 if u<0 else 20.1)),0.5,1.8,1.3,5.2)
        s.win(((u-0.95,20.7 if u<0 else 20.1),(u+0.95,20.7 if u<0 else 20.1)),0.5,1.8,6.3,10.2)
    for u in (-15,-10,-5,0,5,10,15):  # court face of south bar (cream brick court walls)
        s.win(((u-0.9,-9.6),(u+0.9,-9.6)),0.5,1.7,1.3,5.0)
        s.win(((u-0.9,-9.6),(u+0.9,-9.6)),0.5,1.7,6.3,10.0)
    for v in (-2,4,10,16):  # court faces of wings
        s.win(((-19.4,v-0.9),(-19.4,v+0.9)),0.5,1.7,1.3,5.0)
        s.win(((19.1,v-0.9),(19.1,v+0.9)),0.5,1.7,1.3,5.0)
        s.win(((-19.4,v-0.9),(-19.4,v+0.9)),0.5,1.7,6.3,10.0)
        s.win(((19.1,v-0.9),(19.1,v+0.9)),0.5,1.7,6.3,10.0)
def refine(s):
    s.band(-29.78,29.13,-31.4,-9.6,0,1.15,mat='trim',off=0.12)  # rusticated base
    s.band(-29.78,29.13,-31.4,-9.6,5.65,6.05,mat='trim',off=0.1)  # belt course
    s.band(-29.78,-19.4,-9.6,20.7,5.65,6.05,mat='trim',off=0.1)
    s.band(19.1,29.13,-9.6,20.1,5.65,6.05,mat='trim',off=0.1)
    for u in (-24.3,-19.9,-15.5,-11.1,-6.7,-2.25,2.25,6.7,11.1,15.5,19.9,24.3):  # facade pilasters
        s.box(u-0.32,u+0.32,-31.62,-31.38,1.15,11.0,mat='trim')
    # six large stone pillars across main entrance + entablature + steps
    for u in (-5.5,-3.3,-1.1,1.1,3.3,5.5): s.column(u,-33.1,0.5,9.6,0.42)
    s.box(-6.9,6.9,-33.75,-31.4,9.6,10.7,mat='trim')
    s.box(-6.9,6.9,-33.75,-31.4,0,0.5,mat='trim')
    s.steps(((-2.2,-33.75),(2.2,-33.75)),0.5,w=5.0,top=0.5,n=3)
    for u in (-7.6,7.6): s.column(u,-33.1,0.5,2.6,0.16)  # bronze entrance lights (posts)
    # rear loading-dock canopy in court
    s.box(-8,8,-9.6,-5.2,4.4,4.75,mat='roof')
    for u in (-7.5,-2.5,2.5,7.5): s.column(u,-5.5,0,4.4,0.14)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two tall main stories to cornice 11.0 m, set-back third clerestory story to 15.2 m from Photos 9-14 proportions; Overture height 25.0 m is far above the three-story building in photos, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
