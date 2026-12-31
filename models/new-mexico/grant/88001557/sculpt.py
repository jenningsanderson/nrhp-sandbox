#!/usr/bin/env python3
"""Ritch Hall (88001557), 10th St. SE of Fleming Hall, WNMU, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1906 masonry/stucco two-story California Mission Revival dormitory + basement, hipped asphalt roofs exposed rafters, Mission arch over entrance, double door sidelites large arched transom recessed arch, L plan with 1950 south addition terra-cotta coat-of-arms facade (simplified), remodelled 1925/1948. Photo west facade viewed.
MATCH: Exact name nearest 3.9m score 61.1; L plan approximated main + wing, footprint 1107m2 includes addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38m at 90deg, v depth 20m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001557"; NAME='Ritch Hall'; GERS="987e0ca5-b34c-4294-a1bc-0f0a792fd2e4"
ANG=90; EAVE=7.6; TOTAL=10.15; W=38; D=20; CU=0; CV=0
WALL=[0.91, 0.87, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.45, 0.32, 0.26, 1]; TEXTURE='stucco'
ANCHOR=(-108.28198296, 32.77661851)
FOOTPRINTS=[
 {'gersId': '987e0ca5-b34c-4294-a1bc-0f0a792fd2e4', 'version': 3, 'outline': [[-108.2821511, 32.77657], [-108.2821364, 32.7764419], [-108.2820383, 32.7764498], [-108.2815942, 32.7764858], [-108.2816012, 32.7765468], [-108.2816089, 32.7766139], [-108.2819704, 32.7765846], [-108.2819822, 32.7766881], [-108.2819978, 32.7768242], [-108.2821037, 32.7768156], [-108.282156, 32.7768114], [-108.2821416, 32.7766853], [-108.2821286, 32.7765718], [-108.2821511, 32.77657]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e000000f2c17cc30e125bc0018750a566634040b7c0d4850e125bc03fdfbb72626340400bae5eea0c125bc02dfe00b56263404092efada305125bc07a67fee263634040eb200ac105125bc01fe8b2e265634040cdf055e105125bc03c0f9315686340402a9c93cd0b125bc0e3c9c91f6763404077c311ff0b125bc0a05802846a634040d02280400c125bc0e5deb2f96e6340402865adfc0d125bc0e5828eb16e634040b1170ad80e125bc07a14538e6e634040d535a49b0e125bc05864856c6a6340400a911d650e125bc078ff69b466634040f2c17cc30e125bc0018750a566634040',-108.28198296,32.77661851)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-W2,-W2+14,-D2-9,-D2,0,EAVE-1.05); s.roof_hip(-W2,-W2+14,-D2-9,-D2,EAVE-1.05,TOTAL-1.55,3.5)  # 1950 south addition, demoted
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.0,over=0.4)  # steeper hip, not a slab
    # Stage 2: openings/features
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.35,0.8,3.05,'rect')  # centre bay is the Mission arch
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,0.95,0.95,2.65,'rect'); s.win(Rt,t,0.95,0.95,2.65,'rect'); s.win(Bk,t,0.95,0.95,2.65,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.35,4.45,6.85,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,0.95,4.75,6.45,'rect'); s.win(Rt,t,0.95,4.75,6.45,'rect'); s.win(Bk,t,0.95,4.75,6.45,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    # Stage 6: tall wide Mission arch (photo scale), exposed-rafter eave.
    s.box(-4.1,-3.0,D2-0.2,D2+0.9,0,EAVE+1.0,mat='wall'); s.box(3.0,4.1,D2-0.2,D2+0.9,0,EAVE+1.0,mat='wall')  # Mission-arch piers, full height
    s.box(-4.1,4.1,D2-0.2,D2+0.9,EAVE+0.45,EAVE+1.3,mat='wall'); s.box(-2.3,2.3,D2-0.2,D2+0.9,EAVE+1.3,EAVE+2.05,mat='wall')  # stepped Mission arch head above roofline
    s.box(-3.0,3.0,D2-0.75,D2-0.5,0,5.6,mat='accent')  # recessed entrance back
    s.win(((-3.0,D2+0.9),(3.0,D2+0.9)),0.5,4.6,0.08,5.9,'arch')  # tall recessed arched entrance
    s.win(((-3.0,D2-0.5),(3.0,D2-0.5)),0.5,2.4,0.12,3.6,'door')
    for tt in (0.16,0.84): s.win(((-3.0,D2-0.5),(3.0,D2-0.5)),tt,0.85,0.7,3.6,'rect')  # sidelites
    s.win(((-3.0,D2-0.5),(3.0,D2-0.5)),0.5,2.4,3.72,4.55,'rect')  # large arched transom field
    s.brackets(((-W2,D2),(W2,D2)),EAVE-0.05,n=26)  # exposed rafter tails, front eave
    for tt in (0.2,0.5,0.8): s.win(((-W2,-D2-9),(-W2+14,-D2-9)),tt,1.15,0.95,2.7,'rect'); s.win(((-W2,-D2-9),(-W2+14,-D2-9)),tt,1.15,4.15,5.9,'rect')  # 1950 south addition windows
    s.win(((-W2,-D2-9),(-W2+14,-D2-9)),0.5,2.2,5.35,6.85,'disc')  # coat-of-arms, enlarged  # coat-of-arms panel on addition
    s.band(-W2,W2,-D2,D2,3.7,3.95,mat='trim',off=0.07)
    s.steps(F,0.5,w=3.0,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.6m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
