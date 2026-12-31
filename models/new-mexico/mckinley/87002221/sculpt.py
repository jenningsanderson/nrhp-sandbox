#!/usr/bin/env python3
"""El Morro Theater (87002221), 205--209 W. Coal Ave., Gallup.
Evidence: 1928 Spanish Colonial Revival theater, two-story row building barrel-vault roof clay-tile parapet cap, symmetrical stucco facade, central ornate columns/architrave, porthole openings, curvilinear gable parapet with shields, nine arched upper windows, two storefronts flanking recessed foyer/ticket booth, marquee. Photo viewed.
MATCH: own record has no candidates (NRHP point ~3km north, wrong); reassigned to 'Historic El Morro Theatre' footprint from 201-203 W Coal candidate list, adjacent address 205-209 W Coal, 776m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.8m at 20deg, v depth 40m, front facade at +v, centre offset (-1.2,-3.6).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002221"; NAME='El Morro Theater'; GERS="f8f60847-74a4-4ead-8968-00e64ea3fbc4"
ANG=20; EAVE=9.2; TOTAL=11.4; W=17.8; D=40; CU=-1.2; CV=-3.6
WALL=[0.92, 0.86, 0.73, 1]; ROOF=[0.58, 0.33, 0.22, 1]; ACCENT=[0.12, 0.26, 0.27, 1]; TEXTURE='stucco'
ANCHOR=(-108.74265738,35.52690167)
FOOTPRINTS=[
 {'gersId': 'f8f60847-74a4-4ead-8968-00e64ea3fbc4', 'version': 2, 'outline': [[-108.7426483, 35.5271084], [-108.7428297, 35.5270538], [-108.7427112, 35.5267933], [-108.7426621, 35.5266852], [-108.7424807, 35.5267399], [-108.7426123, 35.5270294], [-108.7426483, 35.5271084]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000853bbc8c872f5bc034b9bd4978c34140d7ff94858a2f5bc0c31db97f76c34140de978e94882f5bc03fa07df66dc34140a3de9dc6872f5bc0c4a4ae6b6ac34140511ac5cd842f5bc0c9ff89366cc34140df86bdf5862f5bc0e8830ab375c34140853bbc8c872f5bc034b9bd4978c34140',-108.74265738,35.52690167)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): facade identity restored: nine large arched windows with pilasters/architrave, stepped curvilinear parapet with shields/portholes, barrel-vault stepped strips replacing gable, recessed foyer/ticket booth, marquee fascia/letter bars/tie rods, party sides blank
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    # barrel-vault roof: stepped longitudinal strips (curved profile), clay-tile parapet cap
    for i in range(13):  # smoother barrel vault, stucco not brown slab
        a=U0+i*W/13; h=EAVE+0.3+1.8*(1-((i-6)/6.6)**2)
        s.box(a,U0+(i+1)*W/13,V0,V1,EAVE,h,mat='wall')
    s.band(U0,U1,V0,V1,EAVE-0.1,EAVE+0.42,mat='roof',off=0.12)
    # curvilinear gable parapet: stepped arch profile + shields + portholes
    for i,h in enumerate((10.1,10.9,11.55,11.9,11.55,10.9,10.1)):
        s.box(CU-5.25+i*1.5,CU-3.75+i*1.5,V1-0.35,V1+0.22,EAVE+0.3,h,mat='wall')
    for u in (CU-3.6,CU,CU+3.6): s.win(F,0.5+(u-CU)/W,1.05,10.15,11.2,'disc')
    for u in (CU-7.7,CU+7.7): s.win(F,0.5+(u-CU)/W,1.15,6.7,7.85,'disc')  # portholes
    # nine LARGE arched upper windows with pilaster columns between
    for i in range(9):
        t=0.09+i*0.1025; s.win(F,t,1.18,5.35,8.35,'arch')
    for i in range(10):
        u=U0+0.55+i*(W-1.1)/9; s.column(u,V1+0.16,4.95,8.75,0.17,mat='trim')
    s.box(U0+0.3,U1-0.3,V1,V1+0.34,8.72,9.05,mat='trim')  # architrave
    # recessed foyer + ticket booth, flanking storefronts, proper marquee
    s.win(F,0.5,4.4,0.12,3.7,'rect')
    s.box(CU-0.85,CU+0.85,V1+0.15,V1+1.15,0,2.55,mat='trim')
    s.win(((CU-0.85,V1+1.15),(CU+0.85,V1+1.15)),0.5,1.15,1.05,2.3,'rect')
    for t in (0.17,0.83): s.win(F,t,3.6,0.5,3.45,'rect')
    s.box(CU-6.8,CU+6.8,V1,V1+2.5,3.95,4.22,mat='trim')  # marquee deck/soffit
    s.box(CU-6.8,CU+6.8,V1+2.28,V1+2.55,4.22,5.5,mat='trim')  # taller marquee fascia
    s.box(CU-6.8,CU-6.52,V1,V1+2.55,4.22,5.5,mat='trim'); s.box(CU+6.52,CU+6.8,V1,V1+2.55,4.22,5.5,mat='trim')  # marquee returns
    for i in range(13): s.box(CU-6.0+i*1.0-0.09,CU-6.0+i*1.0+0.09,V1+2.35,V1+2.5,4.02,4.2,mat='accent')  # marquee bulbs
    for i in range(9): s.box(CU-5.6+i*1.4-0.42,CU-5.6+i*1.4+0.42,V1+2.55,V1+2.64,4.48,4.92,mat='accent')
    for u in (CU-6.2,CU+6.2): s.box(u-0.06,u+0.06,V1+0.2,V1+2.3,5.0,5.14,mat='accent')  # tie rods
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 11.4m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
