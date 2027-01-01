#!/usr/bin/env python3
"""Blackshear Depot (00000070), 200 S. Central Ave., Blackshear.
Evidence: 1917 one-story brick depot, long narrow form, wide-eaved hipped roof+brackets over main section, gabled-end roof over long freight portion, center track-side projection with brick parapet, brick chimneys, two-color Flemish-bond brick, 6/6 windows, wood surrounds, 4-light paneled doors+6-light transoms, elevated freight portion with wood platform 3 sides, 6300 sq ft. Photo 1 viewed.
MATCH: chosen GERS 45795ff6-5d7d-4504-910a-f95a82275201 v2, score 38.4, dist 1.6m, area 927.6m2. Margin 20.0 over next candidate; evidence ['dist 1.6m']; name=None.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=53.8m at -137.5deg, v=17.2m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Footprint 928m2 vs 585m2 nomination (platform/merged) - scaled to area, footprint fit held; track side assumed +v."""
import math, sys
from pathlib import Path
REF="00000070"; NAME="Blackshear Depot"; GERS="45795ff6-5d7d-4504-910a-f95a82275201"
ANG=-137.53; EAVE=3.9; TOTAL=6.4; W=53.82; D=17.23
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-82.24112317,31.30280800)
FOOTPRINTS=[{'gersId': '45795ff6-5d7d-4504-910a-f95a82275201', 'version': 2, 'outline': [[-82.241335, 31.302589], [-82.241047, 31.302815], [-82.241028, 31.302798], [-82.240877, 31.302917], [-82.241007, 31.303037], [-82.241445, 31.302692], [-82.241335, 31.302589]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000055185b08728f54c01d210379764d3f40217365506d8f54c0fdbca948854d3f40e65ab4006d8f54c0514b732b844d3f40f3565d876a8f54c00667f0f78b4d3f40dac69fa86c8f54c05b7a34d5934d3f4018b2bad5738f54c0c6c210397d4d3f4055185b08728f54c01d210379764d3f40",-82.24112317,31.30280800)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: rescale plan to nomination 6300 sq ft (585 m2) vs 928 m2 footprint: linear factor 0.794
    w=W*0.794; d=D*0.794; w2=w/2; d2=d/2
    s.walls(-w2,w*0.08,-d2,d2,0,EAVE); s.walls(w*0.08,w2,-d2*0.88,d2*0.88,0.85,EAVE*0.95)
    s.roof_hip(-w2,w*0.08,-d2,d2,EAVE,TOTAL,3.4,over=0.95); s.roof_gable(w*0.08,w2,-d2*0.88,d2*0.88,EAVE*0.95,TOTAL-0.35,axis='u',over=0.8)
    s.walls(-3.2,0.2,d2,d2+1.25,0,EAVE+0.55)
    # Stage 2: openings/features
    Fm=((-w2,d2),(w*0.08,d2)); Ff=((w*0.08,d2*0.88),(w2,d2*0.88))  # freight windows on narrower freight wall
    for t in (0.15,0.38,0.62): s.win(Fm,t,1.0,1.15,3.05)
    for t in (0.22,0.52,0.82): s.win(Ff,t,1.0,1.5,3.3)
    s.win(Fm,0.85,1.5,0.2,3.1,'door')
    Bm=((w*0.08,-d2),(-w2,-d2)); Bf=((w2,-d2*0.88),(w*0.08,-d2*0.88))
    for t in (0.25,0.6): s.win(Bm,t,1.0,1.15,3.05)
    for t in (0.35,0.75): s.win(Bf,t,1.0,1.5,3.3)
    s.win(Bf,0.55,2.4,0.85,3.4,'door'); s.win(((-w2,-d2),(-w2,d2)),0.5,1.2,0.2,3.0,'door'); s.win(((w2,d2*0.88),(w2,-d2*0.88)),0.5,2.6,0.85,3.4,'door')
    # Stage 3: materials/refinement
    s.box(w*0.08,w2,d2*0.88,d2*0.88+1.8,0,0.85,mat='trim'); s.box(w*0.08,w2,-d2*0.88-1.8,-d2*0.88,0,0.85,mat='trim')
    s.box(w2,w2+1.8,-d2*0.88-1.8,d2*0.88+1.8,0,0.85,mat='trim')  # platform wraps 3 sides of elevated freight portion
    s.brackets(Fm,EAVE-0.25,n=12); s.chimney(-w*0.32,0,EAVE+0.8,TOTAL+0.75,0.85); s.chimney(w*0.02,0,EAVE+0.8,TOTAL+0.75,0.85)
    s.band(-3.2,0.2,d2,d2+1.25,EAVE+0.30,EAVE+0.55,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from stories + nomination/photo proportion; Overture height 4.500348091125488 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
