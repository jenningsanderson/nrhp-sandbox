#!/usr/bin/env python3
"""Power's Cabin (75000348), NW of Willcox in Coronado National Forest, Willcox.
Evidence: One-room log cabin, Arizona cypress poles 6-10in, shake roof, stone/masonry chimney, small shed on one end; text+photos viewed.
MATCH: chosen GERS 98747bba-d7b5-4b8f-814a-190fc97ffe32 score 24.0 dist 40.1m area 30.8m2 name 'Powers Cabin'. only candidate, name-sim 0.96, 40m from point; identity_held (score<34, name convergence)
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=5.9m at -8.2deg, v=5.7m, front +v long side (street side inferred).
Stage-5 fix: smaller stone chimney at end wall, sparse one-room openings, shed end attached; no dormer/vent. Modelled block 5.9x5.7 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="75000348"; NAME="Power's Cabin"; GERS="98747bba-d7b5-4b8f-814a-190fc97ffe32"
ANG=-8.2; EAVE=2.4; TOTAL=3.6; W=5.90; D=5.70  # modelled dims (stage-5), footprint bbox 5.9x5.7 m  # modelled dims (stage-5), footprint bbox 5.9x5.7 m
WALL=[0.45, 0.33, 0.22, 1]; ROOF=[0.5, 0.42, 0.33, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="log"
ANCHOR=(-110.34539488,32.59389900)
FOOTPRINTS=[{'gersId': '98747bba-d7b5-4b8f-814a-190fc97ffe32', 'version': 1, 'outline': [[-110.3453756, 32.5938758], [-110.3453647, 32.5939244], [-110.3454238, 32.5939338], [-110.3454347, 32.5938852], [-110.3453756, 32.5938758]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000087b542a21a965bc06371491f044c404058ec8a741a965bc0f125f9b6054c4040a5106d6c1b965bc0987ed305064c4040d4d9249a1b965bc00aca236e044c404087b542a21a965bc06371491f044c4040",-110.34539488,32.59389900)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-0.54; CV=0.57  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(F,0.750,1.0,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(F,0.350,1.15,0.1,2.3,'door')
    s.steps(F,0.35,w=1.9,top=0.32,n=2)
    s.box(U1,U1+1.35,CV-1.7,CV+1.7,0,1.75,mat='wall')  # small shed on one end, attached
    s.roof_shed_u(U1,U1+1.35,CV-1.7,CV+1.7,2.15,1.8,over=0.12)
    s.chimney(U1+0.12,CV,0,3.9,0.5,mat='trim')  # stone/masonry chimney, reduced
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.4m/total 3.6m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
