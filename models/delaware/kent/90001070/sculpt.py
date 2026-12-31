#!/usr/bin/env python3
"""Saxton United Methodist Church (Jct. of Main and Church Sts., Bowers).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1879 (moved 1893) long narrow one-story gable-front Gothic frame church 40'5 x 24'5 (12.3x7.4m), steep asphalt gable, pyramidal asphalt-shingled bell cupola with modillions/jigsawn bracketing at east/front end, round multi-light window above narthex, board-and-batten with decorative arch pattern on front gable, 9' wide gable apse projecting ~3' at west end with stained-glass west window, gable double-door narthex ~6' deep x 8'4 wide at east end, four 3/2 lancet windows each side, cement-block exterior chimney on south eave wall. MATCH REASSIGNED: top candidate a4a4f8b1 is the neighbouring house west; chosen 2f900229 (score 33.8, dist 6.2m, 116.8m2 ML square) contains the church's exact published location (39.05837,-75.403343) at SW corner of Main/Church; ML square approximates the rotated 12.3x7.4m rectangle, nave modelled to documented dims inside it, front +u (southeast). Anchor unverified, footprintProblem merged/approximate ML square.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001070"; NAME='Saxton United Methodist Church'; GERS="2f900229-48fd-4841-9e6c-2eced41e1126"
ANG=-45; EAVE=3.6; TOTAL=11.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.34, 0.38, 0.4, 1]; TEXTURE="board-and-batten"
ANCHOR=(-75.40336718, 39.05837622)
FOOTPRINTS=[
 {'gersId': '2f900229-48fd-4841-9e6c-2eced41e1126', 'version': 4, 'outline': [[-75.4033873, 39.0584325], [-75.4034542, 39.058377], [-75.403337, 39.0582918], [-75.4032701, 39.0583473], [-75.4033873, 39.0584325]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000cb47f718d1d952c0034356b77a874340c49b9031d2d952c057ebc4e5788743401211fe45d0d952c0ff4f0f1b7687434019bd642dcfd952c0aba7a0ec77874340cb47f718d1d952c0034356b77a874340",-75.40336718,39.05837622)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.4,8.3,-4.7,2.9,0,0.3,mat='trim')
    s.walls(-4.2,6.0,-4.6,2.8,0,3.6)  # nave 10.2x7.4m; documented 12.3m incl apse/narthex
    s.roof_gable(-4.2,6.0,-4.6,2.8,3.6,7.0,axis="u",over=0.35)
    s.walls(6.0,8.2,-2.4,0.6,0,2.7)  # east narthex
    s.roof_gable(6.0,8.2,-2.4,0.6,2.7,4.3,axis="u",over=0.25)
    s.walls(-5.3,-4.2,-2.3,0.5,0,2.9)  # west apse
    s.roof_gable(-5.3,-4.2,-2.3,0.5,2.9,4.6,axis="u",over=0.2)
    s.box(4.55,6.05,-1.65,-0.15,6.3,7.05,mat='roof')  # cupola skirt/base astride ridge, front end
    s.walls(4.75,5.85,-1.45,-0.35,7.05,9.0)  # tall narrow belfry, clear of the nave roof (Photos pp.1,3)
    s.box(4.62,5.98,-1.58,-0.22,8.95,9.18,mat='trim')  # belfry cornice under cap
    s.pyramid(5.3,-0.9,0.88,0.88,9.18,11.6)  # steep pyramidal cap
def openings(s):
    for u in (-3.0,-0.6,1.8,4.2):  # four lancets each side
        s.win(((u-0.4,-4.6),(u+0.4,-4.6)),0.5,0.75,1.0,3.1,"gothic")
        s.win(((u+0.4,2.8),(u-0.4,2.8)),0.5,0.75,1.0,3.1,"gothic")
    s.win(((8.2,-1.7),(8.2,-0.1)),0.5,1.5,0.3,2.5,"gothic")  # double doors, pointed arch
    s.win(((6.0,-1.5),(6.0,-0.3)),0.5,0.9,4.9,5.9,"disc")  # round window above narthex
    s.win(((6.0,-3.9),(6.0,-3.0)),0.5,0.7,1.0,3.0,"gothic"); s.win(((6.0,1.2),(6.0,2.1)),0.5,0.7,1.0,3.0,"gothic")
    s.win(((-5.3,-1.5),(-5.3,-0.3)),0.5,1.0,1.0,2.7,"gothic")  # apse stained glass
    s.win(((-4.8,-2.3),(-4.4,-2.3)),0.5,0.55,1.1,2.6); s.win(((-4.4,0.5),(-4.8,0.5)),0.5,0.55,1.1,2.6)
    for seg in (((4.75,-1.45),(5.85,-1.45))),(((5.85,-0.35),(4.75,-0.35))),(((5.85,-1.45),(5.85,-0.35))),(((4.75,-0.35),(4.75,-1.45))):
        s.win(seg,0.5,0.62,7.3,8.8,"gothic")  # tall belfry lancets
    s.steps(((8.2,-1.7),(8.2,-0.1)),0.5,w=1.7,top=0.3,n=2)
def refine(s):
    s.chimney(-2.2,-4.75,0,5.2,w=0.65,mat='trim')  # cement-block exterior chimney, south eave wall
    s.band(-4.2,6.0,-4.6,2.8,3.38,3.6,mat='trim',off=0.07)  # moulded box cornice
    for seg in [((4.6,-1.6),(6.0,-1.6)),((6.0,-0.2),(4.6,-0.2)),((6.0,-1.6),(6.0,-0.2)),((4.6,-0.2),(4.6,-1.6))]:
        s.brackets(seg,7.05,n=5)  # cupola modillions/jigsawn bracketing, all sides
    for u in (-3.6,-2.4,-1.2,0.0,1.2,2.4,3.6,4.8):  # board-and-batten battens, side walls
        s.box(u-0.05,u+0.05,-4.68,-4.58,0.3,3.5,mat='trim'); s.box(u-0.05,u+0.05,2.78,2.88,0.3,3.5,mat='trim')
    for v in (-3.9,-3.0,-2.1,-0.9,0.3,1.2,2.1):  # decorative battens on front gable, tops follow roof slope
        top=7.0-abs(v+0.9)*(3.4/3.7)-0.25
        s.box(5.98,6.08,v-0.05,v+0.05,3.6,top,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 7.0m steep gable (Photos), cupola belfry to 9.0m, steep pyramidal cap 11.6m (stage-5, Photos pp.1,3 proportions); Overture height 3.99m is eave-ish, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
