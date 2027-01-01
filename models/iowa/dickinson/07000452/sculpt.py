#!/usr/bin/env python3
"""Antlers Hotel, Spirit Lake (07000452). Bespoke sculpt from NPS nomination
Text/Photos (see README evidence); no generator, no photo textures.
Index GERS 4d870d0a is only a 78.1 m2 fragment (1.2 m from point); hotel evidently split across candidates a1495c63 (NW block), 14f6aeb7 (east strip), 115589eb (south block/addition) and 4d870d0a connector: one-of-several. Composite modelled from all four outlines relative to primary fragment's ring vertex-mean anchor (unverified); coordinator index should record all GERS. Combined extent ~38.6 m E-W matches documented 124 ft north facade.
u east, v north (m from anchor). Anchor = primary footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself (stage-5 candidate, HELD pending re-judge)."""
FOOTPRINTS=[
 {'gersId': '4d870d0a-5955-46fc-b36d-eaa11940a3b8', 'version': 4, 'outline': [[-95.101867, 43.425131], [-95.101991, 43.425131], [-95.101991, 43.425061], [-95.101867, 43.425061], [-95.101867, 43.425131]]},
 {'gersId': 'a1495c63-0c1d-47de-806e-cb8748eb49c1', 'version': 4, 'outline': [[-95.101846, 43.4254], [-95.10206, 43.4254], [-95.10206, 43.425166], [-95.101846, 43.425166], [-95.101846, 43.4254]]},
 {'gersId': '115589eb-7a42-4848-a8f9-44f844cd3678', 'version': 2, 'outline': [[-95.1021305, 43.4249601], [-95.1018115, 43.4249501], [-95.1018063, 43.4250382], [-95.1021252, 43.4250482], [-95.1021305, 43.4249601]]},
 {'gersId': '14f6aeb7-e028-4aae-9888-09ab12311a68', 'version': 4, 'outline': [[-95.101757, 43.425402], [-95.101757, 43.425154], [-95.101658, 43.425154], [-95.101658, 43.425402], [-95.101757, 43.425402]]},
]
import sys
from pathlib import Path
REF="07000452"; NAME='Antlers Hotel'; GERS="4d870d0a-5955-46fc-b36d-eaa11940a3b8"
ANG=0; EAVE=13.6; TOTAL=14.6
WALL=[0.62, 0.48, 0.36, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-95.10192900, 43.42509600)
WKB="01030000000100000005000000aa622afd84c657c005c24eb16ab64540205f420587c657c005c24eb16ab64540205f420587c657c00ce71a6668b64540aa622afd84c657c00ce71a6668b64540aa622afd84c657c005c24eb16ab64540"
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
    s.walls(-10.59,6.71,7.74,33.6,0,EAVE)  # NW original block (a1495c63)
    s.walls(13.91,21.91,6.41,33.83,0,EAVE)  # east strip (14f6aeb7)
    s.walls(-15.9,9.7,-16.1,-5.3,0,12.9)  # south block / 1930 addition (115589eb), extends west
    s.walls(-5.01,5.01,-3.87,3.87,0,12.9)  # connector fragment (index GERS 4d870d0a)
    # stage 5: join fragments into ONE massing (bridges over fragment gaps, same heights/materials)
    s.walls(6.71,13.91,6.41,33.6,0,EAVE)  # infill between NW block and east strip
    s.walls(-10.59,9.7,-5.3,7.74,0,12.9)  # central spine joining south addition/connector to north block
    s.box(6.71,13.91,6.41,33.6,EAVE-0.2,EAVE,"roof"); s.box(-10.59,9.7,-5.3,7.74,12.7,12.9,"roof")
    for r in ((-10.59,6.71,7.74,33.6),(13.91,21.91,6.41,33.83)):
        s.box(r[0],r[1],r[2],r[3],EAVE-0.2,EAVE,"roof")  # flat roofs
    s.box(-15.9,9.7,-16.1,-5.3,12.7,12.9,"roof"); s.box(-5.01,5.01,-3.87,3.87,12.7,12.9,"roof")

def openings(s):
    W=((-10.59,33.6),(-10.59,7.74)); N=((21.91,33.83),(-10.59,33.83)); SW=((-15.9,-5.3),(-15.9,-16.1)); E=((21.91,6.41),(21.91,33.83))
    for i in range(13):  # west 13-window upper rows, third-floor round-arched arcade (stage 5)
        v=9.0+i*1.95; t=(33.6-v)/25.86
        s.win(W,t,1.0,10.2,12.9,"arch"); s.win(W,t,1.0,7.2,9.7)
        s.box(-10.78,-10.59,v-0.85,v-0.68,9.95,13.05,"trim")  # arcade pilaster / stone capital line
    for i in range(6):  # elevated first floor double sets, west
        v=11.0+i*4.0; s.win(W,(33.6-v)/25.86,2.0,3.6,6.6)
    for i in range(5):  # raised-basement retail display, west + north
        v=11.0+i*5.0; s.win(W,(33.6-v)/25.86,2.8,0.45,2.95)
    for i in range(6):
        u=-7.0+i*5.2; s.win(N,(21.91-u)/32.5,2.8,0.45,2.95)
    for i in range(13):  # north facade 13 windows upper stories
        u=-8.5+i*2.45; t=(21.91-u)/32.5
        s.win(N,t,1.15,10.2,12.9,"arch"); s.win(N,t,1.15,7.2,9.7); s.win(N,t,1.3,3.6,6.6)
    for i in range(4):  # south addition west front
        v=-7.5-i*2.4; t=(-5.3-v)/10.8; s.win(SW,t,1.4,9.6,12.0); s.win(SW,t,1.4,6.2,8.8); s.win(SW,t,2.0,0.6,3.4)
    for i in range(6):  # east alley elevation, plain regular sash
        v=9.5+i*4.2; t=(v-6.41)/27.42; s.win(E,t,1.1,7.2,9.7); s.win(E,t,1.1,10.2,12.9)
    # grand west entrance: portico, double door, wide stone stair (veranda removed)
    s.win(W,(33.6-20.5)/25.86,2.2,2.2,5.7,"door"); s.steps(W,(33.6-20.5)/25.86,w=4.6,top=2.2,n=8)  # grand west portico/stair (stage 5)
    s.box(-13.1,-10.59,18.1,22.9,5.9,6.35,"trim"); s.box(-13.25,-10.5,17.95,23.05,6.35,6.6,"roof")
    for v in (18.6,22.4): s.column(-12.8,v,2.2,5.9,r=0.3)
    for v in (17.2,23.8): s.win(W,(33.6-v)/25.86,1.6,3.6,6.6)  # broad first-floor sets flanking entry
    # south/east elevations no longer blank: regular rows on addition + east strip (stage 5)
    SE=((9.7,-16.1),(9.7,-5.3)); SS=((-15.9,-16.1),(9.7,-16.1))
    for i in range(4):
        v=-7.0-i*2.6; t=(v+16.1)/10.8; s.win(SE,t,1.3,9.6,12.0); s.win(SE,t,1.3,6.2,8.8); s.win(SE,t,1.6,0.6,3.4)
    for i in range(8):
        u=-13.0+i*3.0; t=(u+15.9)/25.6; s.win(SS,t,1.3,9.6,12.0); s.win(SS,t,1.3,6.2,8.8)

def refinement(s):
    for r in ((-10.59,6.71,7.74,33.6),(13.91,21.91,6.41,33.83)):
        s.band(r[0],r[1],r[2],r[3],EAVE,14.25,mat="wall",off=0.14)  # parapet
        s.band(r[0],r[1],r[2],r[3],14.25,14.6,off=0.2)  # classical ornamental cornice cap
        s.band(r[0],r[1],r[2],r[3],0,2.4,mat="trim",off=0.1)  # rusticated raised basement
        s.band(r[0],r[1],r[2],r[3],6.85,7.1,off=0.1); s.band(r[0],r[1],r[2],r[3],9.95,10.2,off=0.1)
    s.band(-15.9,9.7,-16.1,-5.3,12.9,13.5,mat="wall",off=0.13); s.band(-15.9,9.7,-16.1,-5.3,13.5,13.75,off=0.18)
    for u,v in ((-15.9,-16.1),(-15.9,-5.3),(9.7,-16.1)):  # addition corner piers, stone caps
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,14.1,"wall"); s.box(u-0.7,u+0.7,v-0.7,v+0.7,13.8,14.1,"trim")
    for u,v in ((-10.59,33.6),(21.91,33.83),(-10.59,7.74),(21.91,6.41)):  # limestone quoins, stacked blocks (stage 5)
        for h0 in (2.4,4.6,6.8,9.0,11.2): s.box(u-0.42,u+0.42,v-0.42,v+0.42,h0,h0+1.5,"trim")
    s.band(-10.59,21.91,6.41,33.83,EAVE,14.25,mat="wall",off=0.14)  # unified north-block parapet over joined massing
    s.band(-10.59,21.91,6.41,33.83,14.25,14.6,off=0.22)  # classical cornice cap, continuous
    s.brackets(((21.91,33.83),(-10.59,33.83)),14.25,n=28); s.brackets(((-10.59,33.6),(-10.59,7.74)),14.25,n=22)
    for i in range(4):  # 1930 addition recessed panels between 2nd/3rd windows, west front
        v=-7.5-i*2.4; s.box(-16.08,-15.9,v-0.75,v+0.75,8.9,9.5,"trim")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Composite of 4 footprint fragments; raised basement+3 storeys, flat roof/parapet, arched arcade, west portico, south addition.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"one-of-several"}))
