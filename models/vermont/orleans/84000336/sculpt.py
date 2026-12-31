#!/usr/bin/env python3
"""Orleans County Courthouse and Jail Complex (84000336), Newport, Orleans County, VT.
Evidence: Courthouse 2-story 3x9-bay brick Queen Anne block 47x90ft, steep slate hip roof, two-stage clock tower rising 104ft from central 2.5-story entrance pavilion.
Evidence: Syrian-arch entry recessed in pavilion, stringcourses, arcade of three round-arch windows above, pedimented pavilion gable with butt-shingled tympanum and jerkinhead window hood.
Evidence: Tower: bellcast slate base, arcaded first stage with three round-arch windows per elevation, clock stage with pediments, pyramidal roof. Side elevations arcade of four tall windows over four lower. Jail/jailhouse behind separate. Photos front/side and jail.
Match: Chosen a42260e9 name-sim 1.00 area527 (47x90ft courthouse + pavilion); rejected 77c46083 score28 area2921.6 merged downtown blob, bb82330e Goodrich Library, 2484e438 U.S. Courthouse.
Footprint problem: complex partial: chosen footprint is courthouse + entrance pavilion; 1903 jail and jailhouse behind are separate masses not in this footprint and not modelled; rejected 77c46083 merged 2922m2 ML blob
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 25 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round after independent judge held stage 3 (see JUDGE.md/README);
this script is the clean final model only."""
import sys
from pathlib import Path
REF="84000336"; NAME='Orleans County Courthouse and Jail Complex'; GERS="a42260e9-7bc6-4a09-aa5f-0fa087087070"
ANG=25; EAVE=8.8; TOTAL=31.7
WALL=[0.54, 0.31, 0.23]; ROOF=[0.36, 0.38, 0.42]; ACCENT=[0.88, 0.86, 0.8]; TEXTURE="brick"
ANCHOR=(-72.210744875, 44.934993575)
FOOTPRINTS=[
 {'gersId': 'a42260e9-7bc6-4a09-aa5f-0fa087087070', 'version': 1, 'outline': [[-72.2108486, 44.9350269], [-72.2108775, 44.9350174], [-72.2107209, 44.934778], [-72.2105239, 44.9348426], [-72.2106804, 44.9350817], [-72.2107177, 44.9350695], [-72.2107296, 44.9350877], [-72.2108604, 44.9350448], [-72.2108486, 44.9350269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000135a208b7e0d52c0ac3022f6ae774640957d57047f0d52c0711871a6ae7746405b8583737c0d52c0998235cea6774640b0613c39790d52c02df41ceca877464020faa4c97b0d52c0464bd4c1b07746400e8c17667c0d52c058fe7c5bb0774640251301987c0d52c0283229f4b077464060819ebc7e0d52c0be254a8caf774640135a208b7e0d52c0ac3022f6ae774640",-72.210744875,44.934993575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    # documented 47 ft (14.3 m) block width, inside the chosen footprint
    s.walls(-7.0,7.3,-22.5,6.7,0,8.8); s.roof_hip(-7.0,7.3,-22.5,6.7,8.8,13.6,inset=7.0)
    s.walls(-5.9,5.5,6.7,9.0,0,10.6); s.roof_gable(-5.9,5.5,6.7,9.0,10.6,13.4,axis="v")
    # bellcast slate base: stepped taper into the wider arcaded stage
    s.box(-2.7,2.3,4.8,9.4,12.2,13.8,mat="roof")
    s.box(-2.5,2.1,5.0,9.2,13.8,15.0,mat="roof")
    s.box(-2.3,1.9,5.2,9.0,15.0,20.2,mat="trim")  # arcaded stage, 4.2x3.8 m
    s.band(-2.3,1.9,5.2,9.0,19.8,20.2,mat="roof",off=0.14)
    # clock stage with canted corners
    s.prism([(-1.6,5.3),(1.2,5.3),(1.8,5.9),(1.8,8.3),(1.2,8.9),(-1.6,8.9),(-2.2,8.3),(-2.2,5.9)],20.2,25.4,mat="trim")
    s.band(-2.2,1.8,5.3,8.9,25.0,25.4,mat="roof",off=0.14)
    s.pyramid(-0.2,7.1,2.4,2.2,25.4,30.7)
    # openings / identity
    s.win(((-5.9,9.0),(5.5,9.0)),0.5,3.0,0.3,4.6,"arch")
    for t in (0.28,0.5,0.72): W(((-5.9,9.0),(5.5,9.0)),(t,),1.15,5.6,8.6,"arch")
    s.win(((-5.9,9.0),(5.5,9.0)),0.5,1.3,9.2,11.4)
    for u in (-6.2,6.5):
        W(((-7.0,6.7),(7.3,6.7)),((u+7.0)/14.3,),0.95,1.2,3.6); W(((-7.0,6.7),(7.3,6.7)),((u+7.0)/14.3,),0.95,5.2,8.2)
    for v in (-19,-14.5,-10,-5.5):
        for seg in (((-7.0,-22.5),(-7.0,6.7)),((7.3,-22.5),(7.3,6.7))):
            t=(v+22.5)/29.2; W(seg,(t,),1.15,1.2,3.8); W(seg,(t,),1.15,5.0,8.4,"arch")
    for v in (-21.4,4.9):  # small side edge windows
        for seg in (((-7.0,-22.5),(-7.0,6.7)),((7.3,-22.5),(7.3,6.7))):
            t=(v+22.5)/29.2; W(seg,(t,),0.65,5.4,7.6)
    # arcaded stage: three round-arch windows on every elevation
    for seg in (((-2.3,9.0),(1.9,9.0)),((1.9,5.2),(-2.3,5.2)),
                ((1.9,5.2),(1.9,9.0)),((-2.3,9.0),(-2.3,5.2))):
        for t in (0.25,0.5,0.75): W(seg,(t,),0.75,16.0,19.4,"arch")
    # clock faces with louvered arches below, on every elevation
    for seg in (((-1.6,8.9),(1.2,8.9)),((1.2,5.3),(-1.6,5.3)),
                ((1.8,5.9),(1.8,8.3)),((-2.2,8.3),(-2.2,5.9))):
        s.win(seg,0.5,1.9,22.5,24.9,"disc")
        for t in (0.3,0.5,0.7): W(seg,(t,),0.42,20.6,22.1,"arch")
    # materials / refinement
    s.band(-7.0,7.3,-22.5,6.7,4.35,4.75,mat="trim",off=0.11)
    s.band(-7.0,7.3,-22.5,6.7,8.35,8.8,mat="trim",off=0.12)
    s.band(-5.9,5.5,6.7,9.0,10.15,10.6,mat="trim",off=0.11)
    s.cyl(-0.2,7.1,0.12,30.7,31.7,mat="trim",seg=8)
    s.steps(((-5.9,9.0),(5.5,9.0)),0.5,w=3.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8m, clock tower total 31.7m (documented 104ft); Overture height 17.8m is tower-stage scale, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
