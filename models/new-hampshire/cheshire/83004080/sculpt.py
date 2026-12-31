#!/usr/bin/env python3
"""Strong, Capt. Richard, House (83004080), Peterborough Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. Capt. Richard Strong House 1821: 2-story hipped-roof Federal house, frame 4-bay facade, brick-end walls, 2 end chimneys, main transomed doorway in brick-end (south) wall into stairhall, frame 2-story and 1-story ells to east (c.1882, c.1910), projecting wings/barn north not modelled, 2/2 sash (9/6 rear), single-story porch with railing along south side of 2-story frame ell, set at angle to Peterborough Rd. Photos: brick-end front south + frame side, back view house+barn.
MATCH: ASSUMPTIVE identity_held: nearest b891775e 160.5m2 dist47.0m score0, next 162m rejected; stepped outline (west main block + east ell block) converges with brick-end main + east ells. 25-50m band justified by isolation + stepped form. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004080"; NAME='Strong, Capt. Richard, House'; GERS="b891775e-97d4-4140-86c6-d02141a39574"
ANG=0; EAVE=6.0; TOTAL=8.2
WALL=[0.92, 0.91, 0.86, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0287789,42.9036374)
FOOTPRINTS=[
 {'gersId': 'b891775e-97d4-4140-86c6-d02141a39574', 'version': 4, 'outline': [[-72.0287736, 42.9036497], [-72.0288969, 42.9036512], [-72.0288984, 42.9035853], [-72.0287764, 42.9035838], [-72.0287758, 42.9036105], [-72.0286699, 42.9036092], [-72.0286677, 42.9037043], [-72.0287723, 42.9037056], [-72.0287736, 42.9036497]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003ebf396dd70152c026451acbaa7345402c1d6272d90152c0de7eafd7aa73454008baac78d90152c0bc52e0aea87345406239f878d70152c003194ba2a8734540a4fa7376d70152c03ee94482a97345404bb846bad50152c0af2e5d77a9734540e67c0cb1d50152c096e01e95ac734540f7e1c567d70152c0259b06a0ac7345403ebf396dd70152c026451acbaa734540",-72.0287789,42.9036374)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: narrowed brick-end (7.4m) vs wider 4-bay frame facade (8.4m); two east ells separated/stepped
    s.walls(-9.4,-2.0,-5.0,3.4,0,6.0)  # main block
    s.roof_hip(-9.4,-2.0,-5.0,3.4,6.0,8.2,2.8,over=0.35)
    s.walls(-2.0,3.6,-3.0,3.6,0,5.4)  # 2-story frame ell (c.1882)
    s.roof_gable(-2.0,3.6,-3.0,3.6,5.4,7.4,axis='u')
    s.walls(3.6,8.5,-2.2,2.8,0,3.1)  # 1-story frame ell (c.1910), stepped down/in
    s.roof_gable(3.6,8.5,-2.2,2.8,3.1,4.7,axis='u')
    W=((-9.4,3.4),(-9.4,-5.0)); S=((-9.4,-5.0),(-2.0,-5.0)); N=((-2.0,3.4),(-9.4,3.4))
    for t in (0.16,0.38,0.62,0.84): s.win(W,t,0.9,1.0,2.9); s.win(W,t,0.9,3.9,5.6)  # 4-bay frame facade
    s.win(S,0.68,1.1,0.15,2.9,'door')  # transomed door in brick-end south wall
    s.win(S,0.68,1.1,2.95,3.45)  # transom light
    for t in (0.25,0.68): s.win(S,t,0.9,3.9,5.6)
    s.win(S,0.25,0.9,1.0,2.9)
    for t in (0.3,0.7): s.win(N,t,0.85,1.0,2.8); s.win(N,t,0.85,3.9,5.6)
    for u in (-0.8,1.4,3.0): s.win(((-2.0,-3.0),(3.6,-3.0)),(u+2.0)/5.6,0.9,1.0,2.8); s.win(((-2.0,-3.0),(3.6,-3.0)),(u+2.0)/5.6,0.9,3.7,5.1)
    for u in (4.8,6.6,7.9): s.win(((3.6,-2.2),(8.5,-2.2)),(u-3.6)/4.9,0.85,0.9,2.5)
    s.win(((8.5,-2.2),(8.5,2.8)),0.5,0.8,0.9,2.5)
    s.box(-9.4,-2.0,-5.18,-5.0,0,6.0,mat='accent')  # brick-end south wall (narrowed)
    s.box(-9.4,-2.0,3.4,3.58,0,6.0,mat='accent')  # brick-end north wall
    s.chimney(-5.7,-4.6,6.8,8.9,w=0.95,mat='accent'); s.chimney(-5.7,3.0,6.8,8.9,w=0.95,mat='accent')
    s.box(-2.0,3.6,-4.8,-3.0,0,0.35,mat='trim'); s.roof_shed_v(-2.0,3.6,-4.9,-3.0,2.85,3.3,over=0.15)  # porch, 2-story ell only
    for u in (-1.7,0.4,2.4,3.3): s.column(u,-4.65,0.35,2.85,0.09)
    s.rail(((-2.0,-4.75),(3.6,-4.75)),0.35,1.2,n=10)
    s.steps(((-9.4,-5.0),(-2.0,-5.0)),0.68,w=1.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.2m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
