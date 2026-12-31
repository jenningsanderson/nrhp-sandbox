#!/usr/bin/env python3
"""Franklin Block (84003228), 75 Congress St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1879 massive 3-story Victorian brick commercial block, Congress St south main facade, Vaughan Mall west, Fleet east; ground shops altered, central Congress entrance carved stone pilasters, paired arched windows 3rd story, single/paired arched 2nd, granite lintels west, corbelled cornice, plain brick parapet with Franklin 1879 plaque (pediments removed post-1920), U-shaped rear wings/vent shaft. Photo1 west+Congress viewed.
MATCH: REJECTED top baf1d9df J.J.Newberry 2080m2 merged ML footprint north/east overlapping rear; Franklin fills southerly block facing Congress. Chosen cf183f7e (36.8,3.2m,356m2,ht13.8) + eaa9f49c (27.4,12.6m,399m2) adjacent halves forming 31x23m block, assumptive identity_held (split footprint).
Frame: u width 31m at 34.6deg, v depth 23m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003228"; NAME="Franklin Block"; GERS="cf183f7e-0637-4133-a04b-36e73da17fe7"
ANG=34.6; EAVE=12.5; TOTAL=13.2; W=31; D=23
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-70.75887935, 43.076739538)
FOOTPRINTS=[{'gersId': 'cf183f7e-0637-4133-a04b-36e73da17fe7', 'version': 2, 'outline': [[-70.7589592, 43.0765663], [-70.7588068, 43.0766442], [-70.7589611, 43.0768302], [-70.759111, 43.0767541], [-70.7589592, 43.0765663]]}, {'gersId': 'eaa9f49c-ae76-45a8-84c3-87b357f0aafa', 'version': 1, 'outline': [[-70.7588068, 43.0766442], [-70.7586375, 43.0767307], [-70.7587913, 43.0769164], [-70.7589611, 43.0768302], [-70.7588068, 43.0766442]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e5bf9bc992b051c0e53cadeccc894540e07e654a90b051c0cb36267acf894540eadb93d192b051c02e2c6e92d58945402bc24d4695b051c0beaa0e14d3894540e5bf9bc992b051c0e53cadeccc894540",-70.75887935,43.076739538)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: U-plan rear -- front block + two rear wings, open
    # ventilation shaft between them (was a solid 31x23 block)
    s.walls(-15.5,15.5,-11.5,2.0,0,EAVE)  # Congress front block
    s.walls(-15.5,-4.0,2.0,11.5,0,EAVE)  # rear west wing
    s.walls(4.0,15.5,2.0,11.5,0,EAVE)  # rear east wing; shaft u-4..4 open
    s.box(-15.7,15.7,-11.7,2.2,EAVE,TOTAL,mat='roof')
    s.box(-15.7,-3.8,2.0,11.7,EAVE,TOTAL,mat='roof'); s.box(3.8,15.7,2.0,11.7,EAVE,TOTAL,mat='roof')
    s.walls(-4.0,4.0,2.0,3.2,0,4.0)  # low shaft-end wall
    F=((-15.5,-11.5),(15.5,-11.5))
    for c in (-12.4,-6.2,0,6.2,12.4):  # 3rd story: paired arches
     for du in (-0.9,0.9): s.win(F,(c+du+15.5)/31,1.05,8.6,11.8,'arch')
    for c in (-12.4,0,12.4):  # 2nd story alternating paired...
     for du in (-0.9,0.9): s.win(F,(c+du+15.5)/31,1.0,5.2,7.9,'arch')
    for c in (-6.2,6.2):  # ...with narrower singles
     s.win(F,(c+15.5)/31,1.25,5.2,7.9,'arch')
    for u in (-12.4,-6.2,6.2,12.4):  # shopfronts, centre bay is the door (no overlap)
     s.win(F,(u+15.5)/31,3.4,0.4,4.2,'rect')
    for seg,sgn in (((-15.5,-11.5),(-15.5,11.5)),1),(((15.5,11.5),(15.5,-11.5)),-1):
     for c in (-8.0,-1.5,5.0,9.5):  # side paired 3rd / single 2nd
      for dv in (-0.85,0.85):
       v=c+dv; t=(v+11.5)/23 if sgn>0 else (11.5-v)/23
       s.win(seg,t,0.95,8.6,11.8,'arch')
      t=(c+11.5)/23 if sgn>0 else (11.5-c)/23
      s.win(seg,t,1.15,5.2,7.9,'arch')
    for a,b in ((-15.5,-4.0),(4.0,15.5)):  # rear wing elevations
     for t in (0.25,0.5,0.75):
      s.win(((a,11.5),(b,11.5)),t,1.1,8.6,11.8,'arch'); s.win(((a,11.5),(b,11.5)),t,1.0,5.2,7.9,'arch')
    for u in (-4.0,4.0):  # shaft inner faces
     for t in (0.3,0.65):
      s.win(((u,2.0),(u,11.5)),t,1.0,5.2,7.9,'arch'); s.win(((u,2.0),(u,11.5)),t,1.0,8.6,11.8,'arch')
    s.win(((-15.5,-11.5),(15.5,-11.5)),0.5,2.4,0,4.6,'door')
    s.band(-15.5,15.5,-11.5,11.5,4.5,4.85,mat='trim',off=0.09); s.band(-15.5,15.5,-11.5,11.5,8.25,8.55,mat='trim',off=0.09)
    s.band(-15.5,15.5,-11.5,11.5,12.0,12.5,mat='trim',off=0.12); s.brackets(((-15.5,-11.8),(15.5,-11.8)),12.0,n=18)
    s.box(-3.2,3.2,-11.75,-11.45,12.55,13.15,mat='trim')  # Franklin 1879 plaque panel, lettering not modelled
    s.box(-1.8,-1.45,-11.8,-11.4,0,4.8,mat='trim'); s.box(1.45,1.8,-11.8,-11.4,0,4.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 13.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
