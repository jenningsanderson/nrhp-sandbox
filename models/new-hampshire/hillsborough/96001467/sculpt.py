#!/usr/bin/env python3
"""Building at 418--420 Notre Dame Ave. (96001467), 418--420 Notre Dame Ave., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1907 Classical Revival 3-story apartment, granite foundation, rectangular, flat asphalt roof, vinyl/clapboard, grand 3-story curved formal porch pair 16ft Corinthian columns granite bases arcing between two bay-window arrangements, curved railings, grand entrance, secondary south-end entrance small gable portico pair 8ft Ionic columns, ornate entablature cornice/dentil/modillion, 2/1 sash, stained-glass sidelights. Now America's Credit Union Museum.
MATCH: assumptive reassignment: REJECTED top 330fd8d7 (16.0m, 378.8m2, 29m deep merged southern neighbor, h6.2); chose bb8e3806 (16.4m, score 23.6, 265.5m2, class apartments, 15.7m front x 18.2m deep matches photo, anchor at published museum coordinates); identity_held. GERS bb8e3806-5b01-48f9-8eca-323ecf3a289d v1 score 23.6 dist 16.4m area 265.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="96001467"; NAME="Building at 418--420 Notre Dame Ave."; GERS="bb8e3806-5b01-48f9-8eca-323ecf3a289d"
ANG=-90; EAVE=10.6; TOTAL=11.3
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.32, 0.32, 0.33, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-71.475838587,42.993291462)
FOOTPRINTS=[
 {'gersId': 'bb8e3806-5b01-48f9-8eca-323ecf3a289d', 'version': 1, 'outline': [[-71.4757356, 42.9933585], [-71.4759112, 42.9933558], [-71.4759263, 42.9933461], [-71.4759565, 42.9933456], [-71.4759522, 42.9932165], [-71.4757469, 42.9932201], [-71.4757475, 42.9932387], [-71.4757325, 42.9932504], [-71.4757356, 42.9933585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bfe2ba7372de51c0105a0f5f267f454035f33f5475de51c05e256948267f45409a73959375de51c0f88d0af7257f45406474401276de51c010d0d8f2257f4540645d370076de51c07eace0b7217f4540192b20a372de51c06c9d13d6217f4540d769a4a572de51c08fcf1a72227f45403d49ba6672de51c0955e40d4227f4540bfe2ba7372de51c0105a0f5f267f4540",-71.475838587,42.993291462)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.2,8.1,-9.4,6.4,0,10.6)  # main 3-story block, front east (+v), u southward
    s.box(-7.45,8.35,-9.65,6.65,10.6,11.05,mat='wall')  # flat roof/parapet cap
    # stage 5: angled (three-face) bay-window arrangements, not rectangles
    s.prism([(-6.6,6.4),(-6.15,8.4),(-3.65,8.4),(-3.2,6.4)],0,10.6,mat='wall',cap='roof')
    s.prism([(3.2,6.4),(3.65,8.4),(6.15,8.4),(6.6,6.4)],0,10.6,mat='wall',cap='roof')
    # stage 5: grand porch deck as a true arc (segmented curve bulging to
    # v=9.3 at centre, meeting the bays at v=8.4), arcing between the bays
    _arc=[(-3.3,8.35),(-2.2,8.95),(-1.1,9.22),(0.0,9.3),(1.1,9.22),(2.2,8.95),(3.3,8.35)]
    s.prism([(-3.3,6.35),(3.3,6.35)]+_arc[::-1],0,0.55,mat='accent',cap='accent')

    F=((-7.2,6.4),(8.1,6.4)); NB=((-6.15,8.4),(-3.65,8.4)); SB=((3.65,8.4),(6.15,8.4))
    Nf=((8.1,6.4),(8.1,-9.4)); Sf=((-7.2,-9.4),(-7.2,6.4)); Bk=((8.1,-9.4),(-7.2,-9.4))
    for seg in (NB,SB):
        for h0 in (1.0,4.4,7.8): s.win(seg,0.5,1.35,h0,h0+2.3)
    # angled bay side faces get their own narrower sash each floor
    for seg in (((-6.6,6.4),(-6.15,8.4)),((-3.65,8.4),(-3.2,6.4)),
                ((3.2,6.4),(3.65,8.4)),((6.15,8.4),(6.6,6.4))):
        for h0 in (1.0,4.4,7.8): s.win(seg,0.5,0.8,h0,h0+2.3)
    # grand entrance centred under the curved porch, stained-glass sidelights
    s.win(F,(0.0+7.2)/15.3,1.8,0.15,3.05,'door')
    for u in (-1.45,1.45): s.win(F,(u+7.2)/15.3,0.5,0.5,2.9)
    for u in (-1.6,0.0,1.6):
        s.win(F,(u+7.2)/15.3,1.05,4.5,6.8); s.win(F,(u+7.2)/15.3,1.05,7.9,10.1)
    s.win(F,0.93,1.05,0.15,2.9,'door')  # secondary south entrance
    for seg in (Nf,Sf):
        for t in (0.22,0.48,0.74):
            for h0 in (1.0,4.4,7.8): s.win(seg,t,1.1,h0,h0+2.25)
    for t in (0.25,0.5,0.75):
        for h0 in (1.0,4.4,7.8): s.win(Bk,t,1.05,h0,h0+2.25)

    for lvl,z in enumerate((3.55,7.0,10.35)):
        # curved porch slab following the deck arc + curved railing chords
        s.prism([(-3.45,6.35),(3.45,6.35),(3.45,8.5),(2.2,9.1),(1.1,9.37),
                 (0.0,9.45),(-1.1,9.37),(-2.2,9.1),(-3.45,8.5)],z,z+0.28,
                mat='trim',cap='trim')
        _rail=[(-3.35,8.42),(-2.2,9.02),(-1.1,9.29),(0.0,9.37),(1.1,9.29),(2.2,9.02),(3.35,8.42)]
        for a,b in zip(_rail,_rail[1:]): s.rail((a,b),z-0.85,z,n=3)
    s.column(-2.55,8.6,0.55,10.35,0.27)  # 16ft Corinthian pair on the arc
    s.column(2.55,8.6,0.55,10.35,0.27)
    s.box(-2.95,-2.15,8.2,8.95,0,0.75,mat='accent')  # granite column bases
    s.box(2.15,2.95,8.2,8.95,0,0.75,mat='accent')
    s.band(-7.2,8.1,-9.4,6.4,9.95,10.6,mat='trim',off=0.18)  # modillion entablature
    s.brackets(((-7.2,6.75),(8.1,6.75)),9.95,n=14)
    s.box(6.35,8.25,6.4,8.15,3.15,3.35,mat='trim')  # secondary portico
    s.roof_gable(6.35,8.25,6.4,8.3,3.35,4.25,axis='v',over=0.12)
    s.column(6.65,7.95,0,3.15,0.15); s.column(7.95,7.95,0,3.15,0.15)
    s.band(-7.2,8.1,-9.4,6.4,0,0.65,mat='accent',off=0.06)
    s.steps(F,(0.0+7.2)/15.3,w=2.2,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6/total 11.3m parapet: 3 stories + entablature photo; 16ft porch columns corroborate story scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
