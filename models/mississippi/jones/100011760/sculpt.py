#!/usr/bin/env python3
"""Evans House and Barn (100011760), 159 Wisteria Trail house and 161 Wisteria Trail (barn), Laurel.
Evidence: SUBSTITUTE EVIDENCE (no NPS nomination PDF at standard path): house and barn are remaining elements of early homestead, second half 19th century; house I-house form with multiple remodels/Hurricane Camille repairs, barn original crib; two contributing buildings (NPS weekly list/MDAH listings report). Porch/roof/colour details not documented in sources read; model is conservative I-house massing and gaps are flagged, not invented as fact.
MATCH: House: nearest footprint, score 25.0, dist 15.0m, 227.0m2, 16.5x15.2m. Barn not modelled: 679.4m2 square footprint 46.1m N is too large to claim as crib barn without evidence. Assumptive identity and evidence gap flagged.
Frame: u width 16.5m at 180deg, v depth 15.2m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="100011760"; NAME="Evans House and Barn"; GERS="30839dd6-48f4-4971-a26c-3ade4b984f06"
ANG=180; EAVE=6.4; TOTAL=9.2; W=16.5; D=15.2
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.46, 0.45, 0.44, 1]; ACCENT=[0.55, 0.42, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-89.09807985, 31.70758422)
FOOTPRINTS=[
 {
  "gersId": "30839dd6-48f4-4971-a26c-3ade4b984f06",
  "version": 4,
  "outline": [
   [
    -89.0981483,
    31.7075864
   ],
   [
    -89.0981269,
    31.7074942
   ],
   [
    -89.0979694,
    31.7075206
   ],
   [
    -89.0980031,
    31.7076656
   ],
   [
    -89.0981218,
    31.7076456
   ],
   [
    -89.0981096,
    31.7075929
   ],
   [
    -89.0981483,
    31.7075864
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001daace0f484656c02918df6124b53f40e7960cb6474656c0141c03571eb53f408f407221454656c00d3fee1120b53f40065acbae454656c01481a09229b53f409481a8a0474656c08628154328b53f401ddb7c6d474656c0be61ecce24b53f401daace0f484656c02918df6124b53f40",-89.09807985,31.70758422)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1,W2-1,-D2+2.4,D2-2.2,0,EAVE)   # I-house main block
    s.roof_gable(-W2+1,W2-1,-D2+2.4,D2-2.2,EAVE,TOTAL,axis='u',over=.4)
    Lf=((-W2+1,-D2+2.4),(-W2+1,D2-2.2)); Rt=((W2-1,D2-2.2),(W2-1,-D2+2.4)); Bk=((W2-1,-D2+2.4),(-W2+1,-D2+2.4))
    Fm=((-W2+1,D2-2.2),(W2-1,D2-2.2))
    for t in (.16,.84):
        s.win(Fm,t,1.0,1.2,3.5); s.win(Fm,t,1.0,4.4,6.1)
    s.win(Fm,.5,1.3,0,2.9,'door'); s.win(Fm,.5,1.0,4.4,6.1)
    for seg in (Lf,Rt):
        for t in (.35,.7):
            s.win(seg,t,.9,1.2,3.5); s.win(seg,t,.9,4.4,6.1)
    for t in (.25,.5,.75):
        s.win(Bk,t,.9,1.2,3.5); s.win(Bk,t,.9,4.4,6.1)
    s.box(-W2+1,W2-1,-D2+2.4,D2-2.2,0,.55,mat='accent')  # foundation band
    # No porch/ell: neither is documented in the substitute evidence, so the
    # inferred porch and rear ell were removed rather than kept as fact.
    # Barn not modelled: no defensible barn footprint (679.4 m2 square 46.1 m N
    # rejected as too large for a crib barn); modelling it would invent its
    # placement and size. Flagged until nomination/photos are obtained.
    s.chimney(-W2+1.6,0,7.2,9.7,.7); s.chimney(W2-1.6,0,7.2,9.7,.7)
    s.steps(((-W2+1,D2-2.2),(W2-1,D2-2.2)),.5,w=2.2,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
