#!/usr/bin/env python3
""" Carter, Leonard, House (89001212), 311 S. Wayne St., Jesup.
Evidence: 2.5-story frame Queen Anne house with Neoclassical features, asymmetrical massing, turret, wrap-around porch with gazebo corner, corbeled brick chimneys, decorative asphalt shingle roof, bay windows, fishscale shingles, Ionic porch columns, wide entablatures, elaborate cornices, stained-glass transoms, heart-pine weatherboard, red brick foundation. Photos 2-3 viewed (front portico, round gazebo porch left).
MATCH: score 90.0 point-in-footprint, dist 0, area 267.2 m2, margin 77.9; outline 20.5x13.8 m incl. porch/turret zone. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -44.7deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89001212"; NAME='Carter, Leonard, House'; GERS="8b111605-1b30-441b-a257-38ddb1a3038a"
ANG=-44.7; EAVE=7.6; TOTAL=12.8
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-81.88212467,31.60044800)
FOOTPRINTS=[
 {'gersId': '8b111605-1b30-441b-a257-38ddb1a3038a', 'version': 2, 'outline': [[-81.882269, 31.600459], [-81.882116, 31.600329], [-81.882013, 31.600417], [-81.882083, 31.600476], [-81.882092, 31.600468], [-81.882175, 31.600539], [-81.882269, 31.600459]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000093516518777854c0c09657aeb7993f40d0d1aa96747854c023d74d29af993f406669a7e6727854c062f6b2edb4993f40e256410c747854c06c088ecbb8993f400c040132747854c0664b5645b8993f405396218e757854c0f9f884ecbc993f4093516518777854c0c09657aeb7993f40",-81.88212467,31.60044800)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.5,9.5,-5.5,4.6,0,EAVE)
    s.roof_hip(-8.5,9.5,-5.5,4.6,EAVE,11.0,4.5)
    s.roof_gable(-3,4,-5.5,4.6,EAVE,11.4,axis='v',over=0.3)  # cross gable
    s.cyl(-8.5,-5.5,2.3,0,9.2,mat='wall',seg=12)  # turret
    s.cone(-8.5,-5.5,2.45,9.2,TOTAL,mat='roof',seg=12)  # stage-5: turret cone no longer dominates
    # Stage 2: openings/features
    F=((-8.5,-5.5),(9.5,-5.5)); Bk=((9.5,4.6),(-8.5,4.6))
    for u in (-4.5,-2.0): s.win(F,(u+8.5)/18,1.1,1.4,3.9); s.win(F,(u+8.5)/18,1.1,5.0,7.1)
    for u in (4.2,5.9,7.6,9.0):  # four-window right bay, Photos 1/3
        s.win(F,(u+8.5)/18,0.95,1.4,3.9); s.win(F,(u+8.5)/18,0.95,5.0,7.1)
    s.win(F,0.55,1.5,0.3,3.6,'door')
    for t in (0.18,0.38,0.62,0.84):
        s.win(Bk,t,1.05,1.4,3.9); s.win(Bk,t,1.05,5.0,7.1)
    for seg in (((-8.5,4.6),(-8.5,-5.5)),((9.5,-5.5),(9.5,4.6))):
        for t in (0.3,0.7): s.win(seg,t,1.05,1.4,3.9); s.win(seg,t,1.05,5.0,7.1)
    s.win(((-3,-5.5),(4,-5.5)),0.5,0.9,8.3,9.9)  # gable window
    # Stage 3: materials/refinement
    s.box(-10.6,9.9,-8.8,-5.5,0,0.55,mat='trim')  # wrap porch deck, front
    s.box(-10.6,-8.5,-5.5,3.8,0,0.55,mat='trim')
    s.roof_shed_v(-10.6,2.9,-8.8,-5.3,3.55,4.35)  # porch roof left/centre only; right bay carries balcony
    s.roof_shed_u(-10.6,-8.5,-5.5,3.8,3.55,4.35)
    s.cyl(-8.5,-7.2,2.4,0,0.55,mat='trim',seg=12)  # round gazebo porch deck, left
    s.cone(-8.5,-7.2,2.65,3.55,4.95,mat='roof',seg=12)  # gazebo cone roof
    for u in (-5,-1,3,7,9.3): s.column(u,-8.45,0.55,3.55,0.15)
    for a in (200,240,280,320): s.column(-8.5+2.15*math.cos(math.radians(a)),-7.2+2.15*math.sin(math.radians(a)),0.55,3.55,0.13)
    for v in (-3,0,3.2): s.column(-10.25,v,0.55,3.55,0.13)
    s.rail(((-5.8,-8.6),(9.7,-8.6)),0.55,1.45,n=16)
    s.box(2.9,9.9,-8.8,-5.5,4.2,4.45,mat='trim')  # stage-5: second-story balcony deck over right porch
    s.rail(((2.9,-8.65),(9.75,-8.65)),4.45,5.35,n=12); s.rail(((9.75,-8.65),(9.75,-5.6)),4.45,5.35,n=5)
    for u in (3.4,6.4,9.4): s.column(u,-8.45,4.45,7.0,0.14)  # balcony columns to entablature
    s.box(2.9,9.9,-8.9,-5.5,7.0,7.35,mat='trim')  # wide entablature over balcony bay
    s.box(-1.9,2.9,-8.9,-5.5,6.9,7.3,mat='trim')  # central entry portico entablature
    s.roof_gable(-1.9,2.9,-8.9,-5.5,7.3,8.75,axis='v',over=0.15,mat='roof',gable='trim')  # pedimented portico
    for u in (-1.3,2.3): s.column(u,-8.5,0.55,6.9,0.19)  # Ionic portico columns
    s.box(-2.6,3.6,-5.72,-5.48,8.55,9.35,mat='trim')  # fishscale-shingle gable band (simplified)
    for u,v in ((-5,2.5),(6,2.5),(2,-3)): s.chimney(u,v,9.3,12.2,0.85)
    s.band(-8.5,9.5,-5.5,4.6,7.25,7.6,mat='trim',off=0.08)
    s.steps(((-10.6,-8.8),(9.9,-8.8)),0.53,w=3.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/ridge 11m/turret cone 12.8m from 2.5-story, 12 ft ceilings; Overture height 4.67m rejected.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
