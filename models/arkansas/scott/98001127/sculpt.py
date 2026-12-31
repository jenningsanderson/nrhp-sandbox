#!/usr/bin/env python3
"""Forrester, C.E., House (98001127), 140 Danville Rd., Waldron.
Evidence: 1896 two-story weatherboard I-house with one-story vernacular east wing (T-plan), brick/stone piers, composition shingle gable roofs, wide frieze under boxed eaves, 2/2 double-hung windows with drip molds. Southern/front elevation faces Danville Road: pair of 2/2 windows, Craftsman porch abutting I-house and east wing, full-length one-story dropped-roof porch on battered posts over east wing, four concrete steps. Western elevation five-ranked with full-height gable-roofed porch on four square posts, central one-light door flanked by windows, three windows second level under porch roof, square one-light window in pediment. East wing gable end two windows; north rear four windows and gable stoop. Brick chimney in north view photo. Photos: west, east, north elevations viewed; Photos PDF placeholder.
MATCH: Identity_held, wrong nearest rejected: nearest f42d9c4b rectangle 160 m2 score 30.8 dist 9.2 m does not match T-plan; chosen 43ab9525 score 19.7 dist 20.3 m area 248 m2 has T-shaped outline (west main block, east wing, north projection) matching nomination plan - shape convergence. Margin/identity flagged for judge/coordinator.
Frame: u width 17.2 m at 0.0 deg, v depth 19.7 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001127"; NAME="Forrester, C.E., House"; GERS="43ab9525-a1bd-4666-9286-79288417b292"
ANG=0.0; EAVE=6.4; TOTAL=8.8; W=17.2; D=19.7
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.5, 0.38, 0.3, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.0844787,34.8989048)
FOOTPRINTS=[{'gersId': '43ab9525-a1bd-4666-9286-79288417b292', 'version': 4, 'outline': [[-94.0843857, 34.8988556], [-94.0843859, 34.8989207], [-94.0844583, 34.8989205], [-94.0844585, 34.8989843], [-94.0845282, 34.8989842], [-94.0845282, 34.8989578], [-94.0845738, 34.8989577], [-94.0845733, 34.8988059], [-94.0844473, 34.8988062], [-94.0844474, 34.8988555], [-94.0843857, 34.8988556]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000001704793668557c0c9e946b30d734140962f1e94668557c0451960d50f7341400c18c9c3678557c01c9ab2d30f734140a1d79fc4678557c0090fe4ea11734140bea5f7e8688557c0744f0dea11734140bea5f7e8688557c0f7bd970c117341404d463aa8698557c062fec00b11734140596721a6698557c0d6f95c120c73414012efa595678557c09538e1140c734140dd4e1196678557c0352a70b20d73414001704793668557c0c9e946b30d734140",-94.0844787,34.8989048)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.6,2.9,-10.9,5.8,0,EAVE)
    s.roof_gable(-8.6,2.9,-10.9,5.8,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(2.9,8.5,-5.5,1.8,0,3.3)
    s.roof_gable(2.9,8.5,-5.5,1.8,3.3,5.4,axis='u',over=0.3)
    s.walls(-4.5,1.8,5.8,8.8,0,3.2)
    s.roof_shed_v(-4.5,1.8,5.8,8.8,3.5,3.0,over=0.2)
    # Stage 2: openings/features
    SF=((-8.6,-10.9),(2.9,-10.9)); s.win(SF,0.35,1.0,1.1,2.9); s.win(SF,0.65,1.0,1.1,2.9)
    for t in (0.25,0.5,0.75): s.win(SF,t,1.0,4.4,6.1)
    WF=((-8.6,5.8),(-8.6,-10.9)); s.win(WF,0.5,1.1,0.2,2.6,'door')
    for t in (0.28,0.72): s.win(WF,t,1.0,1.1,2.9)
    for t in (0.3,0.5,0.7): s.win(WF,t,1.0,4.4,6.1)
    EF=((8.5,1.8),(8.5,-5.5)); s.win(EF,0.3,1.0,1.0,2.6); s.win(EF,0.7,1.0,1.0,2.6)
    s.win(((2.9,-5.5),(8.5,-5.5)),0.5,1.1,0.15,2.45,'door')
    NF=((2.9,5.8),(-8.6,5.8))
    for t in (0.2,0.45,0.7,0.9): s.win(NF,t,1.0,1.1,2.9)
    # Stage 3: materials/refinement
    s.box(-10.3,-8.6,-4.6,1.2,0.3,0.5,mat='trim')
    for v in (-4.3,-2.4,-0.5,1.0): s.column(-10.1,v,0.5,6.2,0.11)
    s.roof_gable(-10.4,-8.5,-4.8,1.4,6.2,8.0,axis='u',over=0.2)
    s.box(2.9,8.5,-7.3,-5.5,0.25,0.42,mat='trim')
    for u in (3.4,5.0,6.6,8.1): s.column(u,-7.1,0.42,2.9,0.10)
    s.roof_shed_v(2.9,8.5,-7.4,-5.4,2.75,3.25,over=0.2)
    s.chimney(0.5,3.8,7.4,9.4,0.7,mat='accent')
    s.steps(((2.9,-7.3),(8.5,-7.3)),0.5,w=2.0,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m/ridge 8.8 m main I-house, east wing eave 3.3 m, from two-story/one-story forms and photos.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
