#!/usr/bin/env python3
"""Muheim House (79000414), 207 Youngblood Ave., Bisbee.
Evidence read/viewed: Irregular-plan one-story frame house, cross-gable roof, cone-roofed circular tower (9ft diameter parlor) skirted by 8ft semicircular porch with turned posts/ornamental brackets, vertical wainscoting at porch, projecting front porch. Photos 1-2 viewed. Tower top was removed in 1960s per nomination; modelled as documented original cone.
MATCH: Named 'Muheim Heritage House' footprint chosen (27.2m, 160.9m2) over nearer unnamed footprints (0.2m/129.8m2 and 7.2m/74.9m2) by name convergence; identity_held, duplicate-claim risk flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.5m at -84.4deg, v depth 8.7m, modelled block offset (2.1,0.0) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000414"; NAME='Muheim House'; GERS="c432bddd-c1c7-4e2d-ac0f-329272a178ba"
ANG=-84.4; EAVE=3.6; TOTAL=5.6; W=18.5; D=8.7; OX=2.1; OY=0.0
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="wood"
ANCHOR=(-109.91280733,31.44629267)
FOOTPRINTS=[
 {'gersId': 'c432bddd-c1c7-4e2d-ac0f-329272a178ba', 'version': 1, 'outline': [[-109.9128603, 31.4463534], [-109.9128413, 31.4461869], [-109.9127501, 31.4461945], [-109.9127629, 31.4463069], [-109.9127691, 31.4463609], [-109.9128603, 31.4463534]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000046949b4d6c7a5bc05a75673744723f400a7ceafd6b7a5bc05467ff4d39723f40ed3a657f6a7a5bc0b32781cd39723f40232015b56a7a5bc0a97a432b41723f40295316cf6a7a5bc08fb63bb544723f4046949b4d6c7a5bc05a75673744723f40",-109.91280733,31.44629267)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # cross-gable: main block long axis u + front cross wing toward -v (west front)
    s.walls(-W2+OX,W2+OX,-D2+OY+1.8,D2+OY,0,EAVE)
    s.walls(OX-3.2,OX+3.2,-D2+OY-1.2,D2+OY,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2+OY+1.8,D2+OY,EAVE,TOTAL,axis='u',over=0.3)
    s.roof_gable(OX-3.2,OX+3.2,-D2+OY-1.2,D2+OY,EAVE,TOTAL-0.3,axis='v',over=0.3)
    # stage 5: signature circular tower pushed to front corner, taller cone above roofs
    s.cyl(OX-6.2,-D2+OY-0.4,1.55,0,5.0)  # 9ft-diameter tower parlor, approx
    s.cone(OX-6.2,-D2+OY-0.4,2.1,5.0,7.9,seg=16)
    s.win(((OX-7.75,-D2+OY-0.4),(OX-4.65,-D2+OY-0.4)),0.5,0.9,1.1,2.9)  # tower window, tangent wall
    # Stage 2: openings/features on modelled walls
    WF=((OX-3.2,-D2+OY-1.2),(OX+3.2,-D2+OY-1.2))
    s.win(WF,0.5,1.15,0.2,2.6,'door'); s.win(WF,0.18,0.95,1.0,2.7); s.win(WF,0.82,0.95,1.0,2.7)
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,0.95,1.0,2.7)
    for seg in (((OX-3.2,-D2+OY+1.8),(-W2+OX,-D2+OY+1.8)),((W2+OX,-D2+OY+1.8),(OX+3.2,-D2+OY+1.8))):
        for t in (0.3,0.7): s.win(seg,t,0.95,1.0,2.7)  # modelled front walls only
    s.win(Lf,0.5,0.95,1.0,2.7); s.win(Rt,0.5,0.95,1.0,2.7)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # semicircular tower porch approximated by attached deck arc of columns + shed ring segments
    import math as _m
    for a_deg in (185,220,255,290,325,355):
        a=_m.radians(a_deg); s.column(OX-6.2+3.15*_m.cos(a),-D2+OY-0.4+3.15*_m.sin(a),0.25,2.9,0.1)
        s.box(OX-6.2+3.15*_m.cos(a)-0.16,OX-6.2+3.15*_m.cos(a)+0.16,-D2+OY-0.4+3.15*_m.sin(a)-0.16,-D2+OY-0.4+3.15*_m.sin(a)+0.16,2.55,2.9,mat='trim')  # bracket blocks
    s.cyl(OX-6.2,-D2+OY-0.4,3.45,0,0.25,mat='trim',seg=20)  # semicircular porch deck (8ft skirt approx)
    s.cone(OX-6.2,-D2+OY-0.4,3.65,2.9,3.65,seg=20)
    s.box(OX-3.4,OX+3.4,-D2+OY-3.0,-D2+OY-1.2,0,0.25,mat='trim')
    for u in (-3.1,3.1): s.column(OX+u,-D2+OY-2.75,0.25,2.9,0.11)
    s.roof_shed_v(OX-3.5,OX+3.5,-D2+OY-3.1,-D2+OY-1.2,2.9,3.4,over=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
