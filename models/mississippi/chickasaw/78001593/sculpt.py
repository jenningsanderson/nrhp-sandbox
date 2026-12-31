#!/usr/bin/env python3
"""Houston Carnegie Library (78001593), Madison and Huddleston Sts., Houston.
Evidence: One-story nine-by-twelve-bay brick Prairie School library on cruciform plan, standing-seam metal hip roof, hip-roofed skylight, three chimneys, central projecting entrance section with bracketed door hood and flanking narrow windows, paired 1/1 windows, concrete lintels/sills, soldier-brick band. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, area 403.6 m2 cruciform outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, -2, 23, 14, 4.6, 'hip'), (0, 7, 8, 5, 4.6, 'hip')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='78001593'; NAME='Houston Carnegie Library'; GERS='595e30a3-fc6b-4e43-ac01-2080e72d0d14'
ANG=0; EAVE=4.6; TOTAL=8.4; W=23; D=14
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE='brick'  # dark glass
ANCHOR=(-89.0009872,33.8964494)
FOOTPRINTS=[
 {'gersId': '595e30a3-fc6b-4e43-ac01-2080e72d0d14', 'version': 4, 'outline': [[-89.0010526, 33.8965059], [-89.0011304, 33.8965048], [-89.001129, 33.896438], [-89.0010486, 33.8964392], [-89.0010475, 33.8963894], [-89.0009875, 33.8963903], [-89.000986, 33.8963176], [-89.0008439, 33.8963197], [-89.0008467, 33.8964546], [-89.0008853, 33.8964541], [-89.0008865, 33.8965128], [-89.0009616, 33.8965117], [-89.0009619, 33.8965273], [-89.0010531, 33.896526], [-89.0010526, 33.8965059]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000d9a4ec3e114056c0e59590b4c0f2404002c23d85124056c0805a56abc0f24040f1845e7f124056c02272fa7abef2404039ad252e114056c01c6d0b85bef24040868f8829114056c093bd4ae3bcf240401b0de02d104056c0cf79d7eabcf240403f709527104056c0246afd88baf24040acb992d30d4056c059219b9abaf24040cf3351df0d4056c0a4ac3a06bff2404004a337810e4056c0bcee0802bff24040812040860e4056c0033972eec0f2404051233ec10f4056c09dfd37e5c0f24040b04280c20f4056c050bc1468c1f24040cd830541114056c0c1012d5dc1f24040d9a4ec3e114056c0e59590b4c0f24040',-89.0009872,33.8964494)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-11.5,11.5,-9.0,5.0,0,4.6)
    s.roof_hip(-11.5,11.5,-9.0,5.0,4.6,6.4,inset=5.6,over=0.4)  # Stage-5: hip pitch lowered toward photo
    s.walls(-4.0,4.0,4.5,9.5,0,4.6)
    s.roof_hip(-4.0,4.0,4.5,9.5,4.6,6.0,inset=2.0,over=0.4)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-11.5,5.0),(11.5,5.0)); Bk=((11.5,-9.0),(-11.5,-9.0))
    Lf=((-11.5,-9.0),(-11.5,5.0)); Rt=((11.5,5.0),(11.5,-9.0))
    # Stage-5: nine front bays as paired 1/1 windows around the projecting entrance
    for u in (-9.6,-6.4,6.4,9.6):
        for du in (-0.48,0.48): s.win(F,(u+du+11.5)/23,0.78,1.0,3.9)
    for seg in (Lf,Rt):
        for c in (0.25,0.5,0.75):
            for dt in (-0.038,0.038): s.win(seg,c+dt,0.72,1.0,3.9)
    for c in (0.2,0.4,0.6,0.8):
        for dt in (-0.026,0.026): s.win(Bk,c+dt,0.72,1.0,3.9)
    Pf=((-4.0,9.5),(4.0,9.5))
    s.win(Pf,0.5,1.7,0.15,2.85,"door")
    s.win(Pf,0.22,0.58,1.1,3.7); s.win(Pf,0.78,0.58,1.1,3.7)  # narrow flanking windows
    s.box(-1.45,1.45,9.5,10.65,3.05,3.24,mat="trim")  # bracketed entrance hood
    s.box(-1.3,-1.05,9.5,10.45,2.55,3.05,mat="trim"); s.box(1.05,1.3,9.5,10.45,2.55,3.05,mat="trim")
    s.seg((-11.5,5.0),(11.5,5.0),3.95,4.18,mat="trim",off=0.08)  # concrete lintel/soldier band line
    # Details (porch, chimneys, documented features)
    s.chimney(-8,-2,4.6,7.0,0.8,mat="wall"); s.chimney(8,-2,4.6,7.0,0.8,mat="wall"); s.chimney(0,-6,4.6,7.0,0.8,mat="wall")  # brick chimneys
    s.box(-2.1,2.1,-4.1,0.1,6.15,6.85,mat="trim"); s.pyramid(0,-2,2.3,2.3,6.85,8.4,mat="roof")  # hip-roofed skylight
    s.band(-11.5,11.5,-9.0,5.0,4.25,4.55,mat="trim",off=0.07)
    s.steps(((-4.0,9.5),(4.0,9.5)),0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
