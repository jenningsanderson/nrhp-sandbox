#!/usr/bin/env python3
"""Wolleson--Nicewander Building (79002004), 615 Delaware St., Perry.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1900 Wolleson-Nicewander/Triton Building two-story red brick/sandstone Richardsonian Romanesque, four arched second-story windows with colonnettes/lion heads, wrought-iron railings, TRITON parapet sign, eyebrow dormers, first floor later concrete veneer over original facade, large double door with horseshoe rosette. Photo front detail viewed.
MATCH: score35.5 dist4.5 but footprint 1559m2 merged block 47.7x34.5; model 16x15m front block offset toward point, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at 180deg, v depth 15m, front facade at +v, centre offset (23,16)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79002004"; NAME="Wolleson--Nicewander Building"; GERS="9f004852-d6a4-432f-a033-20546a12a8c1"
ANG=180; EAVE=7.6; TOTAL=9.2; W=16; D=15; OU=23; OV=16
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-97.28614609,36.28757978)
FOOTPRINTS=[{'gersId': '9f004852-d6a4-432f-a033-20546a12a8c1', 'version': 1, 'outline': [[-97.2864968, 36.2873688], [-97.2859946, 36.2873713], [-97.2859651, 36.2873934], [-97.2859671, 36.2876289], [-97.2860491, 36.2876285], [-97.2860495, 36.2876793], [-97.2861091, 36.287679], [-97.2861087, 36.2876327], [-97.2861837, 36.2876323], [-97.2861841, 36.2876825], [-97.2864992, 36.2876809], [-97.2864968, 36.2873688]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000279aacf6555258c005f23680c824424049754bbc4d5258c08da72f95c8244240081390404d5258c00a0b934ec9244240d88ef3484d5258c036711706d12442403763e2a04e5258c0e272bc02d124424061e28fa24e5258c03b9ee0acd2244240a2e58a9c4f5258c07c5f5caad22442407866dd9a4f5258c04ee1f725d12442407d0970d5505258c0fae29c22d1244240a7881dd7505258c0d690b8c7d22442402195bd00565258c088974cbad2244240279aacf6555258c005f23680c8244240",-97.28614609,36.28757978)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.4,over=0.25)
    s.band(U0,U1,V0,V1,EAVE-0.2,EAVE+0.35,mat='trim',off=0.12)
    # Stage 2: openings/features
    for t in (.16,.39,.61,.84): s.win(F,t,2.35,4.25,7.15,'arch')
    for t in (.16,.84): s.win(F,t,2.2,0.8,3.55)
    s.win(F,.5,2.5,0.15,3.6,'door')
    for t in (.25,.55,.85):
     s.win(Lf,t,1.15,4.5,6.9,'arch'); s.win(Rt,t,1.15,4.5,6.9,'arch'); s.win(Lf,t,1.15,1.1,3.3); s.win(Rt,t,1.15,1.1,3.3)
    # Stage 3: materials/refinement
    s.box(OU-4.2,OU+4.2,V1,V1+0.38,7.8,8.8,mat='accent')
    for t in (.16,.39,.61,.84):
     u=U0+t*W; s.rail(((u-1.2,V1+0.38),(u+1.2,V1+0.38)),4.1,5.0,n=9); s.box(u-0.95,u+0.95,V1-1.55,V1-0.45,7.95,8.42,mat='wall'); s.win(((u-0.95,V1-0.44),(u+0.95,V1-0.44)),.5,1.35,8.03,8.36)
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.1)
    # Stage 5 fix: larger TRITON parapet sign panel (above, lettering not
    # modelled), eyebrow dormers as low wide forms, lion-head blocks and
    # colonnettes flanking the four arched windows, horseshoe rosette.
    for t in (.275,.5,.725):
     u=U0+t*W; s.box(u-0.42,u+0.42,V1-0.02,V1+0.42,5.55,6.35,mat='accent')
    for t in (.16,.39,.61,.84):
     u=U0+t*W
     for du in (-1.38,1.38): s.column(u+du,V1+0.22,4.15,7.25,0.13)
    s.win(F,.5,1.15,6.15,7.3,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.2m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
