#!/usr/bin/env python3
"""Brooks, Paul, House (87002559), 1033 Fifth Ave., Safford.
Evidence: 1926 Tudor Revival brick, 45x20ft, steep hip/gable cross roof wood shingle, projecting eaves exposed rafters, 6/6 windows groups of two/four, recessed corner porch, shed dormers; form+photo viewed (Text not digitized).
MATCH: chosen GERS 33bfd78f-961a-461d-9f79-42092e51bd64 score 46.6 dist 11.0m area 209.7m2 name 'Paul Brooks House'. Score>=34 with margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=24.1m at 89.8deg, v=9.7m, front +u short end (street side inferred).
Stage-5 fix: shrunk to 45x20 ft; steep cross-gabled roof (perpendicular cross axis, closed valley), grouped 6/6 windows, recessed corner porch attached, shed dormers, prominent chimney. Modelled block 13.7x6.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002559"; NAME='Brooks, Paul, House'; GERS="33bfd78f-961a-461d-9f79-42092e51bd64"
ANG=89.8; EAVE=3.8; TOTAL=7.4; W=13.72; D=6.10  # modelled dims (stage-5), footprint bbox 24.1x9.7 m
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71230582,32.82788670)
FOOTPRINTS=[{'gersId': '33bfd78f-961a-461d-9f79-42092e51bd64', 'version': 2, 'outline': [[-109.7122723, 32.8279637], [-109.7123443, 32.827964], [-109.7123444, 32.8279455], [-109.7123525, 32.8279455], [-109.7123533, 32.8277989], [-109.712326, 32.8277988], [-109.7123263, 32.8277465], [-109.7122506, 32.8277462], [-109.7122496, 32.8279404], [-109.7122724, 32.8279405], [-109.7122723, 32.8279637]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000030968ede956d5bc038e3eab6fa6940407dff8b0c976d5bc0f7216fb9fa694040485ff70c976d5bc068af3e1efa69404053aef02e976d5bc068af3e1efa694040a7ac4b32976d5bc017957950f5694040cb85cabf966d5bc082d5a24ff56940402aa50cc1966d5bc07270e998f36940409c638a83956d5bc0b3316596f3694040b4a5587f956d5bc0c28476f3f9694040fbf5f9de956d5bc056444df4f969404030968ede956d5bc038e3eab6fa694040",-109.71230582,32.82788670)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-3.49; CV=-0.42  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U1,V0),(U1,V1)); Bk=((U0,V1),(U0,V0)); Lf=((U0,V0),(U1,V0)); Rt=((U1,V1),(U0,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(Lf,0.175,0.82,0.9,2.7)
    s.win(Lf,0.265,0.82,0.9,2.7)
    s.win(Lf,0.475,0.82,0.9,2.7)
    s.win(Lf,0.565,0.82,0.9,2.7)
    s.win(Lf,0.775,0.82,0.9,2.7)
    s.win(Lf,0.865,0.82,0.9,2.7)
    s.win(Rt,0.175,0.82,0.9,2.7)
    s.win(Rt,0.265,0.82,0.9,2.7)
    s.win(Rt,0.475,0.82,0.9,2.7)
    s.win(Rt,0.565,0.82,0.9,2.7)
    s.win(Rt,0.775,0.82,0.9,2.7)
    s.win(Rt,0.865,0.82,0.9,2.7)
    s.win(Bk,0.300,0.9,0.9,2.7)
    s.win(Bk,0.700,0.9,0.9,2.7)
    s.win(F,0.5,1.15,0.1,2.3,'door')
    s.roof_gable(U1-4.6,U1,V0,V1,EAVE,6.9,axis='v',over=0.35)  # steep cross gable at front end, perpendicular to main ridge
    s.box(U1,U1+1.7,V1-2.6,V1,0,0.18,mat='trim')  # recessed corner porch deck
    s.roof_hip(U1-0.05,U1+1.7,V1-2.6,V1,2.78,3.4,1.0,over=0.2)  # corner porch roof attached to modelled walls
    s.column(U1+1.45,V1-0.3,0.18,2.8,0.12); s.column(U1+1.45,V1-2.3,0.18,2.8,0.12)
    s.steps(((U1+1.7,V1-2.6),(U1+1.7,V1)),0.5,w=1.7,top=0.3,n=2)
    s.walls(CU+-3.2-1.35,CU+-3.2+1.35,V1-1.65,V1-0.12,4.05,5.25,sides='EWN')  # shed dormer
    s.roof_shed_v(CU+-3.2-1.35,CU+-3.2+1.35,V1-1.65,V1-0.12,5.55,5.25,over=0.16)
    s.win(((CU+-3.2-1.35,V1-0.12),(CU+-3.2+1.35,V1-0.12)),0.5,1.7,4.3,5.1)
    s.walls(CU+1.8-1.35,CU+1.8+1.35,V1-1.65,V1-0.12,4.05,5.25,sides='EWN')  # shed dormer
    s.roof_shed_v(CU+1.8-1.35,CU+1.8+1.35,V1-1.65,V1-0.12,5.55,5.25,over=0.16)
    s.win(((CU+1.8-1.35,V1-0.12),(CU+1.8+1.35,V1-0.12)),0.5,1.7,4.3,5.1)
    s.chimney(CU+2.6,CV,5.6,8.15,0.82)  # prominent brick chimney in photo
    s.brackets(Rt,EAVE-0.08,n=9)  # exposed rafters
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
