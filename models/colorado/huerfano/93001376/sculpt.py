#!/usr/bin/env python3
"""Lamme Hospital (93001376), 314 S. Main St., La Veta.
Evidence (text+photos): 1909 two-and-half-story Eclectic/Foursquare local sandstone hospital, rectangular symmetrical plan, hipped asphalt roof, gabled dormers fishscale shingles front/sides, 1911 front porch wood cornice/posts on cut-stone base, battered porch posts. Photo 1 viewed: stone house, full porch, dormers.
MATCH: dist0.4m score39.6 named B&B (current use); chosen GERS 8ad90918-04ec-4019-a3f9-078e9b1046c8 v3 score39.6 dist0.4m area321.0m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.5m at 89.6deg, v depth 20.4m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='93001376'; NAME='Lamme Hospital'; GERS='8ad90918-04ec-4019-a3f9-078e9b1046c8'
ANG=89.6; EAVE=7.0; TOTAL=9.6; W=20.5; D=20.4
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='sandstone'
ANCHOR=(-105.00937510714286, 37.507282)
FOOTPRINTS=[{"gersId":'8ad90918-04ec-4019-a3f9-078e9b1046c8',"version":3,"outline":[[-105.0093357, 37.5073754], [-105.0094606, 37.5073759], [-105.00946, 37.5073055], [-105.0094233, 37.507305], [-105.0094226, 37.5072884], [-105.0094215, 37.507262], [-105.0094781, 37.5072624], [-105.0094787, 37.507192], [-105.0093439, 37.5071897], [-105.0093445, 37.5072184], [-105.009247, 37.5072184], [-105.0092488, 37.5072814], [-105.0092505, 37.507337], [-105.0093363, 37.5073365], [-105.0093357, 37.5073754]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000db8bc3f498405ac0c0e556adf1c042406fe6a1009b405ac0a8a388b1f1c04240b1a71dfe9a405ac05ccaf962efc0424081542f649a405ac0740cc85eefc04240f8b53f619a405ac0f1d187d3eec042404698a25c9a405ac0744012f6edc04240ce61084a9b405ac0c83e6df9edc042408da08c4c9b405ac07c65deaaebc04240b23a281799405ac01c2f9397ebc042407079ac1999405ac0f8f65388ecc0424083a5ba8097405ac0f8f65388ecc04240be61478897405ac03e6fcf98eec042402fbe688f97405ac07f86376bf0c042409aca47f798405ac097c80567f0c04240db8bc3f498405ac0c0e556adf1c04240',-105.00937510714286,37.507282)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,9.6,6.5,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.05,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.05,"rect")
    s.win(Bk,0.12,1.05,0.9,3.05,"rect")
    s.win(Bk,0.88,1.05,0.9,3.05,"rect")
    s.win(Lf,0.18,1.0,0.9,3.05,"rect"); s.win(Rt,0.18,1.0,0.9,3.05,"rect")
    s.win(Lf,0.308,1.0,0.9,3.05,"rect"); s.win(Rt,0.308,1.0,0.9,3.05,"rect")
    s.win(Lf,0.436,1.0,0.9,3.05,"rect"); s.win(Rt,0.436,1.0,0.9,3.05,"rect")
    s.win(Lf,0.564,1.0,0.9,3.05,"rect"); s.win(Rt,0.564,1.0,0.9,3.05,"rect")
    s.win(Lf,0.692,1.0,0.9,3.05,"rect"); s.win(Rt,0.692,1.0,0.9,3.05,"rect")
    s.win(Lf,0.82,1.0,0.9,3.05,"rect"); s.win(Rt,0.82,1.0,0.9,3.05,"rect")
    s.win(F,0.12,1.25,4.5,6.55,"rect")
    s.win(F,0.5,1.25,4.5,6.55,"rect")
    s.win(F,0.88,1.25,4.5,6.55,"rect")
    s.win(Bk,0.12,1.05,4.5,6.55,"rect")
    s.win(Bk,0.88,1.05,4.5,6.55,"rect")
    s.win(Lf,0.18,1.0,4.5,6.55,"rect"); s.win(Rt,0.18,1.0,4.5,6.55,"rect")
    s.win(Lf,0.308,1.0,4.5,6.55,"rect"); s.win(Rt,0.308,1.0,4.5,6.55,"rect")
    s.win(Lf,0.436,1.0,4.5,6.55,"rect"); s.win(Rt,0.436,1.0,4.5,6.55,"rect")
    s.win(Lf,0.564,1.0,4.5,6.55,"rect"); s.win(Rt,0.564,1.0,4.5,6.55,"rect")
    s.win(Lf,0.692,1.0,4.5,6.55,"rect"); s.win(Rt,0.692,1.0,4.5,6.55,"rect")
    s.win(Lf,0.82,1.0,4.5,6.55,"rect"); s.win(Rt,0.82,1.0,4.5,6.55,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.32,3.55,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.dormer(-5.1,D2-1.7,"N",6.5,w=1.25,h=1.45,depth=1.5)
    s.dormer(5.1,D2-1.7,"N",6.5,w=1.25,h=1.45,depth=1.5)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
