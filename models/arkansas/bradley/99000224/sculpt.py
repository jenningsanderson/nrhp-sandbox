#!/usr/bin/env python3
"""Davis-Adams House (99000224), 509 N. Myrtle St., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. c.1860 two-storey I-house / Plain Traditional, Folk Victorian 1890s facelift, weatherboard, brick piers/log sills, side-gabled asphalt roof (ex wood shingle), 6/1 windows two-storey section, 2/2 ell. Two-storey gabled front (south) portico return cornice centred between two 6/1 windows both storeys, four square columns capitals/bases + turned spindle pilasters/jigsawn brackets first, turned-spindle balustrade + four turned columns second, trefoils/saw-tooth trim, semicircular attic window in portico gable, French glass door + transom below, 5-panel second door + 3-pane sidelights. East/west near-identical: exterior brick chimneys centred between pairs of 6/1 both storeys, cornice returns gable ends, jigsawn eave dentils. Rear ell: side portico boxed eaves, infilled breezeway door + 8-pane sidelights, pairs of 2/2 + single, rear 2-beside-2 casement + louvered gable vent, L-shaped shed porch rear partly enclosed. Interior photo only viewed; exterior from text.
MATCH: score 36.5, dist 3.5 m, margin 20.3 over 268.0 m2 neighbour east; 378.7 m2 ML outline elongated N-S (15.5x38.3 m bbox) - main block + rear ell merged, possibly vegetation. Identity moderate, footprint complex, flagged. Ell modelled on footprint's north-east strip although text places ell at west facade - discrepancy flagged for judge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="99000224"; NAME="Davis-Adams House"; GERS="c5959ffd-3a6d-4d06-a723-19df01793d37"
ANG=0; EAVE=6.8; TOTAL=9.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.33, 0.32, 0.32, 1]; ACCENT=[0.28, 0.25, 0.23, 1]; TEXTURE="wood"
ANCHOR=(-92.06399360,33.61898950)
FOOTPRINTS=[
 {'gersId': 'c5959ffd-3a6d-4d06-a723-19df01793d37', 'version': 4, 'outline': [[-92.0640078, 33.6188342], [-92.0639085, 33.618834], [-92.0639076, 33.6191802], [-92.063984, 33.6191803], [-92.0639845, 33.6190186], [-92.0640743, 33.6190188], [-92.0640746, 33.618925], [-92.0640075, 33.6189249], [-92.0640078, 33.6188342]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000017ec2bb4180457c0bb5285f535cf4040ee5bad13170457c091d3d7f335cf4040d0fde60f170457c056aafa4b41cf4040e8dd5850180457c0ea69d14c41cf4040dcbc7152180457c0cf4e61003ccf4040e7c017cb190457c0f9cd0e023ccf404046e059cc190457c0a1d634ef38cf4040b8cce9b2180457c00d175eee38cf404017ec2bb4180457c0bb5285f535cf4040",-92.06399360,33.61898950)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: I-house main block + rear ell
    s.walls(-7.5,7.5,-7,3,0,6.8); s.roof_gable(-7.5,7.5,-7,3,6.8,9.0,axis='u',over=0.45)
    s.walls(0.8,8,3,21,0,3.6); s.roof_gable(0.8,8,3,21,3.6,5.9,axis='v',over=0.35)
    # Stage 2: openings
    F=seg(-7.5,-7,7.5,-7); Bk=seg(8,21,0.8,21); E=seg(7.5,-7,7.5,3); W=seg(-7.5,3,-7.5,-7)
    s.win(F,0.5,1.2,0.4,2.9,'door'); s.win(F,0.5,1.1,3.9,6.3,'door')
    for t in (0.16,0.32,0.68,0.84): s.win(F,t,1.05,1.2,3.3); s.win(F,t,1.05,4.2,6.4)
    for t in (0.28,0.72): s.win(E,t,1.0,1.2,3.3); s.win(E,t,1.0,4.2,6.4); s.win(W,t,1.0,1.2,3.3); s.win(W,t,1.0,4.2,6.4)
    for t in (0.25,0.5,0.75): s.win(seg(8,3,8,21),t,1.0,1.1,2.9); s.win(seg(0.8,21,0.8,3),t,1.0,1.1,2.9)
    s.win(Bk,0.5,1.2,1.1,2.8)
    # Stage 3: two-storey portico, semicircular attic window, chimneys, dentil band
    s.box(-2.4,2.4,-9.6,-7,0,0.45,mat='trim'); s.box(-2.4,2.4,-9.6,-7,3.55,3.8,mat='trim')
    s.roof_gable(-2.4,2.4,-9.6,-7,6.7,8.3,axis='v',over=0.25)
    for u in (-2.1,-0.7,0.7,2.1):
        s.column(u,-9.3,0.45,3.55,0.13,mat='trim'); s.column(u,-9.3,3.8,6.7,0.11,mat='trim')
    s.rail(seg(-2.3,-9.4,2.3,-9.4),3.8,4.65,n=8)
    s.win(seg(-2.4,-9.6,2.4,-9.6),0.5,1.1,7.0,7.8,'arch')
    s.chimney(7.85,-2,0,9.4,0.95,mat='wall'); s.chimney(-7.85,-2,0,9.4,0.95,mat='wall')
    s.band(-7.5,7.5,-7,3,6.55,6.85,mat='trim',off=0.1)
    s.steps(F,0.5,w=2.0,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m inferred from nomination form, storeys and photo proportion; Overture height 3.1437363624572754 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
