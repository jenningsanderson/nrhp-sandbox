#!/usr/bin/env python3
"""New Hampton Town House (98000198), Jct. of Town House Rd. and Dana Hill Rd., New Hampton.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). Town House: tall 1.5-storey gable main block, south lateral facade to common, 5 bays: 4 large 20/15 windows in pairs with board shutters, central 6-panel entry flanked pilasters, 1-storey gabled porch octagonal tapered pillars granite slab/step, sign above entry (lettering not modelled); E/W gable ends 4x 20/15 paired + 15/15 gable window; wide corner pilasters, box cornice returns, brick chimney each ridge end, clapboard/asphalt; rear north 3 one-storey shed additions (kitchen/stage taller centre/privy) novelty siding corrugated metal roofs. Photo 1 viewed.
MATCH: confident: top score 86 name-sim 1.00 dist 4.0m, 237m2 rectangle main+rear additions. GERS 09e4124c-b830-440c-9328-4d8a6c2e8e7f v2 score 86.0 dist 4.0m area 237.0m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor=footprint ring vertex-mean, never NRHP point [-71.62823321499997, 43.62430045900004].
Frame u at 37deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="98000198"; NAME="New Hampton Town House"; GERS="09e4124c-b830-440c-9328-4d8a6c2e8e7f"
ANG=37; EAVE=4.7; TOTAL=8.3
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.628180525,43.624198375)
FOOTPRINTS=[{'gersId': '09e4124c-b830-440c-9328-4d8a6c2e8e7f', 'version': 2, 'outline': [[-71.6283151, 43.6242106], [-71.6282003, 43.6241012], [-71.6280459, 43.6241862], [-71.6281608, 43.6242955], [-71.6283151, 43.6242106]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004f85895036e851c084680822e6cf454098f5076f34e851c07ab2518ce2cf4540c3386ee731e851c0a8ce5955e5cf454045285bc933e851c01ec539eae8cf45404f85895036e851c084680822e6cf4540",-71.628180525,43.624198375)
T,_th=uv_transform(ANG)
F=((-7.8,-6.0),(7.8,-6.0)); Lf=((-7.8,3.0),(-7.8,-6.0)); Rt=((7.8,-6.0),(7.8,3.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.8,7.8,-6.0,3.0,0,EAVE); s.roof_gable(-7.8,7.8,-6.0,3.0,EAVE,TOTAL,axis='u',over=.35)
    s.walls(-7.8,-2.6,3.0,7.6,0,2.9); s.roof_shed_v(-7.8,-2.6,3.0,7.6,3.4,2.7,over=.2)
    s.walls(-2.6,2.6,3.0,7.6,0,4.1); s.roof_shed_v(-2.6,2.6,3.0,7.6,4.6,3.9,over=.2)
    s.walls(2.6,7.8,3.0,7.6,0,2.9); s.roof_shed_v(2.6,7.8,3.0,7.6,3.4,2.7,over=.2)
    s.box(-1.7,1.7,-7.6,-6.0,0,.45,mat='trim'); s.roof_gable(-1.7,1.7,-7.6,-6.0,3.2,4.3,axis='v',over=.25)
    for u in (-5.6,-3.2,3.2,5.6): s.win(F,(u+7.8)/15.6,1.25,1.3,3.7)
    s.win(F,.5,1.2,0,2.8,'door')
    for seg in (Lf,Rt):
     for t in (.18,.38,.62,.82): s.win(seg,t,1.15,1.3,3.7)
     s.win(seg,.5,1.0,5.4,6.8)
    s.win(((-7.8,7.6),(-2.6,7.6)),.5,.95,1.1,2.5); s.win(((2.6,7.6),(7.8,7.6)),.5,.95,1.1,2.5)
    s.band(-7.8,7.8,-6.0,3.0,4.3,EAVE,mat='trim',off=.12); s.band(-7.8,7.8,-6.0,3.0,0,.6,mat='accent',off=.05)
    for u in (-5.6,-3.2,3.2,5.6): s.box(u+1.35 if u<0 else u-1.85,u+1.85 if u<0 else u-1.35,-6.18,-6.02,1.3,3.7,mat='trim')
    s.column(-1.45,-7.35,.45,3.2,.16); s.column(1.45,-7.35,.45,3.2,.16)
    s.chimney(-6.8,-1.5,6.8,9.0,.7,mat='accent'); s.chimney(6.8,-1.5,6.8,9.0,.7,mat='accent')
    s.steps(((-1.7,-7.6),(1.7,-7.6)),.5,w=2.6,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 8.3m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
