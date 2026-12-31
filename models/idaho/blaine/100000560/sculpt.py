#!/usr/bin/env python3
"""Hailey Methodist Episcopal Church (100000560), 200 2nd ve., S., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Carpenter Gothic one-story frame church, original 28.5x50.25ft, 17ft to eaves, steep ribbed-metal gable roof, outset 8'11" square belfry tower half-inset in facade rising near gable apex with shingled flared section, open bell tower, ogee steeple and short metal spire, lancet windows flanking double entry, circular louvered vent in gable, drop siding, rear/south-ell additions blending in. Photos in Text PDF: front entry detail, interiors. Photos PDF is placeholder.
MATCH: Point-in-footprint score 90 area 383m2 including rear additions; historic nave modelled at documented scale inset, additions demoted lower. Merged-footprint flag.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100000560"; NAME='Hailey Methodist Episcopal Church'; GERS="206bb484-f1d3-4f79-88ac-8e3a3584c658"
ANG=29; EAVE=5.2; TOTAL=8.8
x0,x1,y0,y1=(-16, -0.7, -4.4, 4.4)
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.31181678571429,43.519607535714286)
FOOTPRINTS=[
 {'gersId': '206bb484-f1d3-4f79-88ac-8e3a3584c658', 'version': 4, 'outline': [[-114.3116996, 43.5197016], [-114.3117136, 43.5197197], [-114.3120006, 43.5196024], [-114.3119702, 43.5195801], [-114.312007, 43.519565], [-114.3119871, 43.5195395], [-114.3119621, 43.5195497], [-114.3119389, 43.5195199], [-114.3118091, 43.5195731], [-114.3117756, 43.51953], [-114.3116156, 43.5195955], [-114.3116589, 43.519651], [-114.3116285, 43.5196635], [-114.3116682, 43.5197145], [-114.3116996, 43.5197016]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000480be1e2f2935cc0e5d6ff9485c24540fb6d991df3935cc0214bd52c86c2454046555dd1f7935cc02876d95482c24540e794db51f7935cc08293c89981c24540e04735ecf7935cc0b8921d1b81c2454087d1bd98f7935cc077bd344580c24540db45e22ff7935cc0c412c59a80c245406a7693cef6935cc0830fcaa07fc2454018c627aef4935cc0d030105f81c24540366ca521f4935cc03ca583f57fc2454019bb8e82f1935cc00bd3f71a82c2454078c02b38f2935cc0b72a89ec83c245401900aab8f1935cc063b6645584c24540018d2d5ff2935cc0e560360186c24540480be1e2f2935cc0e5d6ff9485c24540",-114.31181678571429,43.519607535714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(-8.3,0))
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.roof_gable(x0,x1,y0,y1,EAVE,7.6,axis='u',over=0.42)  # steep main roof below steeple total
    # outset belfry tower capped at documented total 8.8 m (was 11.3 m)
    s.walls(-17.3,-14.6,-1.35,1.35,0,6.15)
    s.band(-17.3,-14.6,-1.35,1.35,4.55,4.85,mat='trim')
    s.pyramid(-15.95,0,1.75,1.75,6.15,7.05,mat='roof')  # shingled flared section
    s.cone(-15.95,0,1.05,6.95,8.55,mat='roof',seg=8)  # ogee steeple (octagonal cone read)
    s.cone(-15.95,0,0.14,8.5,TOTAL,mat='trim',seg=8)  # short metal spire to 8.8 m
    s.B.c=tuple(T(4.1,0)); s.walls(-0.7,9,-4.4,4.4,0,4.3,mat='trim'); s.roof_gable(-0.7,9,-4.4,4.4,4.3,6.6,axis='u',over=0.35)  # rear addition lightened
    s.B.c=tuple(T(-1,-6.9)); s.walls(-6,4,-9.5,-4.4,0,3.5,mat='trim'); s.roof_shed_v(-6,4,-9.5,-4.4,3.15,4.25)  # south ell lightened
    s.B.c=tuple(T(-8.3,0))
    s.win(((-17.3,1.35),(-17.3,-1.35)),0.5,1.65,0.15,3.05,'gothic')  # double entry
    for t in (0.2,0.8): s.win(((x0,4.4),(x0,-4.4)),t,0.95,1.55,4.35,'gothic')  # lancets flanking entry
    for seg in (((-16,4.4),(-0.7,4.4)),((-0.7,-4.4),(-16,-4.4))):
     for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,0.92,1.55,4.35,'gothic')  # lancet rhythm, both sides
    s.win(((x0,4.4),(x0,-4.4)),0.5,1.3,5.95,7.25,'disc')  # circular louvered gable vent, enlarged
    for seg in (((-17.3,1.35),(-17.3,-1.35)),((-17.3,-1.35),(-14.6,-1.35)),((-14.6,1.35),(-17.3,1.35))):
     s.win(seg,0.5,0.85,4.95,6.05,'gothic')  # open belfry lancets, three faces
    s.B.c=tuple(T(4.1,0))
    for seg in (((-0.7,4.4),(9,4.4)),((9,-4.4),(-0.7,-4.4))):
     for t in (0.3,0.65): s.win(seg,t,0.9,1.3,3.4,'gothic')
    s.B.c=tuple(T(-8.3,0)); s.steps(((-17.3,1.35),(-17.3,-1.35)),0.5,2.2,0.35,2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
