#!/usr/bin/env python3
"""Merrimack County Bank (80000415), 214 N. Main St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1826 three-storey brick Federal commercial building, 50ft wide x 32ft deep, five bays marked by attenuated blind arches, four-step gables at each end culminating in chimneys, 1921 Ionic portico (paired columns+pilasters, dentilled/modillioned cornice, iron railing), recessed panelled door with leaded ovoid fanlight, heavy white wood cornice front/rear, 6/6 sash with stone lintels/sills on front, granite ashlar foundation, low slate roof, flat-roof rear ell, X tie-rod anchor plates. Photo 1 (front+south end) viewed.
MATCH: confident: score 90.0, point-in-footprint, dist 0.0m. Footprint 700m2 is merged complex incl rear ell/Rumford plant; bank modelled as documented 15.2x9.8m block at front (SW, +v) segment u -1.8..14.0 of outline, flat rear ell behind within footprint, rest of merged outline not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 113deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000415"; NAME="Merrimack County Bank"; GERS="df18ad07-81b2-49a5-ac1c-a5cefcd57271"
ANG=113; EAVE=10.0; TOTAL=12.4
WALL=[0.62, 0.36, 0.3, 1]; ROOF=[0.36, 0.38, 0.4, 1]; ACCENT=[0.42, 0.3, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-71.53842358333334, 43.21174641666667)
FOOTPRINTS=[
 {'gersId': 'df18ad07-81b2-49a5-ac1c-a5cefcd57271', 'version': 2, 'outline': [[-71.538433, 43.211599], [-71.538101, 43.211703], [-71.538155, 43.211795], [-71.538298, 43.21175], [-71.538373, 43.211877], [-71.538531, 43.211827], [-71.538543, 43.211847], [-71.538667, 43.211808], [-71.538589, 43.211677], [-71.538467, 43.211715], [-71.538448, 43.211684], [-71.538478, 43.211675], [-71.538433, 43.211599]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009485afaf75e251c0e36e10ad159b4540793c2d3f70e251c088bb7a15199b4540734bab2171e251c0693a3b191c9b45402460747973e251c0c976be9f1a9b45402a0307b474e251c026e318c91e9b45407638ba4a77e251c074b4aa251d9b4540581f0f7d77e251c0bb6070cd1d9b4540ce1b278579e251c0fd8348861c9b4540103fff3d78e251c05f28603b189b45406abe4a3e76e251c04c89247a199b45402fa699ee75e251c0118b1876189b454064e76d6c76e251c0be30992a189b45409485afaf75e251c0e36e10ad159b4540",-71.53842358333334,43.21174641666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
# stage1 massing
    s.walls(-1.8,13.4,5.2,15.0,0,10.0)  # 15.2x9.8m bank block, front +v (SW)
    s.roof_gable(-1.8,13.4,5.2,15.0,10.0,11.5,axis='u',over=0.35)  # low slate roof
    s.walls(1.0,11.0,-4.0,5.2,0,6.2)  # flat-roof rear ell within merged outline
    s.box(0.85,11.15,-4.15,5.35,6.2,6.45,mat='roof')
    # stage2 openings
    F=((-1.8,15.0),(13.4,15.0))
    s.win(F,0.5,1.35,0.35,3.35,'door')
    for u in (-0.3,2.75,5.8,8.85,11.9):
        for h0,h1 in ((1.0,3.5),(4.15,6.65),(7.3,9.55)):
            if abs(u-5.8)<0.1 and h0<2: continue
            s.win(F,(u+1.8)/15.2,1.05,h0,h1)
    for v in (7.6,10.1,12.6):  # end walls
        for h0,h1 in ((1.2,3.6),(4.3,6.7),(7.4,9.5)):
            s.win(((13.4,15.0),(13.4,5.2)),(15.0-v)/9.8,0.95,h0,h1)
            s.win(((-1.8,5.2),(-1.8,15.0)),(v-5.2)/9.8,0.95,h0,h1)
    for u in (2.5,6.0,9.5):
        s.win(((13.4,5.2),(-1.8,5.2)),(13.4-u)/15.2,1.0,4.3,6.7); s.win(((13.4,5.2),(-1.8,5.2)),(13.4-u)/15.2,1.0,7.4,9.5)
    # stage3 refinement
    for u in (-0.3,2.75,5.8,8.85,11.9):  # blind-arch bay strips
        s.box(u-1.28,u-1.12,15.0,15.14,0.6,9.85,mat='accent'); s.box(u+1.12,u+1.28,15.0,15.14,0.6,9.85,mat='accent')
        s.box(u-1.28,u+1.28,15.0,15.14,9.55,9.85,mat='accent')
    for ue in (-1.8,13.4):  # four-step gables
        for i in range(4):
            inset=i*1.05; s.box(ue-0.28,ue+0.28,5.2+inset,15.0-inset,10.0+i*0.55,10.55+i*0.55,mat='wall')
        s.chimney(ue,10.1,11.6,13.1,w=0.95,mat='accent')
    s.band(-1.8,13.4,5.2,15.0,9.62,10.0,mat='trim',off=0.13)  # heavy white cornice
    s.band(-1.8,13.4,5.2,15.0,0,0.75,mat='trim',off=0.08)  # granite ashlar base
    s.box(3.9,7.7,15.0,16.55,3.95,4.3,mat='trim')  # Ionic portico entablature
    for u in (4.25,7.35): s.column(u,16.25,0.35,3.95,0.19)
    for u in (4.25,7.35): s.box(u-0.2,u+0.2,14.95,15.25,0.35,3.95,mat='trim')
    s.rail(((3.95,16.5),(7.65,16.5)),4.3,4.95,n=11)
    s.steps(F,0.5,w=3.0,top=0.35,n=3)
    for u in (1.2,10.4): s.box(u-0.32,u+0.32,15.02,15.12,5.1,5.75,mat='accent')  # X anchor plates read
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 12.4m: three tall storeys + low roof/stepped gables from Photo 1; Overture height 8.95m corroborates scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
