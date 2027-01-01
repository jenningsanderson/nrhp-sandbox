#!/usr/bin/env python3
"""Hopkins, John M., Cabin (83000186), SW of Folkston, off GA 121/23, Folkston.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. John M. Hopkins Cabin at Camp Cornelia: 30x24ft end-notched heart-pine log cabin on sleeper timbers/hexagonal blocks, gable roof (asphalt shingles, orig. cypress), shed roofs over open front porch and screen-enclosed rear porch, 20ft chimney up east side protruding ~3.5ft above ridge, four rooms. Photo 1 (front of cabin) viewed.
MATCH: Nearest candidate 14.9m, score 25.1, area 99.4m2, 9.6x10.4m bbox vs documented 9.1x7.3m cabin plus porches; next candidate 90m/352m2 rejected by size/distance. No road-name evidence in match data: assumptive, identity_held.
Frame: u width 9.6m at 180.0deg, v depth 10.4m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83000186"; NAME="Hopkins, John M., Cabin"; GERS="a7e7bded-e931-4db4-90c2-24da597f5050"
ANG=180.0; EAVE=2.7; TOTAL=5.15; W=9.6; D=10.4
WALL=[0.30, 0.19, 0.11, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="wood"
ANCHOR=(-82.127911,30.739128)
FOOTPRINTS=[{'gersId': 'a7e7bded-e931-4db4-90c2-24da597f5050', 'version': 4, 'outline': [[-82.127961, 30.739175], [-82.127961, 30.739081], [-82.127861, 30.739081], [-82.127861, 30.739175], [-82.127961, 30.739175]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000768a5583308854c05305a3923abd3e40768a5583308854c05018946934bd3e40c45be7df2e8854c05018946934bd3e40c45be7df2e8854c05305a3923abd3e40768a5583308854c05305a3923abd3e40",-82.127911,30.739128)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-4.6,3.2),(4.6,3.2)); Bk=((4.6,-3.2),(-4.6,-3.2)); Lf=((-4.6,-3.2),(-4.6,3.2)); Rt=((4.6,3.2),(4.6,-3.2))
def build():
    # stage-5: lower roof pitch, chimney to documented ~3.5ft above ridge and narrower, deepen log colour, enlarge porches; identity remains assumptive/held
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.6,4.6,-3.2,3.2,0,EAVE)
    s.roof_gable(-4.6,4.6,-3.2,3.2,EAVE,4.05,axis='u',over=0.45)
    s.box(-4.8,4.8,3.2,5.5,0,0.35,mat='trim')
    s.roof_shed_v(-4.8,4.8,3.2,5.6,2.7,2.2)
    s.walls(-4.8,4.8,-5.4,-3.2,0.35,2.3,sides='SW')
    s.roof_shed_v(-4.8,4.8,-5.5,-3.2,2.2,2.7)
    s.win(F,0.5,1.05,0.35,2.3,'door')
    for t in (0.18,0.82): s.win(F,t,1.0,0.95,2.15)
    for seg in (Lf,Rt): s.win(seg,0.5,0.95,0.95,2.15)
    s.win(Bk,0.35,0.95,0.95,2.15); s.win(Bk,0.68,1.0,0.35,2.3,'door')
    s.chimney(-4.95,0,0,5.15,0.65)  # east chimney, ~1.1m above 4.05m ridge per Section 7
    for u in (-4.55,-1.5,1.5,4.55): s.column(u,5.25,0.35,2.25,0.11,mat='accent')
    s.rail(((-4.8,5.35),(4.8,5.35)),0.4,1.1,n=13)
    for h in (0.5,0.95,1.4,1.85,2.3): s.band(-4.6,4.6,-3.2,3.2,h,h+0.09,mat='accent',off=0.04)
    s.steps(((-4.8,5.5),(4.8,5.5)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.7m/total 5.15m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
