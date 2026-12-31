#!/usr/bin/env python3
"""Stone Row, Old (97001162), Middlebury, Addison County, VT.
Evidence: Old Stone Row Middlebury College: three limestone four-story gable-roofed buildings; Old Chapel 1835-36 centre, gable-front, triangular front-step projection, three-stage bell tower classical (Sec.7).
Evidence: Painter Hall 1812-16 and Starr Hall 1860-61 flank as dormitories, rectangular mill-like plans, slate roofs, Starr twin gabled wall dormers with oculi.
Evidence: Chosen named Old Chapel footprint modelled only; Starr/Painter separate named footprints not modelled.
Match: confident by name (named Old Chapel, score 28.7 weak, 0.0m). Chosen e6562974-c443-4d86-a971-c0f341413c7c score 14.0 dist 26.0m.
Footprint problem: complex: Old Chapel only; Starr/Painter Halls separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -3.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="97001162"; NAME='Stone Row, Old'; GERS="e6562974-c443-4d86-a971-c0f341413c7c"
ANG=-3.1; EAVE=13.6; TOTAL=27.5
WALL=[0.58, 0.56, 0.5]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="ashlar"
ANCHOR=(-73.17602955, 44.00909696666667)
FOOTPRINTS=[
 {'gersId': 'e6562974-c443-4d86-a971-c0f341413c7c', 'version': 1, 'outline': [[-73.1761837, 44.0091161], [-73.1761907, 44.0090231], [-73.1758804, 44.0090111], [-73.1758746, 44.0090881], [-73.1758688, 44.0091657], [-73.1761791, 44.0091777], [-73.1761837, 44.0091161]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a665ff97464b52c0fcae63b72a01464000975bb5464b52c04bb43fab270146407980dd9f414b52c087e69546270146409dcc8987414b52c0322482cc29014640c118366f414b52c05adf76572c014640472fb484464b52c01fad20bc2c014640a665ff97464b52c0fcae63b72a014640",-73.17602955,44.00909696666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.5,8.5,-6.5,6.5,0,13.6)  # stage-5: Old Chapel only, not whole Stone Row
    s.roof_gable(-8.5,8.5,-6.5,6.5,13.6,17.2,axis='u')
    # stage-2 identity/openings
    W(((-8.5,-6.5),(8.5,-6.5)),[0.2, 0.5, 0.8],1.05,1.2,3.4,'rect')
    W(((8.5,6.5),(-8.5,6.5)),[0.2, 0.5, 0.8],1.05,1.2,3.4,'rect')
    W(((-8.5,6.5),(-8.5,-6.5)),[0.167, 0.5, 0.833],1.05,1.2,3.4,'rect')
    W(((8.5,-6.5),(8.5,6.5)),[0.167, 0.5, 0.833],1.05,1.2,3.4,'rect')
    W(((-8.5,-6.5),(8.5,-6.5)),[0.2, 0.5, 0.8],1.05,4.6,6.8,'rect')
    W(((8.5,6.5),(-8.5,6.5)),[0.2, 0.5, 0.8],1.05,4.6,6.8,'rect')
    W(((-8.5,6.5),(-8.5,-6.5)),[0.167, 0.5, 0.833],1.05,4.6,6.8,'rect')
    W(((8.5,-6.5),(8.5,6.5)),[0.167, 0.5, 0.833],1.05,4.6,6.8,'rect')
    W(((-8.5,-6.5),(8.5,-6.5)),[0.2, 0.5, 0.8],1.05,8.0,10.2,'rect')
    W(((8.5,6.5),(-8.5,6.5)),[0.2, 0.5, 0.8],1.05,8.0,10.2,'rect')
    W(((-8.5,6.5),(-8.5,-6.5)),[0.167, 0.5, 0.833],1.05,8.0,10.2,'rect')
    W(((8.5,-6.5),(8.5,6.5)),[0.167, 0.5, 0.833],1.05,8.0,10.2,'rect')
    W(((-8.5,-6.5),(8.5,-6.5)),[0.2, 0.5, 0.8],1.05,11.4,13.2,'rect')
    W(((8.5,6.5),(-8.5,6.5)),[0.2, 0.5, 0.8],1.05,11.4,13.2,'rect')
    W(((-8.5,6.5),(-8.5,-6.5)),[0.167, 0.5, 0.833],1.05,11.4,13.2,'rect')
    W(((8.5,-6.5),(8.5,6.5)),[0.167, 0.5, 0.833],1.05,11.4,13.2,'rect')
    s.win(((-8.5,-6.5),(8.5,-6.5)),0.5,1.35,0.2,2.9,'door')
    s.box(-2.6,2.6,-6.5,-4.2,13.4,18.6,mat='wall'); s.box(-2.1,2.1,-6.2,-4.5,18.6,22.6,mat='trim')
    s.win(((-2.1,-6.2),(2.1,-6.2)),0.5,1.9,19.2,22.0,'arch'); s.box(-1.7,1.7,-6.0,-4.7,22.6,25.2,mat='trim')
    s.pyramid(0,-5.35,1.9,0.85,25.2,27.5,mat='roof')
    # stage-5: flanking dormitory porches removed with the Stone Row length
    # stage-3 materials/refinement
    for z in (3.9,7.3,10.7): s.band(-8.5,8.5,-6.5,6.5,z,z+0.28,mat='trim',off=0.08)
    s.band(-8.5,8.5,-6.5,6.5,13.15,13.6,mat='trim',off=0.12)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: centred three-stage tower, triangular front steps, chapel bays/oculi
    s.prism([(-2.4,-6.5),(2.4,-6.5),(0,-9.3)],0,0.85,mat='trim',cap='trim')
    for i in range(3):
        s.box(-1.5+i*0.35,1.5-i*0.35,-8.6+i*0.55,-8.15+i*0.55,0,0.3*(i+1),mat='accent')
    seg=((-8.5,-6.5),(8.5,-6.5))
    s.win(seg,0.5,1.7,0.85,4.3,'arch')
    for t in (0.2,0.8):
        s.win(seg,t,1.3,1.4,6.6,'arch'); s.win(seg,t,1.1,8.0,11.4,'arch')
    for gseg in [((-8.5,6.5),(-8.5,-6.5)),((8.5,-6.5),(8.5,6.5))]:
        s.win(gseg,0.5,1.1,14.2,15.6,'disc')
    for bseg in [((-2.1,-6.2),(2.1,-6.2)),((-2.6,-4.2),(2.6,-4.2))]:
        s.win(bseg,0.5,1.5,14.6,17.6,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.6m/ridge 17.2m/tower 27.5m; Overture height 26.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
