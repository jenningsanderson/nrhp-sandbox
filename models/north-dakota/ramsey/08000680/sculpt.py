#!/usr/bin/env python3
"""Methodist Episcopal Church (08000680), 601 5th St. NE., Devils Lake.
Evidence read/viewed 2026-12-30: Methodist Episcopal Church 1915 Classical Revival/Romanesque, 43ft wide x 68ft deep, projecting bays all four sides with terra-cotta pilasters simplified Roman Doric supporting gable pediments, hip roof flat center shallow pitch, front entry south, 1959 north and 2005 east additions excluded. Photos placeholder; figures in Text PDF. Section 7 read.
Match: assumptive: nearest footprint 7.2m score 32.8, 43x68ft church in outline; additions excluded; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='08000680'; NAME='Methodist Episcopal Church'; GERS='24516ce5-d853-49e2-a831-ceaf6e991467'
ANG=5.3; EAVE=7.8; TOTAL=10.6
WALL=[0.62, 0.38, 0.3, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-98.85697805,48.1154212625)
FOOTPRINTS=[
 {"gersId": '24516ce5-d853-49e2-a831-ceaf6e991467', "version": 2, "outline": [[-98.8568724, 48.1153339], [-98.8568701, 48.1155223], [-98.8570354, 48.1155232], [-98.8570364, 48.1154435], [-98.8570149, 48.1154434], [-98.8570156, 48.1153847], [-98.8569895, 48.1153846], [-98.8569901, 48.1153345], [-98.8568724, 48.1153339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000015b655ffd6b658c0614fe042c30e4840e51ab0f5d6b658c0b73a4a6fc90e4840eaa001abd9b658c0f2f6d676c90e4840d25e33afd9b658c0948444dac60e4840d2eb0555d9b658c0ffc46dd9c60e48405b8af557d9b658c0b97a04edc40e4840fce07cead8b658c024bb2decc40e4840bb1f01edd8b658c0decce847c30e484015b655ffd6b658c0614fe042c30e4840',-98.85697805,48.1154212625)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.1),X(0.9),Y(0.06),Y(0.94),0,7.8)
    s.roof_hip(X(0.1),X(0.9),Y(0.06),Y(0.94),7.8,10.6,3.2)

def identity(s):
    s.win(((X(0.1),Y(0.06)),(X(0.9),Y(0.06))),0.167,1.15,1.8,5.6,"arch")
    s.win(((X(0.1),Y(0.06)),(X(0.9),Y(0.06))),0.833,1.15,1.8,5.6,"arch")
    s.win(((X(0.9),Y(0.06)),(X(0.9),Y(0.94))),0.125,1.15,1.8,5.6,"arch")
    s.win(((X(0.1),Y(0.94)),(X(0.1),Y(0.06))),0.125,1.15,1.8,5.6,"arch")
    s.win(((X(0.9),Y(0.06)),(X(0.9),Y(0.94))),0.375,1.15,1.8,5.6,"arch")
    s.win(((X(0.1),Y(0.94)),(X(0.1),Y(0.06))),0.375,1.15,1.8,5.6,"arch")
    s.win(((X(0.9),Y(0.06)),(X(0.9),Y(0.94))),0.625,1.15,1.8,5.6,"arch")
    s.win(((X(0.1),Y(0.94)),(X(0.1),Y(0.06))),0.625,1.15,1.8,5.6,"arch")
    s.win(((X(0.9),Y(0.06)),(X(0.9),Y(0.94))),0.875,1.15,1.8,5.6,"arch")
    s.win(((X(0.1),Y(0.94)),(X(0.1),Y(0.06))),0.875,1.15,1.8,5.6,"arch")
    s.win(((X(0.1),Y(0.06)),(X(0.9),Y(0.06))),0.5,1.7,0.15,3.4,"door")

def finish(s):
    s.roof_gable(X(0.3),X(0.7),Y(0.06)-0.25,Y(0.06)+1.6,7.8,9.5,axis="v",over=0.15)
    s.box(X(0.100)-0.28,X(0.100)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,7.3999999999999995,mat="trim")
    s.box(X(0.367)-0.28,X(0.367)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,7.3999999999999995,mat="trim")
    s.box(X(0.633)-0.28,X(0.633)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,7.3999999999999995,mat="trim")
    s.box(X(0.900)-0.28,X(0.900)+0.28,Y(0.06)-0.16,Y(0.06)+0.05,0.4,7.3999999999999995,mat="trim")
    s.steps(((X(0.1),Y(0.06)),(X(0.9),Y(0.06))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# projecting bays + Doric pilasters + pediments on all four sides
    s.walls(X(0.32),X(0.68),Y(0.94),Y(1.0),0,7.8)
    s.roof_gable(X(0.32),X(0.68),Y(0.94)-1.2,Y(1.0)+0.2,7.8,9.4,axis="v",over=0.15)
    s.walls(X(0.9),X(0.97),Y(0.32),Y(0.68),0,7.8)
    s.roof_gable(X(0.9)-1.2,X(0.97)+0.2,Y(0.32),Y(0.68),7.8,9.4,axis="u",over=0.15)
    s.walls(X(0.03),X(0.1),Y(0.32),Y(0.68),0,7.8)
    s.roof_gable(X(0.03)-0.2,X(0.1)+1.2,Y(0.32),Y(0.68),7.8,9.4,axis="u",over=0.15)
    s.walls(X(0.32),X(0.68),Y(0.0),Y(0.06),0,7.8)
    for f in (0.35,0.65):
        s.box(X(f)-0.26,X(f)+0.26,Y(0.0)-0.20,Y(0.0)+0.02,0.4,7.5,mat="trim")
        s.box(X(f)-0.26,X(f)+0.26,Y(1.0)-0.02,Y(1.0)+0.20,0.4,7.5,mat="trim")
        s.box(X(0.97)-0.02,X(0.97)+0.20,Y(f)-0.26,Y(f)+0.26,0.4,7.5,mat="trim")
        s.box(X(0.03)-0.20,X(0.03)+0.02,Y(f)-0.26,Y(f)+0.26,0.4,7.5,mat="trim")
    s.band(X(0.1),X(0.9),Y(0.06),Y(0.94),7.35,7.82,mat="trim",off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, total 10.6m from Section 7/photo proportions; Overture height 3.810507297515869.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
