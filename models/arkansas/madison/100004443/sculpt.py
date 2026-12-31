#!/usr/bin/env python3
"""Faubus, Orval E. , House (100004443), 640 Governors Rd., Huntsville, Arkansas.
Evidence: 1967 E. Fay Jones Modern Organic house, 7356 sq ft, 214ft east elevation, stone column/post-and-beam, mahogany plywood, fieldstone, floor-to-ceiling glass, jumbo wood shake deep-eave hip roofs, two-story north and south segments with massive fieldstone chimney stacks and triangular glazed gable ends, long central unit, east four-car shelter (carport) on stone columns, 8x30ft cantilevered catwalk west over bluff, master-bedroom hip protrusion south. Frame u=north-ish, front east=-v. Section 7 read; text-led (69pp nomination).
MATCH: 30067814 score 90.0 point-in-footprint, 1223.5m2, 65.4x37.1m - oversize vs 683m2 floor area because footprint merges car shelter/terraces/catwalk; modelled house masses inside frame. Identity confident, footprint merged/complex.
Frame: u width 65.4m at 79.8deg, v depth 37.1m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004443"; NAME="Faubus, Orval E. , House"; GERS="30067814-bce8-4601-a834-85b1f8bf1f7b"
ANG=79.8; EAVE=4.6; TOTAL=7.8; W=65.4; D=37.1
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.36, 0.28, 0.2, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="mahogany plywood / fieldstone"
ANCHOR=(-93.72675112,36.08687658)
FOOTPRINTS=[
 {'gersId': '30067814-bce8-4601-a834-85b1f8bf1f7b', 'version': 4, 'outline': [[-93.7266751, 36.0867607], [-93.726723, 36.0867676], [-93.7266814, 36.0869567], [-93.7264786, 36.0869276], [-93.726456, 36.0870306], [-93.7266212, 36.0870543], [-93.7265944, 36.0871762], [-93.7267672, 36.087201], [-93.7267917, 36.0870896], [-93.7268593, 36.0870993], [-93.7268828, 36.0869922], [-93.7268126, 36.0869821], [-93.7268542, 36.086793], [-93.726888, 36.0867978], [-93.726913, 36.0866844], [-93.7268896, 36.086681], [-93.726903, 36.0866201], [-93.726773, 36.0866014], [-93.7267596, 36.0866623], [-93.7266987, 36.0866536], [-93.7266751, 36.0867607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000525447d8816e57c0fe8980f91a0b424011902fa1826e57c01c2d62331b0b424023e7b3f2816e57c08455ab65210b42409b0f19a07e6e57c0558f8f71200b4240e97e4e417e6e57c0296096d1230b424023a534f6806e57c0f3bc6598240b42403b5dcc85806e57c0aafef796280b42408df3925a836e57c0d9960167290b424046a055c1836e57c02ee983c0250b4240c892dedc846e57c09380e211260b424098816f3f856e57c0e800778f220b424087d4fe18846e57c0306bbd3a220b4240757d7ac7846e57c0c84274081c0b4240b6f63e55856e57c0b02eb8301c0b424062821abe856e57c065897379180b42405df3f45b856e57c0a017ee5c180b424050172994856e57c08f56105e160b424069a7e672836e57c0d76432c1150b42407583b23a836e57c0e82510c0170b4240eda2433b826e57c0530a1577170b4240525447d8816e57c0fe8980f91a0b4240",-93.72675112,36.08687658)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(16,32,-8,8,0,6.2); s.roof_hip(16,32,-8,8,6.2,7.8,4.0,over=0.9)
    s.walls(-16,16,-7,7,0,3.6); s.roof_hip(-16,16,-7,7,3.6,5.0,5.0,over=0.9)
    s.walls(-32,-16,-8,8,0,6.2); s.roof_hip(-32,-16,-8,8,6.2,7.8,4.0,over=0.9)
    E=((32,-8),(-32,-8))
    for t in (0.06,0.14,0.22,0.34,0.44,0.54,0.64,0.76,0.86,0.94):
     s.win(E,t,2.6,0.25,3.35)
    for t in (0.1,0.9): s.win(E,t,3.6,3.8,6.9)
    Bk=((-32,8),(32,8))
    for t in (0.1,0.25,0.4,0.55,0.7,0.85): s.win(Bk,t,2.2,0.4,3.3)
    s.win(E,0.5,1.4,0.2,3.2,'door')
    for u in (24,-24):
     s.box(u-1.1,u+1.1,-1.6,1.6,0,9.2,mat='accent')
    s.roof_hip(19,30,-16.5,-8,3.7,5.1,3.0,over=0.7)
    for u in (20,28.5):
     for v in (-15.5,-9): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,3.7,mat='accent')
    s.box(22.8,25.2,8,17.5,3.15,3.45,mat='accent'); s.rail(((22.8,17.4),(25.2,17.4)),3.45,4.35,n=5)
    s.rail(((22.8,8),(22.8,17.4)),3.45,4.35,n=9); s.rail(((25.2,17.4),(25.2,8)),3.45,4.35,n=9)
    s.roof_hip(-30,-18,-13,-8,3.5,4.8,2.4,over=0.6); s.walls(-30,-18,-13,-8,0,3.5)
    for u in (-31.5,31.5): s.box(u-0.4,u+0.4,-10,10,0,2.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.8m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
