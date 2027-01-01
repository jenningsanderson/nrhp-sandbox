#!/usr/bin/env python3
"""Troy Academy, Troy (76000758). Bespoke sculpt from NPS nomination
Text/Photos (see README evidence); no generator, no photo textures.
Index GERS eac9654a assumptive nearest 13.5 m, score 26.5; outline 14.9x13.7 m / 178.8 m2 vs documented 12.8x7.9 m / ~101 m2: too-big, evidently merged with adjacent school/gymnasium mass to north-east. Modelled 12.8x7.9 m academy portion in southern part of outline; anchor full-ring vertex-mean, unverified.
u east, v north (m from anchor). Anchor = primary footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself (stage-5 candidate, HELD pending re-judge)."""
FOOTPRINTS=[
 {'gersId': 'eac9654a-6b49-4753-98a9-fc60ea9c6437', 'version': 4, 'outline': [[-92.200943, 40.74657], [-92.200766, 40.74657], [-92.200766, 40.746694], [-92.200873, 40.746694], [-92.200873, 40.746653], [-92.200943, 40.746653], [-92.200943, 40.74657]]},
]
import sys
from pathlib import Path
REF="76000758"; NAME='Troy Academy'; GERS="eac9654a-6b49-4753-98a9-fc60ea9c6437"
ANG=0; EAVE=6.4; TOTAL=9.2
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-92.20086067, 40.74663900)
WKB="010300000001000000070000000c570740dc0c57c05d16139b8f5f44408509a359d90c57c05d16139b8f5f44408509a359d90c57c0490f43ab935f444090696d1adb0c57c0490f43ab935f444090696d1adb0c57c0eb3a5453925f44400c570740dc0c57c0eb3a5453925f44400c570740dc0c57c05d16139b8f5f4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s
def massing(s):
    s.walls(-6.9,5.9,-7.6,0.3,0,EAVE)  # documented 12.8 x 7.9 m academy in southern outline
    s.roof_gable(-6.9,5.9,-7.6,0.3,EAVE,TOTAL,axis="u",over=0.45)

def openings(s):
    S=((5.9,-7.6),(-6.9,-7.6)); N=((-6.9,0.3),(5.9,0.3)); E=((5.9,-7.6),(5.9,0.3)); W=((-6.9,0.3),(-6.9,-7.6))
    for u in (-4.6,-0.5,3.6):  # 3 bays long
        t=(5.9-u)/12.8
        if u==-4.6: s.win(S,t,1.05,1.05,3.0,mat="trim")  # covered/boarded window (photo, stage 5)
        else: s.win(S,t,1.05,1.05,3.0)
        s.win(S,t,1.05,3.95,5.9)
        t2=(u+6.9)/12.8; s.win(N,t2,1.05,1.05,3.0); s.win(N,t2,1.05,3.95,5.9)
    s.win(S,(5.9-1.6)/12.8,1.1,0.35,2.75,"door"); s.steps(S,(5.9-1.6)/12.8,w=1.9,top=0.35,n=2)  # added doorway (photo)
    for v in (-5.6,-1.7):  # 2 bays wide, gable ends
        s.win(E,(v+7.6)/7.9,1.0,1.05,3.0); s.win(E,(v+7.6)/7.9,1.0,3.95,5.9)
        s.win(W,(0.3-v)/7.9,1.0,1.05,3.0); s.win(W,(0.3-v)/7.9,1.0,3.95,5.9)
    # stage 5: attic gable windows removed (not in photo)

def refinement(s):
    s.band(-6.9,5.9,-7.6,0.3,0,0.55,mat="trim",off=0.09)  # stone foundation, cement-faced
    s.band(-6.9,5.9,-7.6,0.3,EAVE-0.28,EAVE,off=0.1)
    for u in (-5.6,4.6): s.chimney(u,-3.65,8.2,10.0,w=0.8)  # two inside end brick chimneys
    # decorative imbrication: stacked shingle courses narrowing up both gable ends (stage 5)
    for uu in (5.9,-6.9):
        u0,u1=(uu,uu+0.08) if uu>0 else (uu-0.08,uu)
        for i in range(6):
            h=6.62+i*0.40; half=3.35-i*0.55
            s.box(u0,u1,-3.65-half,-3.65+half,h,h+0.24,"trim" if i%2 else "roof")
    for h in (1.35,1.85,2.35,2.8):  # boards over covered south window
        s.box(-5.25,-3.95,-7.78,-7.62,h,h+0.16,"roof")
    for u,v in ((-6.9,-7.6),(5.9,-7.6),(-6.9,0.3),(5.9,0.3)):  # corner boards
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.55,EAVE,"trim")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-storey clapboard 12.8x7.9m portion of merged footprint, gable roof, 2 end chimneys, no belfry/pavilion (removed).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-big"}))
