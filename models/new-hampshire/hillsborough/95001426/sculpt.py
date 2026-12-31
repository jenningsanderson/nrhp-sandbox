#!/usr/bin/env python3
"""Goffstown Public Library (95001426), 2 High St., Goffstown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1909 Classical Revival 1-story brick library stone trim, hip slate roof 2 corbel chimneys rear slope, granite foundation, 3-bay west facade pedimented central entrance bay projecting, granite stairs, double doors transom, Ionic columns frieze 'Memorial Library', circular window in pediment, narrow windows flanking door, paired 3-part windows flanking central bay diaper panels below, modillion cornice, N/S sides 3 bays 3-part windows, rear center projects 7 thin vertical windows.
MATCH: confident: score 62.3, dist 2.7m, Overture name/class 'Goffstown Public Library'/library exact. GERS a407faed-fdb2-4dfa-8ae5-8655abb24e8c v3 score 62.3 dist 2.7m area 274.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="95001426"; NAME="Goffstown Public Library"; GERS="a407faed-fdb2-4dfa-8ae5-8655abb24e8c"
ANG=90; EAVE=5.6; TOTAL=8.4
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-71.599978269,43.020618956)
FOOTPRINTS=[
 {'gersId': 'a407faed-fdb2-4dfa-8ae5-8655abb24e8c', 'version': 3, 'outline': [[-71.5999173, 43.0207205], [-71.6000275, 43.0207275], [-71.60003, 43.0206862], [-71.6000408, 43.0206866], [-71.6000439, 43.0206358], [-71.6000528, 43.0206361], [-71.6000576, 43.0205557], [-71.6000472, 43.0205525], [-71.6000526, 43.0205057], [-71.59993, 43.0204981], [-71.5999249, 43.020542], [-71.5998967, 43.0205403], [-71.5998863, 43.0206297], [-71.5999138, 43.0206314], [-71.5999087, 43.0206758], [-71.5999222, 43.0206794], [-71.5999173, 43.0207205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000007ff3870b65e651c0abed26f8a6824540d74cbed966e651c05d50df32a78245409ca73ae466e651c0403d6cd8a58245400111871167e651c0933bc7dba582454084aa871e67e651c03b10a331a4824540e3f7db4367e651c0f94e2734a4824540d7edfd5767e651c08a9fb591a18245409c035f2c67e651c0efacdd76a18245404e38054367e651c0d87047ee9f824540ea78cc4065e651c0a89086ae9f8245409763682b65e651c0e318c91ea18245409dde20b564e651c001608610a182454061f4818964e651c0c46977fea3824540d2dad9fc64e651c0a622ba0ca48245407fc575e764e651c0c9682e81a58245403d49152065e651c0b759619fa58245407ff3870b65e651c0abed26f8a6824540",-71.599978269,43.020618956)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.5,11.5,-5,6.2,0,5.6)  # main block, facade west (+v), width along u
    s.roof_hip(-12.5,11.5,-5,6.2,5.6,8.4,4.2,over=0.45)
    s.walls(-8,1.2,-7.5,-5,0,5.2)  # rear center projection
    s.roof_hip(-8,1.2,-7.5,-5,5.2,7.2,1.6,over=0.3)
    s.walls(-3.6,3.6,6.2,7.1,0,5.6)  # pedimented entrance bay
    s.roof_gable(-3.6,3.6,5.6,7.3,5.6,7.9,axis='v',over=0.2)

    F=((-12.5,6.2),(11.5,6.2)); EF=((-3.6,7.1),(3.6,7.1)); Nf=((11.5,6.2),(11.5,-5)); Sf=((-12.5,-5),(-12.5,6.2)); Bk=((1.2,-7.5),(-8,-7.5))
    s.win(EF,0.5,1.7,0.15,3.6,'door')
    for t in (0.16,0.84): s.win(EF,t,0.65,1.5,3.6)
    s.win(EF,0.5,1.05,6.05,7.15,'disc')
    for t in (0.1,0.2,0.8,0.9): s.win(F,t,1.5,1.7,4.5)
    for seg in (Nf,Sf):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.45,1.7,4.5)
    for t in (0.14,0.27,0.4,0.53,0.66,0.79,0.9): s.win(Bk,t,0.55,1.8,4.6)

    s.column(-2.7,7.35,0.5,5.35,0.19); s.column(2.7,7.35,0.5,5.35,0.19)  # Ionic columns
    s.box(-3.7,3.7,6.9,7.55,5.35,5.65,mat='trim')
    s.band(-12.5,11.5,-5,6.2,5.05,5.6,mat='trim',off=0.14)  # modillion cornice
    s.band(-12.5,11.5,-5,6.2,0.85,1.15,mat='trim',off=0.09)  # stone water table
    s.band(-12.5,11.5,-5,6.2,0,0.85,mat='accent',off=0.05)
    s.chimney(-6,-3.2,7.2,9.0,w=0.85,mat='wall')
    s.chimney(6,-3.2,7.2,9.0,w=0.85,mat='wall')
    s.steps(EF,0.5,w=3.2,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6/total 8.4m: single tall story + hip roof photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
