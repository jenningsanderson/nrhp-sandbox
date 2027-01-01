#!/usr/bin/env python3
"""Stubbins, George E., House, 248 1st Ave. SW Britt (99000453). Evidence: 1886, 2-storey frame Queen Anne/Stick/Eastlake with Gothic influences; irregular hip roof, oversized two-storey canted bay on a 45-degree axis with smaller rectangular bay, front porch with sawed-work Eastlake detailing, original cedar siding, asphalt roof, stone foundation; corner oriel with bubble/bulls-eye stained glass, decorated vergeboards. SE corner tower removed in 1940s and part of wrap-around porch in late 1930s -- neither modelled. Photos: south side (canted bay, porch), north side, front facing east, back facing west. Match: Index match retained: `d5fd5e4c` (150.3 m2, OSM+ML, 2.6 m from NRHP point) irregular outline with SE canted-bay point and NE notch matches house+porch north of 1st Ave. SW (City Park across street south, per nomination sketch). **footprintProblem: none**; sculptor footprint-fit estimate 3.5/5. Anchor unverified. Anchor = footprint ring vertex-mean, unverified. Stage-5 judge fix applied; held pending independent re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'd5fd5e4c-5419-43b1-be3b-2af75e7a5e1a', 'version': 2, 'outline': [[-93.8033266, 43.0947115], [-93.803443, 43.0947107], [-93.8034426, 43.0946771], [-93.8034927, 43.0946768], [-93.803492, 43.0946216], [-93.803371, 43.0946226], [-93.8033389, 43.0945952], [-93.8032898, 43.0946229], [-93.8032907, 43.0946937], [-93.8033264, 43.0946935], [-93.8033266, 43.0947115]]},
]
import math, sys
from pathlib import Path
REF="99000453"; NAME='Stubbins, George E., House'; GERS="d5fd5e4c-5419-43b1-be3b-2af75e7a5e1a"
ANG=0; EAVE=7.2; TOTAL=10.4
WALL=[0.58, 0.6, 0.52, 1]; ROOF=[0.26, 0.24, 0.23, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-93.80338137, 43.09466256); CENTER=(-0.8, 0.45)
WKB="0103000000010000000b00000071c0f8b3697357c00e87a5811f8c4540cf4c309c6b7357c0678aef7a1f8c4540a5cd829a6b7357c00e1714611e8c4540c944a56c6c7357c050d88f5e1e8c454040a6b5696c7357c063bf828f1c8c454082e3326e6a7357c0333be6971c8c4540b2c68fe7697357c0e62d0db21b8c4540770d9f19697357c0f1796a9a1c8c4540956b651d697357c0915154ec1e8c4540dc0022b3697357c067d2a6ea1e8c454071c0f8b3697357c00e87a5811f8c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT / "pipeline")); sys.path.insert(0,str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-9.0,4.45,-4.5,5.4,0,EAVE)  # main west block
    s.walls(4.45,7.4,-4.4,3.44,0,EAVE)  # east front block (NE notch in outline kept)
    s.roof_hip(-9.0,7.4,-4.5,5.4,EAVE,10.25,inset=4.2,over=0.45)  # irregular hip
    s.roof_gable(3.2,7.7,-3.4,3.44,EAVE,10.35,axis="u",over=0.35)  # east front cross-gable (stage-5: raised volume)
    s.roof_gable(-1.2,4.6,-4.85,1.2,EAVE,10.2,axis="v",over=0.35)  # south cross-gable (stage-5)
    s.walls(7.4,7.72,-2.2,2.2,EAVE,7.85)  # projecting east gable wall under vergeboard
    s.walls(-0.2,3.6,-4.85,-4.5,EAVE,7.85)  # projecting south gable wall
    s.pyramid(3.5,-5.55,3.05,1.3,6.7,7.95,mat="roof")  # hipped cap over canted bay (stage-5)
    s.box(7.4,8.3,2.15,3.44,4.05,6.9,mat="wall")  # corner oriel, NE (stage-5)
    s.pyramid(7.85,2.8,0.62,0.82,6.9,7.75,mat="roof")
    s.prism([(0.8,-4.4),(2.2,-6.7),(4.8,-6.7),(7.4,-4.4)],0,6.7,mat="wall",cap="roof")  # 2-storey canted bay, south
    s.box(7.4,9.35,-4.4,0.6,0,0.55,mat="trim")  # Eastlake front porch deck, SE
    s.roof_shed_u(7.25,9.55,-4.6,0.8,4.35,3.75,over=0.18)  # porch roof (SE tower removed 1940s: none modelled)
def openings(s):
    E=((7.4,-4.4),(7.4,3.44)); S=((7.4,-4.5),(-9.0,-4.5))
    N=((-9.0,5.4),(4.45,5.4)); W=((-9.0,5.4),(-9.0,-4.5))
    s.win(E,(1.7+4.4)/7.84,1.25,0.55,3.3,kind="door")  # front door, east
    for v in (-2.6,2.9):
        t=(v+4.4)/7.84; s.win(E,t,1.15,1.0,3.4); s.win(E,t,1.15,4.3,6.7)
    s.win(E,(0.2+4.4)/7.84,1.0,4.3,6.7)
    for u in (-7.2,-4.6,-2.0):  # south wall west of canted bay
        t=(7.4-u)/16.4; s.win(S,t,1.1,1.0,3.4); s.win(S,t,1.1,4.3,6.7)
    for seg in (((0.8,-4.4),(2.2,-6.7)),((2.2,-6.7),(4.8,-6.7)),((4.8,-6.7),(7.4,-4.4))):
        s.win(seg,0.5,1.05,0.95,3.45); s.win(seg,0.5,1.05,4.25,6.55)  # bay sash, bulls-eye glass noted
    for u in (-7.0,-4.2,-1.4,1.6):
        t=(u+9.0)/13.45; s.win(N,t,1.1,1.0,3.4); s.win(N,t,1.1,4.3,6.7)
    for v in (-2.2,1.2):
        t=(5.4-v)/9.9; s.win(W,t,1.1,1.0,3.4); s.win(W,t,1.1,4.3,6.7)
    for v in (-4.15,-3.0,-1.9,-0.75,0.35):  # porch turned posts (stage-5: denser Eastlake porch)
        s.column(9.15,v,0.55,3.75,r=0.17)
        s.box(8.98,9.32,v-0.17,v+0.17,3.3,3.72,mat="trim")  # post capitals
    s.rail(((9.3,-4.35),(9.3,0.55)),0.55,1.5,n=21)  # spindle rail
    s.brackets(((9.35,-4.5),(9.35,0.7)),3.72,n=15)  # sawn Eastlake brackets
    s.box(9.18,9.42,-4.55,0.75,3.55,3.78,mat="trim")  # porch frieze / sawed-work band
    s.win(((7.72,2.2),(7.72,-2.2)),0.5,0.9,7.85,9.35,kind="arch")  # east gable attic sash
    s.win(((3.6,-4.85),(-0.2,-4.85)),0.5,0.9,7.85,9.2,kind="arch")  # south gable attic sash
    s.win(((8.3,3.44),(8.3,2.15)),0.5,0.72,4.55,6.35,kind="disc")  # oriel bulls-eye glass
    s.brackets(((8.32,2.1),(8.32,3.5)),4.05,n=4)  # oriel brackets
    s.cone(7.85,0.02,0.13,10.3,10.85,mat="trim",seg=8)  # cross-gable finials (photo; not removed SE tower)
    s.cone(1.7,-5.0,0.13,10.15,10.7,mat="trim",seg=8)
    s.steps(((9.35,0.6),(9.35,-4.4)),0.22,w=1.7,top=0.55,n=3)
def refinement(s):
    s.band(-9.0,7.4,-4.5,5.4,0,0.6,mat="trim",off=0.09)  # stone foundation
    s.band(-9.0,7.4,-4.5,5.4,3.65,3.92,off=0.08)  # Stick belt course
    s.band(-9.0,7.4,-4.5,5.4,EAVE-0.32,EAVE,off=0.13)  # decorated vergeboard/frieze line
    for u,v in ((-9.0,-4.5),(-9.0,5.4),(7.4,-4.4),(7.4,3.44)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,EAVE,mat="trim")  # corner boards
    s.band(0.8,7.4,-6.7,-4.4,6.7,7.0,off=0.1)  # bracketed bay cap
    s.band(0.8,7.4,-6.7,-4.4,3.58,3.86,off=0.1)  # canted-bay belt course (stage-5)
    for u,v in ((2.2,-6.7),(4.8,-6.7),(0.8,-4.4),(7.4,-4.4)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,6.7,mat="trim")  # bay corner boards
    for i in range(7):  # stepped vergeboards, east + south gable faces (stage-5)
        s.box(7.72,7.9,-2.2+i*0.36,-1.86+i*0.36,7.85+i*0.34,8.12+i*0.34,mat="trim")
        s.box(7.72,7.9,2.2-(i+1)*0.36,2.2-i*0.36,7.85+i*0.34,8.12+i*0.34,mat="trim")
        s.box(-0.2+i*0.3,0.08+i*0.3,-5.03,-4.85,7.85+i*0.32,8.1+i*0.32,mat="trim")
        s.box(3.6-(i+1)*0.3,3.6-i*0.3,-5.03,-4.85,7.85+i*0.32,8.1+i*0.32,mat="trim")
    s.chimney(-2.5,1.8,9.2,10.9,w=0.75)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(*CENTER)  # outward-normal reference = building centre
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 fix (cross-gables/vergeboards, canted bay, Eastlake porch, oriel) held pending re-judge; Eastlake porch ornament simplified to posts/brackets/rail; SE tower and part of wrap porch removed (not modelled).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
