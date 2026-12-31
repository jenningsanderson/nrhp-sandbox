#!/usr/bin/env python3
"""Big John Hart House (93000580), Castle Chapel Rd., SE of Yazoo City, Yazoo City.
Evidence: 1.5-story frame Greek Revival planter's cottage moved 1991, weatherboard, gabled tin roof, outside-end rebuilt brick chimneys, north facade one-story gallery recessed under roof on brick piers/molded box columns, five-bay facade, wide centre double doors with seven-light transom/sidelights, 9/6 sash (kitchen/upstairs 6/6), ell and screened rear gallery added after move.
MATCH: Nearest footprint, score 16.3, dist 23.7m, 262.7m2, 20.0x14.5m; next building 50m away. Assumptive nearest flagged.
Frame: u width 14.5m at 0deg, v depth 20m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="93000580"; NAME="Big John Hart House"; GERS="6f1ac0db-1a36-460f-beb3-c5e525b32bf6"
ANG=0; EAVE=4.7; TOTAL=7.6; W=14.5; D=20
WALL=[0.87, 0.85, 0.79, 1]; ROOF=[0.55, 0.56, 0.57, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-90.36858673, 32.75545423)
FOOTPRINTS=[
 {
  "gersId": "6f1ac0db-1a36-460f-beb3-c5e525b32bf6",
  "version": 4,
  "outline": [
   [
    -90.3686319,
    32.7553811
   ],
   [
    -90.3685235,
    32.7553581
   ],
   [
    -90.3684713,
    32.755532
   ],
   [
    -90.3686226,
    32.7555641
   ],
   [
    -90.368657,
    32.7554496
   ],
   [
    -90.3686141,
    32.7554405
   ],
   [
    -90.3686319,
    32.7553811
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cab040aa979756c01d42f053b0604040ad1397e3959756c065220093af604040efc0a508959756c06e8ac745b560404041e43e83979756c00ec40d53b6604040419c8713989756c05de38e92b26040400c16985f979756c075c93846b2604040cab040aa979756c01d42f053b0604040",-90.36858673,32.75545423)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,.8,mat='accent')
    s.walls(-W2,W2,-D2+4,D2-2.4,.8,EAVE)
    s.roof_gable(-W2,W2,-D2+4,D2,EAVE,TOTAL,axis='u',over=.45)
    s.walls(-4.5,4.5,-D2,-D2+4,.8,4.1)          # rear ell/screened gallery
    s.roof_gable(-4.5,4.5,-D2,-D2+4,4.1,6.2,axis='v',over=.3)
    Lf=((-W2,-D2+4),(-W2,D2-2.4)); Rt=((W2,D2-2.4),(W2,-D2+4)); Bk=((4.5,-D2),(-4.5,-D2))
    Fm=((-W2,D2-2.4),(W2,D2-2.4))
    for t in (.13,.32,.68,.87): s.win(Fm,t,1.05,1.5,3.95)
    s.win(Fm,.5,1.9,.8,3.7,'door')
    for seg in (Lf,Rt):
        for t in (.35,.7): s.win(seg,t,.95,1.5,3.9)
    for t in (.3,.7): s.win(Bk,t,.95,1.5,3.8)
    for i in range(6):                                   # molded box columns to the main roof slope
        u=-W2+.7+i*(W-1.4)/5
        s.box(u-.19,u+.19,D2-.54,D2-.16,.8,4.52,mat='trim')
        s.box(u-.28,u+.28,D2-.6,D2-.1,4.18,4.52,mat='trim')
    # No dormers: none are documented in the evidence summary/photos; the two
    # modelled dormers were removed as a detail invention.
    for d in (-1.35,1.35): s.win(Fm,.5+d/W,.45,1.15,3.65)  # sidelights
    s.win(Fm,.5,2.35,3.72,4.18)                          # seven-light transom read
    for u in (-W2-.25,W2+.25): s.chimney(u,1,4.4,8.1,.85)
    # Screened rear gallery: screen panels with slats on the rear ell
    for i in range(9):
        u=-4.0+i*1.0; s.box(u-.07,u+.07,-D2-.08,-D2+.02,1.0,3.55,mat='trim')
    s.box(-4.5,4.5,-D2-.08,-D2+.02,3.55,3.8,mat='trim')
    s.box(-4.5,4.5,-D2-.08,-D2+.02,.8,1.05,mat='trim')
    s.steps(((-W2,D2),(W2,D2)),.5,w=2.6,top=.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
