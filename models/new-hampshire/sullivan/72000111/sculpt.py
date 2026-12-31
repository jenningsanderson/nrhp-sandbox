#!/usr/bin/env python3
"""St. Gaudens, Louis, House and Studio (72000111), Dingleton Hill and Whitten Rds., Cornish.
Evidence: Aspet house: originally 42x32ft 5x2 bays, re-erected 34x32ft, gambrel roof, two ridge chimneys, porch added center west side in shortening, dormers in lower gambrel, 1904 1.5-story rear (east) addition maintaining gambrel. Photo: white clapboard gambrel gable front, shuttered multi-pane windows, full porch with square columns + rail, long side receding.
MATCH: assumptive identity_held: nearest 18.9m score21.1 area168.3m2 irregular L (house+addition merged, 17.8x17.4 bbox); no name/address in footprint, next candidate 233m rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; explicit individual dimensions, no generator."""
import sys
from pathlib import Path
REF="72000111"; NAME="St. Gaudens, Louis, House and Studio"; GERS="f420b245-718c-4337-a63c-c46f8938b599"
ANG=0; EAVE=5.8; TOTAL=9.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.34717523,43.50008849)
FOOTPRINTS=[{'gersId': 'f420b245-718c-4337-a63c-c46f8938b599', 'version': 4, 'outline': [[-72.3471083, 43.5000967], [-72.3470734, 43.5000957], [-72.3470694, 43.5001715], [-72.3471631, 43.5001741], [-72.3471675, 43.5000926], [-72.3472398, 43.5000946], [-72.3472417, 43.5000596], [-72.3472872, 43.5000609], [-72.3472893, 43.5000221], [-72.3471126, 43.5000171], [-72.3471083, 43.5000967]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e42abb05371652c034ab2d2b03c04540f0935973361652c0642fca2203c045404f9c9262361652c01572a59e05c04540313894eb371652c033e774b405c04540fbae08fe371652c05efcc80803c04540a737482d391652c0fef38f1903c04540ad534035391652c08206f6f301c04540719417f4391652c011c1ddfe01c045400c70e6fc391652c07d6363b900c04540e441c417371652c06bf8718f00c04540e42abb05371652c034ab2d2b03c04540",-72.34717523,43.50008849)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5,5,-5,5,0,EAVE)
    s.roof_shed_v(-5,5,-5,-2.6,EAVE,8.0,over=0.3)
    s.roof_shed_v(-5,5,2.6,5,8.0,EAVE,over=0.3)
    s.roof_gable(-5,5,-2.6,2.6,8.0,TOTAL,axis='u',over=0.25)
    s.walls(5,8.4,-4,4,0,4.4)
    # stage5: 1904 rear addition gambrel like main block, not plain gable
    s.roof_shed_v(5,8.4,-4,-2.0,4.4,6.0,over=0.3)
    s.roof_shed_v(5,8.4,2.0,4,6.0,4.4,over=0.3)
    s.roof_gable(5,8.4,-2.0,2.0,6.0,7.2,axis='u',over=0.25)
    F=((-5,-5),(-5,5))
    s.win(F,0.5,1.2,0.4,3.0,'door')
    for t in (0.18,0.82):
        s.win(F,t,1.05,1.2,3.4); s.win(F,t,1.05,4.0,5.9)
    s.win(F,0.5,0.9,6.6,8.2)
    for seg in (((-5,5),(5,5)),((5,-5),(-5,-5))):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.0,1.2,3.4); s.win(seg,t,1.0,4.0,5.7)
    # stage6: dormer proliferation removed -- one dormer per main gambrel slope
    # (nomination mentions dormers; photo slope reads plain), none on addition
    s.dormer(0,4.6,'N',5.9,w=1.0,h=1.3,depth=1.2)
    s.dormer(0,-4.6,'S',5.9,w=1.0,h=1.3,depth=1.2)
    for vv in (5,-5):  # stage6: shutters on long sides, matching shuttered facade
        for u in (-3,-0.5,2,4):
            for h0,h1 in ((1.2,3.4),(4.0,5.7)):
                s.box(u-0.85,u-0.58,vv-0.02,vv+0.12 if vv>0 else vv+0.02,h0,h1,mat='accent')
                s.box(u+0.58,u+0.85,vv-0.12 if vv>0 else vv-0.02,vv+0.02 if vv>0 else vv+0.12,h0,h1,mat='accent')
    for v in (-3.2,3.2):  # stage5: shutters, front shuttered multi-pane facade
        for h0,h1 in ((1.2,3.4),(4.0,5.9)):
            s.box(-5.14,-5.02,v-0.85,v-0.58,h0,h1,mat='accent'); s.box(-5.14,-5.02,v+0.58,v+0.85,h0,h1,mat='accent')
    s.box(-7.2,-5,-4.6,4.6,3.5,3.75,mat='roof')
    for v in (-4.2,-1.4,1.4,4.2): s.column(-6.9,v,0.4,3.5,0.13)
    s.rail(((-6.9,-4.4),(-6.9,4.4)),0.4,1.3,n=12)
    s.chimney(-3.6,0,8.6,10.2,0.8); s.chimney(3.6,0,8.6,10.2,0.8)
    s.steps(F,0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 9.4m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF / substitute noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
