#!/usr/bin/env python3
"""U.S. Post Office (81000329), 815 Main St., Columbia.
Evidence: 1931 Beaux Arts Classical post office, 1 full story + limestone basement/water table, granite stairs with iron rails, wide limestone frieze/cornice, brick parapet with limestone coping + balustrade over lobby bays, flat built-up roof hidden; street facade 5-bay central pavilion + setback 2 bays each side, rectangular portico 4 limestone Doric columns over 3 central bays, fluted pilasters behind; tall wood casement windows with carved limestone lintels/sills/panels; central doorway limestone surround, metal-grill transom, cast eagle above (lettering/eagle simplified, not modeled); south facade 5 bays, north 3, rear mailing platform west. Text+Photos PDF read/viewed.
MATCH: 95cc48b0 score 90.0 point-in-footprint; outline 27.1x37.5 m includes rear platform/setbacks, historic block modeled inside it.
Frame: u width 30m at -90deg, v depth 19m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000329"; NAME="U.S. Post Office"; GERS="95cc48b0-c40a-47c8-9450-e131669c3c47"
ANG=-90; EAVE=6.8; TOTAL=7.6; W=30; D=19
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.55, 0.55, 0.56, 1]; ACCENT=[0.19, 0.24, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-89.8356727,31.2543778)
FOOTPRINTS=[
 {'gersId': '95cc48b0-c40a-47c8-9450-e131669c3c47', 'version': 2, 'outline': [[-89.8357299, 31.2541833], [-89.8357327, 31.2543497], [-89.8356657, 31.2543504], [-89.835665, 31.2542991], [-89.8355779, 31.2543], [-89.8355786, 31.2543504], [-89.835553, 31.2543507], [-89.8355537, 31.2544011], [-89.8355215, 31.2544014], [-89.8355232, 31.2545229], [-89.8356721, 31.2545214], [-89.8356715, 31.2544779], [-89.8357425, 31.2544771], [-89.8357422, 31.2544519], [-89.8358066, 31.2544513], [-89.8358053, 31.2543641], [-89.8357839, 31.2543644], [-89.8357833, 31.2541833], [-89.8357299, 31.2541833]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000853243997c7556c07ab0202812413f40a8ac01a57c7556c0563fdb0f1d413f40e5f8fc8b7b7556c07ab9991b1d413f405c5a0d897b7556c0f9e6edbe19413f40aa70ba1b7a7556c0705f07ce19413f40330faa1e7a7556c07ab9991b1d413f40c8444ab3797556c0f736a2201d413f4051e339b6797556c00191346e20413f40b6662b2f797556c07e0e3d7320413f4027c34c36797556c04595ab6928413f407febd4a67b7556c0d421815028413f40c1ac50a47b7556c0050eb27625413f4025581cce7c7556c0b714466925413f40c638dacc7c7556c0b2e77cc223413f40fb31f7da7d7556c0b8ec6bb823413f40b45483d57d7556c0c7c672011e413f407e41c17b7d7556c044447b061e413f40c0023d797d7556c07ab0202812413f40853243997c7556c07ab0202812413f40",-89.8356727,31.2543778)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (street facade east at +v)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.walls(-9,9,D2,D2+1.6,0,EAVE,sides='NEW')  # 5-bay central pavilion, 2-bay setbacks
    s.band(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall')  # brick parapet perimeter
    s.band(-9,9,D2,D2+1.6,EAVE,TOTAL,mat='wall')
    s.band(-W2,W2,-D2,D2,TOTAL-0.14,TOTAL,mat='trim')  # limestone coping
    s.box(-W2+1.3,W2-1.3,-D2+1.3,D2-1.3,TOTAL-0.75,TOTAL-0.6,mat='roof')  # flat roof hidden
    s.walls(-6,6,-D2-3.4,-D2,0,3.6)  # rear mailing platform/vestibule, attached
    s.box(-6.3,6.3,-D2-3.7,-D2+0.2,3.6,3.9,mat='roof')
    s.box(-6,6,-D2-3.4,-D2,0,0.5,mat='trim')
    # Openings/features
    for i in range(9):
        t=(i+0.5)/9
        if i!=4: s.win(F,t,1.5,1.5,5.6)
    s.win(F,0.5,2.0,0.5,4.6,'door'); s.win(F,0.5,1.6,4.8,5.9,'arch')
    for seg,n in ((Lf,5),(Rt,3)):
        for i in range(n): s.win(seg,(i+0.5)/n,1.4,1.5,5.6)
    for t in (0.16,0.34,0.66,0.84): s.win(Bk,t,1.4,1.5,5.6)
    s.win(Bk,0.5,2.2,0.3,3.4,'door')
    # Features/materials (stage-5)
    for u in (-6.4,-2.15,2.15,6.4): s.column(u,D2+3.6,0.7,6.5,0.48,mat='trim')  # 4 limestone Doric
    s.box(-8.2,8.2,D2+1.2,D2+4.3,6.5,7.15,mat='trim')  # entablature tied to pavilion
    s.band(-W2,W2,-D2,D2+1.6,0,1.15,mat='trim')  # limestone basement/water table
    s.band(-W2,W2,-D2,D2,5.95,6.8,mat='trim')  # wide limestone frieze/cornice
    s.rail(((-9,D2+1.65),(9,D2+1.65)),TOTAL,TOTAL+0.8,n=25)  # balustrade over lobby bays
    for u in (-7.6,-3.8,3.8,7.6): s.box(u-0.3,u+0.3,D2+1.5,D2+1.8,1.15,6.5,mat='trim')  # fluted pilasters
    s.steps(F,0.5,w=5.0,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.6m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
