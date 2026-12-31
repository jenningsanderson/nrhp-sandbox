#!/usr/bin/env python3
"""Graham County Courthouse (82002077), 800 Main St., Safford.
Evidence: 1916 Neo-Classical, 2-story on raised basement (main floor 7ft above grade), 83x62ft, El Paso pressed red brick, flat roof, central pedimented portico Doric columns in antis flanked brick piers, stone steps, paired 1/1 windows in recessed spandrel panels, 5-bay sides, white galvanized cornice, stepped parapet; text Section 7 + photos 1-3 viewed.
MATCH: chosen GERS 5fbc1a4c-0c22-4e74-9905-75339cb8b0e1 score 63.6 dist 1.4m area 852.6m2 name 'Graham County Courthouse'. Score>=34 with margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=44.7m at -10.4deg, v=34.5m, front +u short end (street side inferred).
Stage-5 fix: modelled at documented 83x62 ft (was 44.7x34.5 m bbox); pedimented Doric portico, paired windows, 5-bay sides, raised basement, stepped parapet, north wing. Modelled block 25.3x18.9 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="82002077"; NAME='Graham County Courthouse'; GERS="5fbc1a4c-0c22-4e74-9905-75339cb8b0e1"
ANG=-10.4; EAVE=10.5; TOTAL=11.4; W=25.30; D=18.90  # modelled dims (stage-5), footprint bbox 44.7x34.5 m
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.45, 0.45, 0.47, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.71656760,32.83329442)
FOOTPRINTS=[{'gersId': '5fbc1a4c-0c22-4e74-9905-75339cb8b0e1', 'version': 2, 'outline': [[-109.7166216, 32.8333975], [-109.7167178, 32.8333972], [-109.7167175, 32.8333488], [-109.7168296, 32.8333484], [-109.7168293, 32.8332809], [-109.7167694, 32.8332811], [-109.716769, 32.8331997], [-109.7167166, 32.8331998], [-109.7167164, 32.8331516], [-109.7164952, 32.8331523], [-109.7164954, 32.8332018], [-109.7164798, 32.8332018], [-109.7164799, 32.8332094], [-109.7164712, 32.8332094], [-109.7164712, 32.8332272], [-109.7164643, 32.8332273], [-109.7163955, 32.8332274], [-109.7163696, 32.8332275], [-109.71637, 32.8333271], [-109.7164035, 32.833327], [-109.7164722, 32.8333268], [-109.7164723, 32.8333447], [-109.7164959, 32.8333447], [-109.7164961, 32.8333985], [-109.7165649, 32.8333983], [-109.7165651, 32.8334452], [-109.7166218, 32.833445], [-109.7166216, 32.8333975]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c000000dce6d720dd6d5bc0b988efc4ac6a404082dd55b4de6d5bc0fb496bc2ac6a404023be13b3de6d5bc09714692cab6a404081334289e06d5bc043160e29ab6a404022140088e06d5bc0d3f0d2f2a86a404082f1c28cdf6d5bc0fd6f80f4a86a40405872158bdf6d5bc0bd44ab49a66a404005604dafde6d5bc05204824aa66a404070a076aede6d5bc0174e2db6a46a40406cefae0edb6d5bc0298b0cbca46a404001af850fdb6d5bc0f2fb485ba66a4040a84f17ceda6d5bc0f2fb485ba66a404072af82ceda6d5bc022dc099ba66a4040a82105aada6d5bc022dc099ba66a4040a82105aada6d5bc09f115b30a76a40401950148dda6d5bc033d13131a76a40401ae0826cd96d5bc0c8900832a76a40404ff6e0ffd86d5bc05d50df32a76a404079758e01d96d5bc06daf6076aa6a40405bcf108ed96d5bc0d8ef8975aa6a404090df36aeda6d5bc0af70dc73aa6a40405b3fa2aeda6d5bc0c065040aab6a4040f58d9e11db6d5bc0c065040aab6a40408a4d7512db6d5bc08a0453cdac6a404089bd0633dc6d5bc06085a5cbac6a40401e7ddd33dc6d5bc00c811255ae6a404071a6ae21dd6d5bc0e2016553ae6a4040dce6d720dd6d5bc0b988efc4ac6a4040",-109.71656760,32.83329442)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-2.81; CV=-0.80  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U1,V0),(U1,V1)); Bk=((U0,V1),(U0,V0)); Lf=((U0,V0),(U1,V0)); Rt=((U1,V1),(U0,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(U0-0.35,U1+0.35,V0-0.35,V1+0.35,0,2.1,mat='trim')  # raised basement podium, main floor 7 ft above grade
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.12,U1+0.12,V0-0.12,V1+0.12,EAVE,EAVE+0.32,mat='roof')  # flat roof cap, not a slab storey
    s.band(U0,U1,V0,V1,EAVE+0.32,TOTAL,mat='trim',off=0.1)  # parapet
    s.band(U0,U1,V0,V1,9.55,10.05,mat='trim',off=0.16)  # white galvanized cornice
    s.band(U0+0.55,U1-0.55,V0+0.55,V1-0.55,EAVE+0.32,TOTAL-0.18,mat='trim',off=0.08)  # stepped parapet, inset second step
    s.win(F,0.125,0.85,2.95,5.65)
    s.win(F,0.125,0.85,6.65,9.35)
    s.win(F,0.195,0.85,2.95,5.65)
    s.win(F,0.195,0.85,6.65,9.35)
    s.win(F,0.805,0.85,2.95,5.65)
    s.win(F,0.805,0.85,6.65,9.35)
    s.win(F,0.875,0.85,2.95,5.65)
    s.win(F,0.875,0.85,6.65,9.35)
    s.win(F,0.500,0.95,6.65,9.35)
    s.win(Lf,0.078,0.85,2.95,5.65)
    s.win(Lf,0.078,0.85,6.65,9.35)
    s.win(Lf,0.122,0.85,2.95,5.65)
    s.win(Lf,0.122,0.85,6.65,9.35)
    s.win(Lf,0.278,0.85,2.95,5.65)
    s.win(Lf,0.278,0.85,6.65,9.35)
    s.win(Lf,0.322,0.85,2.95,5.65)
    s.win(Lf,0.322,0.85,6.65,9.35)
    s.win(Lf,0.478,0.85,2.95,5.65)
    s.win(Lf,0.478,0.85,6.65,9.35)
    s.win(Lf,0.522,0.85,2.95,5.65)
    s.win(Lf,0.522,0.85,6.65,9.35)
    s.win(Lf,0.678,0.85,2.95,5.65)
    s.win(Lf,0.678,0.85,6.65,9.35)
    s.win(Lf,0.722,0.85,2.95,5.65)
    s.win(Lf,0.722,0.85,6.65,9.35)
    s.win(Lf,0.878,0.85,2.95,5.65)
    s.win(Lf,0.878,0.85,6.65,9.35)
    s.win(Lf,0.922,0.85,2.95,5.65)
    s.win(Lf,0.922,0.85,6.65,9.35)
    s.win(Rt,0.078,0.85,2.95,5.65)
    s.win(Rt,0.078,0.85,6.65,9.35)
    s.win(Rt,0.122,0.85,2.95,5.65)
    s.win(Rt,0.122,0.85,6.65,9.35)
    s.win(Rt,0.278,0.85,2.95,5.65)
    s.win(Rt,0.278,0.85,6.65,9.35)
    s.win(Rt,0.322,0.85,2.95,5.65)
    s.win(Rt,0.322,0.85,6.65,9.35)
    s.win(Rt,0.478,0.85,2.95,5.65)
    s.win(Rt,0.478,0.85,6.65,9.35)
    s.win(Rt,0.522,0.85,2.95,5.65)
    s.win(Rt,0.522,0.85,6.65,9.35)
    s.win(Rt,0.678,0.85,2.95,5.65)
    s.win(Rt,0.678,0.85,6.65,9.35)
    s.win(Rt,0.722,0.85,2.95,5.65)
    s.win(Rt,0.722,0.85,6.65,9.35)
    s.win(Rt,0.878,0.85,2.95,5.65)
    s.win(Rt,0.878,0.85,6.65,9.35)
    s.win(Rt,0.922,0.85,2.95,5.65)
    s.win(Rt,0.922,0.85,6.65,9.35)
    s.win(Bk,0.200,0.95,2.95,5.65)
    s.win(Bk,0.200,0.95,6.65,9.35)
    s.win(Bk,0.400,0.95,2.95,5.65)
    s.win(Bk,0.400,0.95,6.65,9.35)
    s.win(Bk,0.600,0.95,2.95,5.65)
    s.win(Bk,0.600,0.95,6.65,9.35)
    s.win(Bk,0.800,0.95,2.95,5.65)
    s.win(Bk,0.800,0.95,6.65,9.35)
    s.win(F,0.5,1.9,2.1,4.9,'door')  # main entry at raised main floor
    s.box(U1,U1+2.7,CV-3.6,CV+3.6,2.1,2.35,mat='trim')  # portico platform
    s.roof_gable(U1-0.1,U1+2.9,CV-3.9,CV+3.9,9.55,11.05,axis='u',over=0.22)  # pedimented portico, gable triangle on front plane
    s.box(U1+2.35,U1+2.75,CV-3.9,CV+3.9,9.05,9.6,mat='trim')  # portico entablature
    s.column(U1+2.45,-3.50,2.35,9.1,0.34)  # Doric portico column
    s.column(U1+2.45,-1.70,2.35,9.1,0.34)  # Doric portico column
    s.column(U1+2.45,0.10,2.35,9.1,0.34)  # Doric portico column
    s.column(U1+2.45,1.90,2.35,9.1,0.34)  # Doric portico column
    s.box(U1+2.05,U1+2.85,CV-4.15,CV-3.45,2.35,9.1,mat='wall'); s.box(U1+2.05,U1+2.85,CV+3.45,CV+4.15,2.35,9.1,mat='wall')  # flanking brick piers
    s.steps(F,0.5,w=5.2,top=2.1,n=6)  # stone steps
    s.box(CU-7.5,CU+7.5,V1,V1+5.2,0,4.4,mat='wall')  # one-storey 17x49 ft north wing
    s.box(CU-7.65,CU+7.65,V1,V1+5.35,4.4,4.85,mat='roof')
    s.win(((CU-7.5,V1+5.2),(CU+7.5,V1+5.2)),0.18,0.95,1.15,3.55)
    s.win(((CU-7.5,V1+5.2),(CU+7.5,V1+5.2)),0.38,0.95,1.15,3.55)
    s.win(((CU-7.5,V1+5.2),(CU+7.5,V1+5.2)),0.62,0.95,1.15,3.55)
    s.win(((CU-7.5,V1+5.2),(CU+7.5,V1+5.2)),0.82,0.95,1.15,3.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 12.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
