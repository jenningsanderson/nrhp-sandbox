#!/usr/bin/env python3
"""Eastman, William K., House (01000629), 100 Main St., Conway.
Evidence: text+photos. South-facing 2.5-story side-gable I-house c1818/c1849, 5-bay main block, center recessed entry with sidelights and Queen Anne hip-roof entry porch (turned posts/brackets), 2/1 sash with louvered blinds, attic 6/6, rear 1.5-story full-width shed element, 2-story gable-front ell at NE corner with west-bay entry, east 3-sided hip-roof bay, 2 second-story + 1 gable window, east door with gabled porch, mid-20c single-cell addition east of ell rear. Granite foundation, clapboard, metal gable roofs. Photos 1/3/5 viewed: white walls, dark shutters, gray metal roof, two brick chimneys.
MATCH confident: e333b387-e8f4-4bb6-86a7-6f46ab6aa3b4 v4 score 37.9 dist 2.1m area 194.6m2 name=None evidence=['dist 2.1m']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.12255249299994, 43.97875203000007].
Frame: u at 0deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="01000629"; NAME="Eastman, William K., House"; GERS="e333b387-e8f4-4bb6-86a7-6f46ab6aa3b4"
ANG=0; EAVE=6.4; TOTAL=8.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.122475, 43.97885136)
FOOTPRINTS=[{'gersId': 'e333b387-e8f4-4bb6-86a7-6f46ab6aa3b4', 'version': 4, 'outline': [[-71.1224903, 43.9788302], [-71.1226297, 43.9788311], [-71.1226304, 43.9787712], [-71.1224668, 43.9787702], [-71.1224665, 43.9787992], [-71.1224102, 43.9787989], [-71.1224089, 43.9789108], [-71.1223794, 43.9789106], [-71.1223789, 43.9789454], [-71.1224889, 43.978946], [-71.1224903, 43.9788302]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000f1248ee1d6c751c027abd84e4afd45402cc13d2ad9c751c0636765564afd4540b55f2d2dd9c751c02222eb5f48fd45402136fd7ed6c751c052a6875748fd4540c216bb7dd6c751c0ecaccc4a49fd4540996c9791d5c751c02e6e484849fd4540518f238cd5c751c0c1d9f7f24cfd4540102d6810d5c751c0975a4af14cfd45401c4e4f0ed5c751c0eac836154efd4540dfe7aedbd6c751c067463f1a4efd4540f1248ee1d6c751c027abd84e4afd4540",-71.122475,43.97885136)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-12.2,0.5,-8.8,-2.6,0,6.4)  # main block, south front v=-8.8
    s.roof_gable(-12.2,0.5,-8.8,-2.6,6.4,8.6,axis='u',over=0.35)
    s.walls(-12.2,-0.9,-2.6,-0.7,0,3.4)  # rear shed element, deepened stage5 (was compressed strip)
    s.roof_shed_v(-12.2,-0.9,-2.6,-0.7,4.7,3.5,over=0.15)
    s.walls(0.2,5.2,-5.6,6.4,0,6.0)  # NE gable-front ell, overlaps main block (stage5: no gap)
    s.roof_gable(0.2,5.2,-5.6,6.4,6.0,8.1,axis='v',over=0.3)
    s.walls(4.9,7.6,6.1,10.3,0,3.2)  # single-cell rear addition, overlaps ell corner (stage5: no gap)
    s.roof_gable(4.9,7.6,6.1,10.3,3.2,4.6,axis='v',over=0.25)

    F=((-12.2,-8.8),(0.5,-8.8)); EF=((0.2,-5.6),(5.2,-5.6))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.9,1.1,3.3); s.win(F,t,0.9,3.9,5.9)
    s.win(F,0.5,1.15,0.7,3.2,'door')
    for t in (0.44,0.56): s.win(F,t,0.35,1.2,2.9)  # sidelights
    s.win(EF,0.25,1.05,0.6,3.0,'door')
    for t in (0.3,0.72): s.win(EF,t,0.85,3.8,5.7)
    s.win(EF,0.5,0.7,6.5,7.7)  # gable 6/6
    W=((-12.2,-2.6),(-12.2,-8.8)); E=((5.2,-5.6),(5.2,6.4))
    for t in (0.3,0.7):
        s.win(W,t,0.85,1.2,3.2); s.win(W,t,0.85,3.9,5.8)
    s.win(W,0.5,0.7,6.6,7.7)
    for t in (0.18,0.45,0.78): s.win(E,t,0.85,1.2,3.2); s.win(E,t,0.85,3.8,5.7)
    s.win(E,0.62,1.0,0.6,2.9,'door')  # east ell door
    Bk=((-0.9,-0.7),(-12.2,-0.7))  # rear shed north face
    for t in (0.2,0.42,0.64,0.86): s.win(Bk,t,0.85,1.1,3.0)

    # stage5: truly 3-sided bay (angled cheeks + flat front), hip cap to a short ridge
    BAY=[(3.25,-5.55),(5.15,-5.55),(4.78,-6.55),(3.62,-6.55)]
    s.prism(BAY,0.5,3.6)
    for a,b in ((BAY[3],BAY[2]),(BAY[2],BAY[1]),(BAY[0],BAY[3])):
        s.B.g.quad('roof',P(s.T(*a),3.6),P(s.T(*b),3.6),P(s.T(4.45,-5.95),4.4),P(s.T(3.95,-5.95),4.4))
        s.win((a,b),0.5,0.62,1.1,3.2)  # one regular sash per bay face
    s.box(-7.6,-4.2,-9.9,-8.8,3.35,3.55,mat='trim')  # Queen Anne entry porch roof
    s.roof_hip(-7.6,-4.2,-9.9,-8.8,3.55,4.25,1.2,over=0.1)
    for u in (-7.4,-4.4): s.column(u,-9.7,0.7,3.35,0.09)
    s.brackets(((-7.6,-9.85),(-4.2,-9.85)),3.35,n=6)
    s.rail(((-7.4,-9.7),(-6.6,-9.7)),0.7,1.5,n=4); s.rail(((-5.2,-9.7),(-4.4,-9.7)),0.7,1.5,n=4)
    s.steps(((-12.2,-9.9),(0.5,-9.9)),0.5,w=1.8,top=0.7,n=3)
    s.box(5.2,6.1,0.8,2.4,2.9,3.1,mat='trim')  # east gabled porch slab
    s.chimney(-9.0,-5.7,7.2,9.3,0.8,mat='accent'); s.chimney(-2.5,-5.7,7.2,9.3,0.8,mat='accent')
    s.band(-12.2,0.5,-8.8,-2.6,0,0.65,mat='accent',off=0.05)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from 2.5-story form + photo proportion.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
