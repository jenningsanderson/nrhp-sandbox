#!/usr/bin/env python3
"""Grant County Courthouse (85001945), 10 2nd St NE, Elbow Lake.
Evidence: NPS nomination Section 7 + Photos PDF viewed (front + historic).
1905 Beaux Arts/Renaissance, 97ft wide x 75ft deep x 102ft high, Port Wing
brownstone smooth + rockfaced coursed ashlar, granite boulder foundation,
2.5 stories, five bays, hipped slate roof, two-story central tower/cupola:
open lookout with Tuscan columns/urn balusters, enclosed bullseye level
(clock faces never installed), ribbed Spanish-copper dome, lantern+finial.
Projecting central bay: rounded arch entry, paired polished granite Tuscan
columns, third-story recessed porch, urn balusters, parapet with four stone
globes, pedimented dormer with semicircular window. End bays project,
elliptically arched windows; side/rear central bays pedimented; modillion
cornice; windows alone/in pairs with transoms.
MATCH: point-in-footprint + exact name, score 115.0, 685.5m2, outline
30.5x26.9m incl. projecting bays vs documented 29.6x22.9m main block.
Frame: u east, v north, front (south, to 2nd St) at -v; W=29.6 D=22.9.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001945"; NAME="Grant County Courthouse"; GERS="e145d986-fb75-4e40-a65d-83a0a85666a9"
ANG=0.0; EAVE=13.0; TOTAL=31.1; W=29.6; D=22.9; CU=0.0; CV=-1.1
WALL=[0.46, 0.33, 0.25, 1]; ROOF=[0.36, 0.39, 0.43, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-95.97677061, 45.99488981)
FOOTPRINTS=[
 {'gersId': 'e145d986-fb75-4e40-a65d-83a0a85666a9', 'version': 2, 'outline': [[-95.9769503, 45.9948942], [-95.9769693, 45.9948941], [-95.9769682, 45.9948195], [-95.9769493, 45.9948196], [-95.9769484, 45.9947581], [-95.9765869, 45.9947606], [-95.9765878, 45.9948221], [-95.9765753, 45.9948222], [-95.9765763, 45.9948968], [-95.9765888, 45.9948967], [-95.9765898, 45.9949641], [-95.9767237, 45.9949632], [-95.9767242, 45.9950012], [-95.9768203, 45.9950005], [-95.9768198, 45.9949625], [-95.9769513, 45.9949616], [-95.9769503, 45.9948942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000050148d5a86fe57c073fd71b158ff46408b2c3eaa86fe57c0df3d9bb058ff4640d90ea1a586fe57c027f6d03e56ff464068565b5686fe57c0bcb5a73f56ff46404af8945286fe57c02e77c13b54ff4640ee4c576680fe57c0b72cba5054ff46400cab1d6a80fe57c0456ba05456ff464035e5af3580fe57c0da2a775556ff46401ea3e13980fe57c0917241c758ff4640f4684f6e80fe57c0fcb26ac658ff4640dc26817280fe57c0d718cffb5aff4640992e1fa482fe57c09c5c42f45aff46408e0d38a682fe57c089bd06335cff464069a44a3984fe57c07880272d5cff464075c5313784fe57c08a1f63ee5aff464038d2be5e86fe57c04f63d6e65aff464050148d5a86fe57c073fd71b158ff4640",-95.97677061,45.99488981)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # model centre offset from anchor (merged footprints)
W2=W/2; D2=D/2
# segments about model centre; F=+v face, Bk=-v, Lf=-u, Rt=+u
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.walls(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,0,1.1,mat='accent')  # granite foundation
    s.roof_hip(-W2,W2,-D2,D2,EAVE,16.8,inset=7.5,over=0.5)
    s.box(-3.4,3.4,-D2-1.1,-D2+0.3,0,12.2,mat='wall')  # projecting central bay, south front
    for u in (-W2+2.6,W2-2.6):
        s.box(u-2.6,u+2.6,-D2-0.55,-D2+0.3,0,EAVE,mat='wall')  # projecting end bays
    s.box(-W2-0.55,-W2+0.3,-3.2,3.2,0,EAVE,mat='wall')  # side central bays
    s.box(W2-0.3,W2+0.55,-3.2,3.2,0,EAVE,mat='wall')
    s.walls(-3.3,3.3,-3.3,3.3,15.6,20.6)  # tower lookout level walls (openings stage 2)
    s.walls(-3.0,3.0,-3.0,3.0,20.6,24.2)  # enclosed bullseye level
    s.pyramid(0,0,3.5,3.5,24.2,28.3,mat='roof')  # ribbed dome approx
    s.cyl(0,0,0.95,28.3,30.0,mat='trim',seg=8)  # lantern
    s.cone(0,0,1.15,30.0,TOTAL,mat='roof',seg=8)  # lantern cap + finial
    # Stage 2: openings/features
    # south front (Bk seg runs +u at -v): five bays, end bays arched
    for t in (0.09,0.91):
        s.win(Bk,t,1.7,4.6,8.6,'arch'); s.win(Bk,t,1.5,1.5,3.9); s.win(Bk,t,1.5,9.4,12.0)
    for t in (0.27,0.35,0.65,0.73):
        s.win(Bk,t,1.15,4.6,8.4); s.win(Bk,t,1.1,1.5,3.9); s.win(Bk,t,1.1,9.4,12.0)
    s.win(((-1.9,-D2-1.1),(1.9,-D2-1.1)),0.5,3.1,0.2,5.6,'arch')  # great rounded arch entry
    for u in (-1.7,0,1.7):
        s.win(((u-0.65,-D2-1.1),(u+0.65,-D2-1.1)),0.5,1.15,9.2,11.9)  # porch-level windows
    for seg in (Lf,Rt):
        for t in (0.16,0.38,0.62,0.84):
            s.win(seg,t,1.2,4.6,8.4); s.win(seg,t,1.1,1.5,3.9); s.win(seg,t,1.1,9.4,12.0)
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(F,t,1.25,4.6,8.4); s.win(F,t,1.1,9.4,12.0)
    # tower: open lookout arches + bullseye windows, all four faces
    for seg in (((-3.3,-3.3),(3.3,-3.3)),((3.3,3.3),(-3.3,3.3)),((-3.3,3.3),(-3.3,-3.3)),((3.3,-3.3),(3.3,3.3))):
        s.win(seg,0.5,3.4,16.6,20.2,'arch')
    for seg in (((-3.0,-3.0),(3.0,-3.0)),((3.0,3.0),(-3.0,3.0)),((-3.0,3.0),(-3.0,-3.0)),((3.0,-3.0),(3.0,3.0))):
        s.win(seg,0.5,1.5,21.3,23.3,'disc')  # bullseye (no clock faces)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,12.45,13.0,mat='trim',off=0.16)  # modillion cornice
    s.band(-W2,W2,-D2,D2,4.25,4.55,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,D2,8.85,9.15,mat='trim',off=0.08)
    for u in (-2.55,2.55):
        s.column(u,-D2-1.35,0.2,5.8,0.34)  # paired granite Tuscan columns (one shown each side)
        s.column(u*0.82,-D2-1.35,8.9,12.1,0.26)  # porch columns
    s.rail(((-3.2,-D2-1.25),(3.2,-D2-1.25)),8.75,9.55,n=13)  # urn balustrade approx
    for u in (-3.2,-1.1,1.1,3.2):
        s.cone(u,-D2-1.25,0.34,12.2,12.95,mat='trim',seg=8)  # stone globes on parapet
    s.box(-3.6,3.6,-D2-1.3,-D2-0.9,12.05,12.45,mat='trim')  # porch cornice/parapet
    s.dormer(0,-D2+2.6,'S',13.6,w=4.6,h=2.6,depth=2.8)  # pedimented dormer, semicircular window approx
    for u in (-W2+0.28,W2-0.28):
        s.pyramid(u,0,0.5,3.6,EAVE,14.9,mat='trim')  # side-bay pediments approx
    s.steps(((-1.9,-D2-1.1),(1.9,-D2-1.1)),0.5,w=3.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Documented total 102ft=31.1m; eave 13.0m, roof top ~16.8m, tower levels from photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
