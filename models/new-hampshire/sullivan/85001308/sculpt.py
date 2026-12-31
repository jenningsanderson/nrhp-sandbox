#!/usr/bin/env python3
"""Backside Inn (85001308), Brook Rd., Goshen.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Original kneewall 1.5-story plank house ~34x21ft, 5 bays x 3 bays, clapboard, granite foundation, 2/2 sash plain surrounds louvered blinds, entry sidelights + transom panels; east side wing (former kitchen/woodshed/porch) with enclosed porch and 1950s/60s second story, off-centre entry; gable dormers front main block, rear dormers earlier. Photo 1 viewed (south): white clapboard, main block left with dormers, 2-story east wing right with full-width glass enclosed porch, dark shutters/roof.
MATCH: confident: score 38.9, 1.1m, 308.0m2 OSM+ML house; outline merges main block + east wing/enclosed porch, so internal split is approximate. Rejected 22.9m/323.1m2 house SE and 28.8m neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.4m at -9.6deg, v depth 13.0m (see build() for front side).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001308"; NAME='Backside Inn'; GERS="2dc1280d-bf47-42ee-aab8-8276900f3294"
ANG=-9.6; EAVE=5.2; TOTAL=7.6; W=25.4; D=13.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.22, 0.22, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-72.11392611666666,43.313154483333335)
FOOTPRINTS=[
 {'gersId': '2dc1280d-bf47-42ee-aab8-8276900f3294', 'version': 2, 'outline': [[-72.1137813, 43.3130637], [-72.1137505, 43.3132027], [-72.1139415, 43.3132139], [-72.1139323, 43.3131668], [-72.1140617, 43.313178], [-72.1140894, 43.3131018], [-72.1137813, 43.3130637]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005e995c31480752c04a88a87812a84540d5592db0470752c06bc2ac0617a845400f0a4ad14a0752c08993a06417a84540519db3aa4a0752c0b31886d915a8454079ce71c94c0752c0d1e9793716a845407f74a03d4d0752c0cca843b813a845405e995c31480752c04a88a87812a84540",-72.11392611666666,43.313154483333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.2,-1.8,-3.2,3.2,0,3.7)  # main 34x21ft block, front -v (south)
    s.roof_gable(-12.2,-1.8,-3.2,3.2,3.7,6.6,axis='u',over=0.35)
    s.walls(-1.8,10.5,-1.2,5.2,0,5.2)  # east wing, 2-story over enclosed porch
    s.roof_hip(-1.8,10.5,-1.2,5.2,5.2,5.85,3.6,over=0.3)  # low/flattened east-wing roof per photo
    s.walls(-1.8,10.5,-4.6,-1.2,0,2.9)  # enclosed glass porch, south front
    F=((-12.2,-3.2),(-1.8,-3.2)); Bk=((-1.8,3.2),(-12.2,3.2)); PF=((-1.8,-4.6),(10.5,-4.6)); WF=((-1.8,5.2),(10.5,5.2))
    for u in (-11.0,-9.0,-5.0,-3.0):
        s.win(F,(u+12.2)/10.4,0.85,0.95,2.85); s.win(Bk,(-1.8-u)/10.4,0.85,0.95,2.85)
        for du in (-0.68,0.68):  # dark louvered blinds/shutters, main block
            s.box(u+du-0.17,u+du+0.17,-3.32,-3.18,0.95,2.85,mat='accent')
            s.box(u+du-0.17,u+du+0.17,3.18,3.32,0.95,2.85,mat='accent')
    s.win(F,0.5,1.05,0.15,2.65,'door'); s.win(F,0.5,1.3,2.7,3.15)
    for du in (-0.85,0.85): s.win(F,( -7.0+du+12.2)/10.4,0.4,0.5,2.65)  # entry sidelights
    for i in range(9): s.win(PF,(i+0.5)/9,1.05,0.55,2.65)  # glass porch bays
    for u in (0.5,3.2,5.9,8.6): s.win(((-1.8,-1.2),(10.5,-1.2)),(u+1.8)/12.3,0.95,3.35,4.95)
    for t in (0.25,0.5,0.75): s.win(WF,t,0.9,1.1,2.8); s.win(WF,t,0.9,3.35,4.9)
    s.win(((10.5,-1.2),(10.5,5.2)),0.5,0.9,3.35,4.9); s.win(((10.5,-1.2),(10.5,5.2)),0.5,0.9,1.0,2.7)
    for u in (-10.2,-7.0,-3.8): s.dormer(u,-3.05,'S',3.85,w=1.05,h=1.35,depth=1.25)
    for u in (-10.2,-7.0,-3.8): s.dormer(u,3.05,'N',3.85,w=1.05,h=1.35,depth=1.25)
    s.box(-1.9,10.6,-4.75,-1.05,2.9,3.12,mat='trim')  # porch roof slab
    s.band(-12.2,-1.8,-3.2,3.2,0,0.5,mat='roof',off=0.06)  # granite foundation
    s.chimney(-7.0,0,5.8,7.6,0.75,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 3.7m/ridge 6.6m, wing eave 5.2m/total 7.6m (chimney) from 1.5-story 34x21ft form + Photo 1.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
