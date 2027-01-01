#!/usr/bin/env python3
"""Findley, William, House, Bloomfield (78001213). Bespoke sculpt from NPS nomination
Text/Photos (see README evidence); no generator, no photo textures.
Index GERS f525558a point-in-footprint, 212.4 m2; outline main rectangle 15.0x12.4 m + SE projection vs T-plan description: wrong-shape (merged/regularised ML outline). Modelled main block + rear wing + south frame addition within outline; anchor ring vertex-mean, unverified.
u east, v north (m from anchor). Anchor = primary footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself (stage-5 candidate, HELD pending re-judge)."""
FOOTPRINTS=[
 {'gersId': 'f525558a-43cb-4f5f-95d4-8d028ba36513', 'version': 4, 'outline': [[-92.412037, 40.750351], [-92.412039, 40.750496], [-92.412215, 40.750495], [-92.412213, 40.750384], [-92.41213, 40.750385], [-92.41213, 40.75035], [-92.412037, 40.750351]]},
]
import sys
from pathlib import Path
REF="78001213"; NAME='Findley, William, House'; GERS="f525558a-43cb-4f5f-95d4-8d028ba36513"
ANG=0; EAVE=7.1; TOTAL=9.9
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-92.41212733, 40.75041017)
WKB="010300000001000000070000007cef6fd05e1a57c0adc266800b6044404c6bd3d85e1a57c0b0e3bf4010604440ecfa05bb611a57c0e0675c38106044401b7fa2b2611a57c088b839950c604440d5ec8156601a57c059349d9d0c604440d5ec8156601a57c0dc4603780b6044407cef6fd05e1a57c0adc266800b604440"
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
    s.walls(-7.3,1.5,-2.9,9.45,0,EAVE)  # main block, 3 wide x 2 deep (west/north part of outline)
    s.roof_gable(-7.3,1.5,-2.9,9.45,EAVE,TOTAL,axis="u",over=0.45)
    s.walls(1.5,7.5,-2.9,9.45,0,6.7)  # rear wing east, conforming mass
    s.roof_gable(1.5,7.5,-2.9,9.45,6.7,9.3,axis="v",over=0.4)
    s.walls(-0.2,7.55,-6.6,-2.9,0,3.3,mat="trim")  # 1917 one-storey FRAME addition, south (stage 5: light frame, not brick)
    s.roof_hip(-0.2,7.55,-6.6,-2.9,3.3,4.6,inset=1.6,over=0.35)

def openings(s):
    N=((1.5,9.45),(-7.3,9.45)); W=((-7.3,9.45),(-7.3,-2.9)); E=((7.5,-2.9),(7.5,9.45)); S=((7.55,-6.6),(-0.2,-6.6))
    for u in (-5.6,-2.9,-0.2):  # main front 3 bays, arched sash
        t=(1.5-u)/8.8; s.win(N,t,1.05,1.0,3.15,"arch"); s.win(N,t,1.05,4.05,6.2,"arch"); s.win(N,t,0.9,0.25,0.85,"arch")
    s.win(N,(1.5+2.9)/8.8,1.25,0.55,3.3,"door")  # central arched entrance (behind porch)
    for v in (6.8,3.4,0.2): t=(9.45-v)/12.35; s.win(W,t,1.05,1.0,3.15,"arch"); s.win(W,t,1.05,4.05,6.2,"arch")
    for v in (7.0,3.6,0.4): t=(v+2.9)/12.35; s.win(E,t,1.05,1.0,3.15,"arch"); s.win(E,t,1.05,3.9,5.9,"arch")  # rear wing 3 bays
    for u in (1.6,4.6): s.win(S,(7.55-u)/7.75,1.1,0.9,2.6,mat="roof")  # frame addition, dark glazing on light frame
    s.win(((7.55,-2.9),(7.55,-6.6)),0.5,1.1,0.9,2.6,mat="roof")
    # small wooden entrance porch repeating the arch, north front centre
    s.box(-4.5,-1.3,9.4,11.25,3.5,3.82,"trim"); s.box(-4.65,-1.15,9.35,11.4,3.82,4.12,"roof")
    for u in (-4.25,-1.55): s.column(u,11.0,0.55,3.5,r=0.19)  # legible porch columns (stage 5)
    s.win(((-4.35,11.05),(-1.45,11.05)),0.5,1.7,0.55,3.45,"arch",mat="roof")  # round-arched porch front repeating entrance arch
    for i in range(7):  # denticular porch cornice + pendant brackets
        u=-4.2+i*0.45; s.box(u-0.1,u+0.1,11.05,11.32,3.18,3.5,"trim")
    s.box(-4.35,-1.45,9.45,11.05,0,0.55,"trim"); s.steps(((-4.35,11.05),(-1.45,11.05)),0.5,w=2.2,top=0.55,n=3)

def refinement(s):
    s.band(-7.3,7.5,-2.9,9.45,0,0.8,mat="trim",off=0.09)  # stone foundation / basement
    s.band(-7.3,1.5,-2.9,9.45,EAVE-0.48,EAVE,off=0.24)  # wide denticular cornice (stage 5, deeper)
    s.brackets(((1.5,9.45),(-7.3,9.45)),EAVE-0.42,n=16)  # paired brackets, front
    s.brackets(((-7.3,9.45),(-7.3,-2.9)),EAVE-0.42,n=18)
    s.brackets(((-7.3,-2.9),(1.5,-2.9)),EAVE-0.42,n=16)
    for h in (0.7,1.3,1.9,2.5): s.box(-0.2,7.55,-6.68,-6.6,h,h+0.06,"wall")  # frame clapboard shadow lines, south addition
    s.band(1.5,7.5,-2.9,9.45,6.35,6.7,off=0.1)  # rear wing plain cornice
    for u,v in ((-6.2,3.3),(6.4,3.3)): s.chimney(u,v,8.2,11.0,w=1.05,mat="trim")  # cement-covered chimney toward each gable end (stage 5, enlarged)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'T-plan brick main+rear wing in outline, arched sash, central arched porch, south frame addition.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"wrong-shape"}))
