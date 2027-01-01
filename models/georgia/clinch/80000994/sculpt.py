#!/usr/bin/env python3
"""Clinch County Jail (80000994), Court Sq., Homerville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga3). 1893-94 Manly Jail Works / Thomas F. Lockwood; two-story brick 35x32ft rectangle, hipped roof asbestos shingles, single outside brick chimney centre of southwest/back wall, first-floor segmented arches radiating voussoirs, second-floor Italianate arches except two tower windows flat lintels, fireproof construction. Photos viewed: white-painted brick, central front tower with steep pyramidal roof and large arched window, corbelled cornice, dark shingle hip roof; captions NE facade front / SE / SW back / NW. Footprint tower projection on NNW side vs caption NE - discrepancy flagged, front modelled at +v tower face.
MATCH: score 90.0 point-in-footprint, margin 69.3 over courthouse merged footprint (distinct GERS, no duplicate); 135.6m2 vs nominal 35x32ft=104m2 + tower/rear projections. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000994"; NAME="Clinch County Jail"; GERS="95773eb6-0fd9-470c-b4df-d87f293b84af"
ANCHOR=(-82.74875601,31.03721183)
FOOTPRINTS=[{'gersId': '95773eb6-0fd9-470c-b4df-d87f293b84af', 'version': 1, 'outline': [[-82.7488266, 31.0372073], [-82.7488028, 31.0371584], [-82.7487906, 31.0371627], [-82.7487844, 31.0371502], [-82.7487625, 31.037158], [-82.7487682, 31.0371696], [-82.7487376, 31.0371805], [-82.7487318, 31.0371687], [-82.7486764, 31.0371885], [-82.7486935, 31.0372235], [-82.7486853, 31.0372265], [-82.7486963, 31.0372491], [-82.7487077, 31.0372724], [-82.7487286, 31.0372649], [-82.7487381, 31.0372845], [-82.7487823, 31.0372688], [-82.7487756, 31.0372551], [-82.7488441, 31.0372307], [-82.7488318, 31.0372054], [-82.7488266, 31.0372073]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000fe5767c6ecaf54c026ace86a86093f40cf499462ecaf54c08dc5803683093f4058a3682fecaf54c08d21a57e83093f4052706715ecaf54c0340aeeac82093f40287e8cb9ebaf54c0e7c8ca2f83093f403ad274d1ebaf54c0c86768f283093f4046521c51ebaf54c0878c47a984093f406a9ec838ebaf54c051ef4ee383093f405e526b50eaaf54c08c497f2f85093f40944e2498eaaf54c08524b37a87093f40be9fbf75eaaf54c0670b08ad87093f40b8c8e2a3eaaf54c0314e322889093f40db70b3d3eaaf54c01e0b1baf8a093f401da55c2bebaf54c0e9c946318a093f403a313553ebaf54c0d0251c7a8b093f40b794980cecaf54c04229b5728a093f40bd827ef0ebaf54c0f51bdc8c89093f405dd3cd0fedaf54c03de87ef387093f401ccd36dcecaf54c00f3c084b86093f40fe5767c6ecaf54c026ace86a86093f40",-82.74875601,31.03721183)
ANG=22; EAVE=7.0; TOTAL=12.6
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-7.0,6.8,-3.9,5.1
WALL=[0.88,0.85,0.79,1]; ROOF=[0.25,0.24,0.26,1]; ACCENT=[0.3,0.3,0.32,1]; TEXTURE="brick"
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: two-story 35x32ft brick jail (white-painted in photos), hipped asbestos-shingle roof, front tower, rear wing projections
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-0.2,4.6,2.5,6.8,0,9.7)
    s.walls(-5.1,-2.8,-5.3,V0,0,3.6); s.walls(-0.6,0.4,-5.3,V0,0,3.6)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.4,5.0,over=0.35)
    s.pyramid(2.2,4.65,2.65,2.4,9.7,TOTAL,mat='roof')
    # === STAGE2 ===
    Tf=((-0.2,6.8),(4.6,6.8))
    s.win(Tf,0.5,1.5,0.2,3.0,'arch')
    for t in (0.38,0.62): s.win(Tf,t,0.62,4.2,6.5)  # stage-5: two tower windows, flat lintels per Section 7 (were arched)
    s.win(Tf,0.5,1.5,7.6,9.2,'arch')  # large arched upper tower window per photos
    for t in (0.1,0.28,0.94):  # stage-5: dropped front bay hidden behind footprint tower projection
        s.win(F,t,1.05,1.0,3.2,'arch'); s.win(F,t,1.05,4.2,6.5,'arch')  # segmental 1st, Italianate-arch 2nd
    for seg in (Lf,Rt):
        for t in (0.28,0.72): s.win(seg,t,1.05,1.0,3.2,'arch'); s.win(seg,t,1.05,4.2,6.5,'arch')
    for t in (0.15,0.85): s.win(Bk,t,1.05,1.0,3.2,'arch'); s.win(Bk,t,1.05,4.2,6.5,'arch')
    # === STAGE3 ===
    s.band(U0,U1,V0,V1,6.55,7.0,mat='trim',off=0.1)  # corbelled cornice
    s.band(-0.2,4.6,2.5,6.8,9.3,9.7,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,3.6,3.8,mat='trim',off=0.05)
    s.chimney(-0.1,-4.4,3.4,8.6,0.9)  # single outside chimney, centre of back wall
    s.steps(Tf,0.5,w=2.4,top=0.4,n=2)
    # === STAGE5 fix (f-ga3, judge largest discrepancy) folded in above ===
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m, main ridge 9.4m, tower total 12.6m from two-story form + photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
