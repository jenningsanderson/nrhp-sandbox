#!/usr/bin/env python3
"""Mays, James Henry and Ida Owen, House (92001412), Along N bank of Snake R., 1.2 mi. W of Niagara Springs, Wendell.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1920/1924 1.5-story Bungalow/Craftsman with Classical Revival clustered porch columns, moderately pitched hipped roof with coursed wood shingles, random-coursed uncut basalt foundation/walls, full-length open wrap-around porch south+west (~6 ft, low basalt outer wall capped cement, clusters of 1-3 Tuscan wood columns), full-length enclosed east porch, rectangular 4x2 plan, shed dormers north/east/south (south pair flanking cross gable, each 3 windows casement/awning/casement; east dormer 3 windows; north dormer clapboarded with shuttered window), south and west cross gables clapboarded with diamond single-pane window near apex, north lean-to at west end, south two doors (center main + east to enclosed porch) with double-hung windows, west secondary door flanked by windows, wood lintels/cement sills, white-painted wood with dark brown trim. Photos viewed: SE, NE and W/SW views showing cross gables, diamond windows, clustered columns, basalt porch wall.
MATCH: Top candidate score 38.5, dist 1.5 m, area 293.2 m2; 21.67x13.5 m outline includes wrap porch and enclosed east porch, modelled inside footprint. Front (south) at +v on footprint long axis (u at 166.1 deg, west at +u). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.67m at 166.1deg, v depth 13.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001412"; NAME="Mays, James Henry and Ida Owen, House"; GERS="5b69a634-9d4f-4e1e-825d-5ee11668557a"
ANG=166.1; EAVE=3.6; TOTAL=6.3; W=21.67; D=13.5
WALL=[0.3, 0.26, 0.23, 1]; ROOF=[0.36, 0.3, 0.25, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-114.697115,42.66567125)
FOOTPRINTS=[
 {'gersId': '5b69a634-9d4f-4e1e-825d-5ee11668557a', 'version': 4, 'outline': [[-114.697007, 42.665588], [-114.696966, 42.665707], [-114.697223, 42.665754], [-114.697264, 42.665636], [-114.697007, 42.665588]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000051853fc39bac5cc0164ed2fc31554540221b48179bac5cc0f0db10e33555454037c1374d9fac5cc03197546d37554540672b2ff99fac5cc02785798f3355454051853fc39bac5cc0164ed2fc31554540",-114.697115,42.66567125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.0,9.0,-D2,4.9,0,EAVE)  # main basalt block; south front at +v, west at +u
    s.roof_hip(-9.0,9.0,-D2,4.9,EAVE,TOTAL,4.6,over=0.45)
    s.walls(-W2,-9.0,-D2,4.9,0,3.1,mat='trim')  # enclosed east porch (-u)
    s.roof_shed_u(-W2,-9.0,-D2,4.9,3.45,3.1,over=0.25)
    s.walls(7.2,9.0,-D2,-4.6,0,2.7,mat='trim')  # north lean-to, west end
    s.roof_shed_v(7.2,9.0,-D2,-4.6,2.55,3.05,over=0.2)
    s.band(-9.0,9.0,4.9,D2,0,0.95,mat='wall',off=0.05)  # low basalt porch wall, south
    s.band(9.0,W2,-D2,D2,0,0.95,mat='wall',off=0.05)  # low basalt porch wall, west
    s.box(-9.2,W2,4.75,D2,3.25,3.48,mat='roof')  # south porch roof
    s.box(8.85,W2,-D2,4.9,3.25,3.48,mat='roof')  # west porch roof
    F=((-9.0,4.9),(9.0,4.9)); Bk=((9.0,-D2),(-9.0,-D2)); Wf=((9.0,4.9),(9.0,-D2))
    s.win(F,0.5,1.15,0.15,2.55,'door')  # south main entry, center
    s.win(F,0.16,1.1,0.15,2.55,'door')  # south door to enclosed east porch
    for u in (-6.4,-3.2,3.2): s.win(F,(u+9.0)/18.0,1.05,1.05,2.7)
    s.win(Wf,0.5,1.1,0.15,2.55,'door')  # west secondary entry
    s.win(Wf,0.24,1.0,1.05,2.7); s.win(Wf,0.76,1.0,1.05,2.7)
    s.win(Bk,0.5,1.0,1.2,2.6); s.win(Bk,0.16,1.0,1.05,2.7)  # north fixed + double-hung
    s.win(((-W2,4.9),(-W2,-D2)),0.35,1.0,1.05,2.55); s.win(((-W2,4.9),(-W2,-D2)),0.7,1.0,1.05,2.55)
    for u in (-8.6,-5.4,-2.2,2.2,5.4,8.6):  # clustered Tuscan porch columns, south
        s.column(u,6.35,0.95,3.25,0.13)
        if abs(u) in (2.2,8.6): s.column(u+0.42,6.35,0.95,3.25,0.13)
    for v in (-5.6,-2.4,0.8,4.0):  # west porch columns
        s.column(10.35,v,0.95,3.25,0.13); s.column(10.35,v+0.42,0.95,3.25,0.13)
    s.roof_gable(-2.1,2.1,1.2,D2,3.45,5.35,axis='v',over=0.3)  # south cross gable over entry
    s.walls(-2.1,2.1,4.9,D2,3.45,4.55,mat='trim',sides='N')
    s.win(((-2.1,D2),(2.1,D2)),0.5,0.85,4.35,5.2,'disc')  # diamond window (disc approx.)
    s.roof_gable(6.6,W2,-2.1,2.1,3.45,5.35,axis='u',over=0.3)  # west cross gable
    s.walls(9.0,W2,-2.1,2.1,3.45,4.55,mat='trim',sides='E')
    s.win(((W2,-2.1),(W2,2.1)),0.5,0.85,4.35,5.2,'disc')
    for u in (-5.6,5.6):  # south shed dormers flanking cross gable, 3 windows each
        s.walls(u-1.7,u+1.7,2.9,4.95,3.55,4.85,mat='trim')
        s.roof_shed_v(u-1.7,u+1.7,2.9,4.95,5.15,4.8,over=0.2)
        for t in (0.22,0.5,0.78): s.win(((u-1.7,4.95),(u+1.7,4.95)),t,0.8,3.85,4.65)
    s.walls(-9.05,-7.6,-1.7,1.7,3.55,4.85,mat='trim')  # east shed dormer, 3 windows
    s.roof_shed_u(-9.05,-7.6,-1.7,1.7,4.8,5.15,over=0.2)
    for t in (0.22,0.5,0.78): s.win(((-9.05,-1.7),(-9.05,1.7)),t,0.8,3.85,4.65)
    s.walls(-1.5,1.5,-D2,-4.7,3.55,4.85,mat='trim')  # north dormer, clapboarded
    s.roof_shed_v(-1.5,1.5,-D2,-4.7,4.8,5.15,over=0.2)
    s.win(((1.5,-D2),(-1.5,-D2)),0.5,0.9,3.9,4.7)
    s.chimney(-4.2,-1.2,5.2,6.85,w=0.8,mat='wall')
    s.steps(((-9.0,D2),(9.0,D2)),0.5,w=2.2,top=0.95,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.3m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
