#!/usr/bin/env python3
"""Bank of Sparks (07001013), 948 Victorian Ave., Sparks.
Evidence read/viewed: Bank of Sparks Romanesque Revival 1-story linear N-S facing Victorian Ave: red brick+rusticated gray stone quoins, large stone elliptical arch south display window, flat roof stone cornice/parapet scroll corner stones, arched west entrance deep, recessed 1/1 windows; 1955 rear contributing building west storefront canted entry, display windows, stucco cornice awning, multi-panel metal wall pink/green. Photos PDF not digitized: text-only.
MATCH: Top a3f3bd9c score38.4 dist1.6m area317m2 41x8m score>=34; footprint includes bank+1955 rear building, both modelled.
Frame: u at 90deg from east, u -20..20m, v -3.8..3.8m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.75531822857144, 39.535121971428566), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.10); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="07001013"; NAME='Bank of Sparks'; GERS="a3f3bd9c-daf8-44c3-a594-9544a1485e1a"
ANG=90; EAVE=5.4; TOTAL=6.2
U0,U1,V0,V1=-20,20,-3.8,3.8
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.38, 0.48, 0.42, 1]; TEXTURE="brick"  # green metal accent; stonework in trim
ANCHOR=(-119.75531822857144,39.535121971428566)
FOOTPRINTS=[
 {'gersId': 'a3f3bd9c-daf8-44c3-a594-9544a1485e1a', 'version': 2, 'outline': [[-119.755356, 39.5352033], [-119.7553572, 39.5349959], [-119.7553573, 39.5349784], [-119.7552682, 39.5349781], [-119.755268, 39.5349977], [-119.7552657, 39.53535], [-119.7553552, 39.5353504], [-119.755356, 39.5352033]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000009835b1c057f05dc00b1baf8a81c4434015b3b9c557f05dc03effe2be7ac44340df1225c657f05dc08008162c7ac443405dad6e5056f05dc0c1c991297ac44340c8ed974f56f05dc0b577fccd7ac443409852f24556f05dc0f1f44a5986c44340443756bd57f05dc044f3a55c86c443409835b1c057f05dc00b1baf8a81c44340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-20,2,V0,V1,0,EAVE)  # original bank, south end -u
    s.box(-20.3,2.3,V0-.3,V1+.3,EAVE,EAVE+.55,mat='trim')
    s.box(-20.3,-18.2,V0-.35,V1+.35,EAVE+.55,EAVE+1.25,mat='trim')  # scroll parapet corners
    s.box(-.1,2.3,V0-.35,V1+.35,EAVE+.55,EAVE+1.15,mat='trim')
    s.brackets(((-20,V1),(2,V1)),EAVE+.42,n=20)  # dentil cornice
    s.walls(2,20,V0,V1,0,6.4)  # 1955 rear building
    s.box(1.8,20.3,V0-.3,V1+.3,6.4,6.85,mat='trim')
    s.win(((-20,V0),(-20,V1)),.5,4.2,.7,4.3,'arch')  # south elliptical arch display
    for t in (.12,.3,.48): s.win(F,t,1.05,1.3,3.95,'arch')  # recessed arched sash
    s.win(F,.66,1.5,.1,3.4,'arch')
    for t in (.60,.72,.88,.965): s.win(F,t,2.6,.45,3.65)  # 1955 display windows
    s.box(2.2,19.9,V1,V1+.22,3.75,4.55,mat='accent')  # green metal panel band
    for u in (3.2,8.6,14.6,19.4): s.box(u-.55,u+.55,V1,V1+.18,.3,3.75,mat='wall')  # pink panel piers
    s.prism([(10.2,V1),(11.1,V1+1.15),(12.6,V1+1.15),(13.4,V1)],0,3.7,mat='trim')  # canted entry
    s.win(((11.1,V1+1.15),(12.6,V1+1.15)),.5,1.25,.08,3.25,'door')
    s.box(2.0,20.2,V1,V1+.35,4.55,4.95,mat='trim')  # stucco cornice
    s.roof_shed_v(3,19.5,V1+.15,V1+1.6,3.95,3.6,over=.12)  # awning
    for t in (.15,.35,.55,.75,.92): s.win(Bk,t,1.1,1.4,3.9)
    for u in (-19.85,1.85):  # rusticated stone quoins, alternating blocks
        for i in range(7):
            w=.62 if i%2 else .4; z=i*.77
            s.box(u-w/2,u+w/2,V1-.06,V1+.3,z,z+.68,mat='trim')
            s.box(u-w/2,u+w/2,V0-.3,V0+.06,z,z+.68,mat='trim')
    for u in (-15.2,-8.0,-.8):
        s.box(u-.78,u+.78,V1,V1+.2,3.95,4.18,mat='trim'); s.box(u-.78,u+.78,V1,V1+.22,1.08,1.28,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.4m/total 6.2m from nomination form, photo proportion and Overture height None.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.10)"}))
if __name__=="__main__":
    main()
