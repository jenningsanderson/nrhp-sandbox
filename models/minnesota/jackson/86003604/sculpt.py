#!/usr/bin/env python3
"""Moore, George M., Farmstead (86003604), Off Co. Hwy. 4, Jackson, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1917 Craftsman Moorland house (main of house+office+garage): large gable-roofed stucco bungalow, heavy thatch-simulating roofline, deep south porch under main roof on square stone piers forming porte cochere at SW, gable+shed dormers south, gable dormer north, 6/1 sash, mock half-timbering, shallow east bay, exterior granite chimneys east+west, asphalt shingle roof. Photo p.1 viewed (office foreground right, house centre). Office/garage not modelled (matched main building only).
MATCH: REASSIGNED: top candidate a927e437 (score35.5,4.5m,82.1m2) is the small office SW of house per layout; garage candidate d55a0055 north; chosen house 367368d2 score 8.2, dist 31.8m, area 246.2m2, 15.4x15.9m - large 5-bedroom bungalow size/layout convergence. identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="86003604"; NAME='Moore, George M., Farmstead'; GERS="367368d2-537c-49e4-9999-b9816b91c384"
ANG=0.0; EAVE=4.4; TOTAL=7.6
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.36, 0.3, 0.24, 1]; ACCENT=[0.42, 0.3, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-95.07904490,43.51489902)
FOOTPRINTS=[
 {'gersId': '367368d2-537c-49e4-9999-b9816b91c384', 'version': 4, 'outline': [[-95.0791408, 43.5148275], [-95.0789504, 43.5148266], [-95.078949, 43.5149705], [-95.0791394, 43.5149715], [-95.0791408, 43.5148275]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e0f192a410c557c06dca15dee5c145406480fa850dc557c0310e89d6e5c1454052431b800dc557c0cff3a78deac14540ceb4b39e10c557c0a06f0b96eac14540e0f192a410c557c06dca15dee5c14540",-95.07904490,43.51489902)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: square bungalow block, heavy gable roof (ridge E-W), south porch zone
    s.walls(-7.7,7.7,-4.6,8.0,0,EAVE)
    s.roof_gable(-7.7,7.7,-8.0,8.0,EAVE,TOTAL,axis='u',over=0.7)
    # STAGE2
    S=((-7.7,-4.6),(7.7,-4.6)); N=((7.7,8.0),(-7.7,8.0))
    E=((7.7,-4.6),(7.7,8.0)); W=((-7.7,8.0),(-7.7,-4.6))
    s.win(S,0.5,1.7,0.2,2.9,'door')
    for t in (0.16,0.32,0.68,0.84): s.win(S,t,1.15,1.1,3.2)
    for t in (0.2,0.4,0.6,0.8): s.win(N,t,1.15,1.1,3.2)
    for t in (0.3,0.55,0.8): s.win(E,t,1.1,1.1,3.2); s.win(W,t,1.1,1.1,3.2)
    s.box(7.7,8.45,-0.6,2.6,0.4,3.6,mat='wall')  # shallow east bay
    s.win(((8.45,-0.6),(8.45,2.6)),0.5,1.4,1.1,3.2)
    # STAGE3
    for u in (-7.2,-4.8,-2.4,0.0,2.4,4.8,7.2):  # stone porch piers, south
        s.box(u-0.38,u+0.38,-7.9,-7.15,0,3.1,mat='accent')
    s.box(-7.7,7.7,-8.0,-4.6,3.1,3.45,mat='trim')  # porch ceiling/beam under main roof
    s.dormer(-3.4,-5.4,'S',5.0,w=1.7,h=1.4,depth=1.7)
    s.dormer(3.4,-5.4,'S',5.0,w=2.3,h=1.2,depth=1.7)
    s.dormer(0,5.4,'N',5.0,w=1.7,h=1.4,depth=1.7)
    s.chimney(-7.9,1.7,0,8.1,1.05,mat='accent')  # west granite chimney
    s.chimney(7.9,5.2,0,8.1,1.05,mat='accent')   # east granite chimney
    for u in (-5.8,-1.9,1.9,5.8):  # mock half-timber uprights, south gable wall zone
        s.box(u-0.09,u+0.09,-4.78,-4.58,3.45,4.4,mat='accent')
    s.band(-7.7,7.7,-4.6,8.0,3.95,4.18,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
