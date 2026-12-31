#!/usr/bin/env python3
"""Old Main (1907-08), Alexander St, Bottineau. Section 7 + Photos 1-3 viewed: lofty 2-story Romanesque Revival brick, 75x76ft, raised basement, 4-story square tower centered/projecting south facade with round-arch entry, 'SCHOOL OF FORESTRY 1907' panel, Palladian 3rd-floor group, open belvedere, pyramidal roof; hipped roof to central platform, pedimented E/W central bays, 4 dormers, 4 chimneys; 1/1 sash, flat lintels 1st floor, round-arch 2nd floor bands, corbelled brick cornice/pilasters, sandstone water table. Match: certain reassignment: NRHP point ~198m N of campus building; Overture footprint named 'Old Main' and nomination UTM converts onto it; nearest-to-point candidates rejected. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="06000532"; NAME='Main, North Dakota School of Forestry, Old'; GERS="55c3dda5-0998-44c8-9ae0-d218e0847d08"
ANG=0; EAVE=9.5; TOTAL=18.2
WALL=[0.5, 0.24, 0.17, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-100.44013948,48.83243828)
FOOTPRINTS=[
 {"gersId": "55c3dda5-0998-44c8-9ae0-d218e0847d08", "version": 2, "outline": [[-100.4400079, 48.8325319], [-100.4403386, 48.8325308], [-100.4403369, 48.8322979], [-100.4400061, 48.8322989], [-100.4400079, 48.8325319]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000d31ee516291c59c039b0c167906a4840a78af3812e1c59c0d474875e906a4840362ed27a2e1c59c0c683d2bc886a48409862580f291c59c096ff35c5886a4840d31ee516291c59c039b0c167906a4840",-100.44013948,48.83243828)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(-2.4),v+(-1.6)),_th)  # stage-5: centred on footprint extent



def massing(s):
    s.walls(-11.4,11.4,-10.2,11.4,0,9.5)
    s.walls(-3.6,3.6,-14.2,-10.2,0,12.8)          # 4-story south tower, wider/taller (stage-5)
    s.walls(11.4,12.3,-1.4,2.6,0,9.5)             # pedimented east central bay
    s.walls(-12.3,-11.4,-1.4,2.6,0,9.5)           # pedimented west central bay
    s.roof_hip(-11.4,11.4,-10.2,11.4,9.5,12.4,7.5,over=0.4)  # lower hip to central platform
    s.box(-3.6,3.6,-3.0,4.2,12.15,12.55,mat="roof")
    for u,v in ((-3.35,-13.95),(3.35,-13.95),(-3.35,-10.45),(3.35,-10.45)):
        s.column(u,v,12.8,14.7,0.22,mat="trim")    # open belvedere columns
    s.box(-3.9,3.9,-14.5,-9.9,14.7,15.05,mat="trim")  # belvedere entablature
    s.pyramid(0,-12.2,4.0,2.6,15.05,18.2)         # pyramidal tower roof
def identity(s):
    s.win(((-3.6,-14.2),(3.6,-14.2)),0.5,2.6,0.2,3.6,"arch")
    for u in (-1.6,1.6): s.win(((-3.6,-14.2),(3.6,-14.2)),(u+3.6)/7.2,1.0,5.2,7.6,"arch")
    s.win(((-3.6,-14.2),(3.6,-14.2)),0.5,1.3,8.6,11.4,"arch")  # Palladian centre
    for u in (-2.4,2.4): s.win(((-3.6,-14.2),(3.6,-14.2)),(u+3.6)/7.2,0.8,8.8,11.0)
    for seg in (((-3.6,-14.2),(3.6,-14.2)),((3.6,-10.2),(-3.6,-10.2))):
        s.win(seg,0.5,1.6,12.95,14.55,"arch")      # belvedere arched openings
    for u in (-9,-6,-3,3,6,9):
        s.win(((-11.4,-10.2),(11.4,-10.2)),(u+11.4)/22.8,1.1,1.6,4.2)
        s.win(((-11.4,-10.2),(11.4,-10.2)),(u+11.4)/22.8,1.1,5.4,8.4,"arch")
        s.win(((11.4,11.4),(-11.4,11.4)),(11.4-u)/22.8,1.1,1.6,4.2)
        s.win(((11.4,11.4),(-11.4,11.4)),(11.4-u)/22.8,1.1,5.4,8.4,"arch")
    for v in (-7,-3.5,3.5,7):
        s.win(((12.3,-10.2),(12.3,11.4)),(v+10.2)/21.6,1.1,1.6,4.2)
        s.win(((12.3,-10.2),(12.3,11.4)),(v+10.2)/21.6,1.1,5.4,8.4,"arch")
        s.win(((-12.3,11.4),(-12.3,-10.2)),(11.4-v)/21.6,1.1,1.6,4.2)
        s.win(((-12.3,11.4),(-12.3,-10.2)),(11.4-v)/21.6,1.1,5.4,8.4,"arch")
    for v in (-0.4,1.6):  # E/W bay windows
        s.win(((12.3,-1.4),(12.3,2.6)),(v+1.4)/4,1.0,5.4,8.4,"arch")
        s.win(((-12.3,2.6),(-12.3,-1.4)),(2.6-v)/4,1.0,5.4,8.4,"arch")
    s.win(((11.4,11.4),(-11.4,11.4)),0.5,2.4,0.2,3.6,"arch")
def finish(s):
    s.band(-11.4,11.4,-10.2,11.4,1.25,1.55,mat="trim",off=0.09)
    s.band(-11.4,11.4,-10.2,11.4,9.05,9.5,mat="trim",off=0.12)
    s.box(-3.4,3.4,-14.4,-14.15,4.15,5.0,mat="trim")  # SCHOOL OF FORESTRY panel (board only)
    for x in (12.3,-12.3):  # triangular pediments over E/W bays
        s.B.g.triangle("trim",P(s.T(x,-1.7),9.5),P(s.T(x,2.9),9.5),P(s.T(x,0.6),11.3))
    for u in (-6.5,6.5):
        s.dormer(u,-9.0,"S",9.65,w=1.5,h=1.7); s.dormer(u,10.2,"N",9.65,w=1.5,h=1.7)  # 4 dormers
    for u,v in ((-6,-4),(6,-4),(-6,6),(6,6)): s.chimney(u,v,10.6,13.6,0.8,mat="wall")
    s.steps(((-3.6,-14.2),(3.6,-14.2)),0.5,w=3.0,top=0.45,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m/tower top 16.5m from photos + 2-story+attic+4-story tower; Overture height 9.02m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
