#!/usr/bin/env python3
"""Light Hall (88001556), N side of College Ave. at B St., WNMU, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1928 two-story painted brick Renaissance Revival library/auditorium, T-shaped, truncated hipped asphalt roof gabled dormer louvers exposed rafters, 6/6 double-hung brick/continuous sills, double entry arched 8-lite transom cast-concrete entablature round pilasters keystone arch, auditorium triple double doors brick pilasters, round recessed panel north end. Photo south facade viewed.
MATCH: Top candidate named Fleming Hall (duplicate/wrong) rejected; reassigned to exact-name Light Hall footprint 121m from NRHP point (campus point offset). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36m at 180deg, v depth 18m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001556"; NAME='Light Hall'; GERS="caa8c2a1-dd22-4a1b-8dee-02c023bc447c"
ANG=180; EAVE=7.8; TOTAL=10.0; W=36; D=18; CU=0; CV=0
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.45, 0.34, 0.28, 1]; TEXTURE='brick'
ANCHOR=(-108.2828987, 32.77553081)
FOOTPRINTS=[
 {'gersId': 'caa8c2a1-dd22-4a1b-8dee-02c023bc447c', 'version': 4, 'outline': [[-108.2829926, 32.7754956], [-108.2831122, 32.7755078], [-108.2831301, 32.7754197], [-108.2831457, 32.7753448], [-108.2829419, 32.7753256], [-108.2827522, 32.7753062], [-108.282738, 32.7753726], [-108.2827168, 32.7754715], [-108.2828316, 32.7754832], [-108.2828287, 32.7754983], [-108.2828032, 32.7756297], [-108.2827649, 32.7756262], [-108.2827591, 32.7756532], [-108.2827782, 32.7756551], [-108.2827734, 32.7756796], [-108.2828882, 32.7756889], [-108.2829804, 32.7756971], [-108.2829898, 32.7756497], [-108.2829613, 32.7756466], [-108.2829917, 32.7755], [-108.2829926, 32.7754956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000a480fe8c1c125bc090189870436340405006a2821e125bc07e65efd643634040d800b6cd1e125bc04a16e6f3406340403260240f1f125bc0d48f977f3e634040c2ca57b81b125bc034e087de3d634040d0f7ae9c18125bc06ab1ca3b3d63404088d51f6118125bc0749bcb683f634040e881340818125bc073bd6da6426340409f11b6e919125bc0784c930843634040b1378cdd19125bc0434d3e874363404011cd977219125bc035a781d5476340403b7df3d118125bc0db7525b8476340405fc99fb918125bc0d584a39a486340406441bc0919125bc0e1bc93aa48634040704b9af518125bc0511619784963404028db1bd71a125bc063af1cc6496340402ddad2591c125bc0100de60a4a634040800640811c125bc07c53477d486340402762b6091c125bc07620466348634040862238891c125bc02506819543634040a480fe8c1c125bc09018987043634040',-108.2828987,32.77553081)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-9,9,-D2-8,-D2,0,EAVE); s.roof_hip(-9,9,-D2-8,-D2,EAVE,TOTAL-0.5,4.0)  # T auditorium rear wing
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.8,over=0.35)
    # Stage 2: openings/features
    for t in (0.06,0.105,0.19,0.235,0.32,0.365,0.635,0.68,0.765,0.81,0.895,0.94): s.win(F,t,1.45,0.68,3.32,'rect')  # grouped tall 6/6, ground, enlarged
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,0.95,0.95,2.65,'rect'); s.win(Rt,t,0.95,0.95,2.65,'rect'); s.win(Bk,t,0.95,0.95,2.65,'rect')
    for t in (0.06,0.105,0.19,0.235,0.32,0.365,0.635,0.68,0.765,0.81,0.895,0.94): s.win(F,t,1.45,4.22,7.02,'rect')  # grouped tall 6/6, upper, enlarged
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,0.95,4.85,6.55,'rect'); s.win(Rt,t,0.95,4.85,6.55,'rect'); s.win(Bk,t,0.95,4.85,6.55,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-2.5,-0.85,0.85,2.5): s.box(u-0.34,u+0.34,D2,D2+0.75,0,4.35,mat='trim')  # cast-concrete pilasters
    s.box(-3.6,3.6,D2-0.1,D2+0.95,4.35,5.05,mat='trim')  # full entablature
    s.win(F,0.5,2.3,0.12,3.6,'door'); s.win(F,0.5,2.3,3.68,4.28,'arch')  # arched 8-lite transom
    s.band(-W2,W2,-D2,D2,0.68,0.88,mat='trim',off=0.09); s.band(-W2,W2,-D2,D2,4.22,4.42,mat='trim',off=0.09)  # continuous sills
    for u in (-11,0,11): s.dormer(u,D2-1.7,'S',7.0,w=1.95,h=1.85,depth=1.25)  # gabled dormer louvers, enlarged
    for tt in (0.32,0.5,0.68): s.win(((-9,-D2-8),(9,-D2-8)),tt,1.6,0.12,3.3,'door')  # auditorium triple doors, rear wing
    for tt in (0.2,0.5,0.8):  # rear wing tall windows, both floors (was blank)
        s.win(((-9,-D2-8),(9,-D2-8)),tt,1.35,4.3,6.9,'rect')
        s.win(((-9,-D2),(-9,-D2-8)),tt,1.25,0.85,3.2,'rect'); s.win(((9,-D2-8),(9,-D2)),tt,1.25,0.85,3.2,'rect')
        s.win(((-9,-D2),(-9,-D2-8)),tt,1.25,4.35,6.85,'rect'); s.win(((9,-D2-8),(9,-D2)),tt,1.25,4.35,6.85,'rect')
    s.win(Bk,0.5,1.7,5.2,6.9,'disc')  # north round panel
    s.band(-W2,W2,-D2,D2,3.8,4.05,mat='trim',off=0.08)
    s.steps(F,0.5,w=3.2,top=0.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.0m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
