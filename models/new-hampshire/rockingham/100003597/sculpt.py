#!/usr/bin/env python3
"""Scamman Farm (100003597), 69 Portsmouth Ave., Stratham, NH.
Evidence: Text+photos in Text PDF (Photos PDF placeholder): ca.1836 Greek Revival 2.5-story 5-bay gable-front big house, lower 2.5-story rear ell 22x30ft, long 1-story back house west at 45deg connector, white clapboard dark shutters, corner pilasters/entablature, center entry sidelights+transom, paired facade windows, gable pair, side porches/additions, 3 brick chimneys, asphalt roof (ell slate N slope). Sketch map: farmhouse nearest road east, barns west/NW (not modelled).
MATCH: REJECTED tranche candidates 7581e2d2/90dd024c/c04b35ff/f7347316 294-327m north of offset NPS polygon point - a different building cluster, no name/address convergence. Reassigned aad26bad from state Overture file at 69 Portsmouth Ave west side: east lobe nearest road, 468m2 merged outline spanning farmhouse+ell+back house westward per sketch map; barns/outbuildings separate footprints south/north, not modelled. identity_held merged.
Identity: assumptive identity_held: merged connected farmhouse complex footprint reassigned from state Overture file. Frame u at -6.5deg from east, explicit dimensions rooted in Overture footprint aad26bad-1491-42b8-828d-007570dad8fb v2 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="100003597"; NAME="Scamman Farm"; GERS="aad26bad-1491-42b8-828d-007570dad8fb"
ANG=-6.5; EAVE=7.0; TOTAL=9.6
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.19, 0.065, 0.045, 1]; TEXTURE="clapboard"
ANCHOR=(-70.919079908,43.009681469)
FOOTPRINTS=[{'gersId': 'aad26bad-1491-42b8-828d-007570dad8fb', 'version': 2, 'outline': [[-70.9190167, 43.009705], [-70.9190808, 43.0097161], [-70.9190981, 43.0097631], [-70.9192699, 43.0097293], [-70.9192622, 43.0097083], [-70.9193546, 43.0096901], [-70.9193257, 43.0096115], [-70.9190656, 43.0096626], [-70.9189551, 43.0096436], [-70.9189679, 43.009604], [-70.9188382, 43.0095816], [-70.9187986, 43.0097041], [-70.9190054, 43.0097398], [-70.9190167, 43.009705]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000095be6b2bd1ba51c0c8cd70033e8145406b984638d2ba51c051df8d603e8145403554d680d2ba51c0929ad1ea3f8145409f2c6b51d5ba51c00fa848cf3e814540bd5c1f31d5ba51c0f87f1f1f3e814540571badb4d6ba51c0284c73863d814540d4f7753bd6ba51c02f151bf33a8145403bb885f8d1ba51c0467fc39f3c814540843f0d29d0ba51c0cf4e61003c814540b924bd5ed0ba51c095f430b43a81454031d4bc3eceba51c0595249f83981454014a7a498cdba51c08d11e4fb3d8145403c7606fcd0ba51c01b3c5d273f81454095be6b2bd1ba51c0c8cd70033e814540",-70.919079908,43.009681469)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(13,22,-8,2,0,7.0)
    s.roof_gable(13,22,-8,2,7.0,9.6,axis='u',over=0.35)
    s.walls(4,13,-6,0.6,0,6.0)
    s.roof_gable(4,13,-6,0.6,6.0,8.2,axis='u',over=0.3)
    # stage-5: 45-degree connector from ell to offset 1-story back house (was collinear)
    s.prism([(4,-0.6),(4,-5.6),(-2,-9.0),(-2,-4.0)],0,3.4,mat='wall',cap='roof')
    s.walls(-20,-2,-9,-4,0,3.4)
    s.roof_gable(-20,-2,-9,-4,3.4,5.1,axis='u',over=0.3)
    s.walls(14,19,2,4.2,0,3.0); s.roof_shed_v(14,19,2,4.2,3.4,2.9,over=0.2)
    s.walls(14,19,-10,-8,0,3.0); s.roof_shed_v(14,19,-10,-8,2.9,3.4,over=0.2)
    # Openings/features
    F=((22,-8),(22,2))
    s.win(F,0.5,1.3,0.2,2.9,'door',mat='roof')
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,0.95,1.1,3.1,mat='roof'); s.win(F,t,0.95,4.2,6.2,mat='roof')
    for t in (0.4,0.6): s.win(F,t,0.8,7.6,9.0,mat='roof')
    for seg in (((13,2),(22,2)),((22,-8),(13,-8))):
        for t in (0.25,0.55,0.85): s.win(seg,t,0.9,4.2,6.2,mat='roof')
        s.win(seg,0.55,0.9,1.1,3.0,mat='roof')
    for seg in (((4,0.6),(13,0.6)),((13,-6),(4,-6))):
        for t in (0.2,0.5,0.8): s.win(seg,t,0.85,1.1,2.9,mat='roof'); s.win(seg,t,0.85,3.9,5.6,mat='roof')
    for t in (0.12,0.3,0.48,0.66,0.84): s.win(((-20,-9),(-2,-9)),t,1.1,0.9,2.6,mat='roof')
    for t in (0.25,0.55,0.85): s.win(((-2,-4),(-20,-4)),t,1.0,0.9,2.6,mat='roof')
    s.win(((-20,-4),(-20,-9)),0.5,0.8,1.1,2.6,mat='roof'); s.win(((-20,-4),(-20,-9)),0.5,0.65,3.7,4.6,mat='roof')
    s.win(((4,-5.6),(-2,-9.0)),0.5,0.9,0.9,2.6,mat='roof')  # connector window
    # Materials/refinement
    s.band(13,22,-8,2,6.55,7.0,mat='trim',off=0.1)
    s.band(4,13,-6,0.6,5.65,6.0,mat='trim',off=0.08)
    s.chimney(16,-3,8.0,10.4,w=0.9,mat='accent'); s.chimney(20,-3,8.0,10.4,w=0.9,mat='accent')
    s.chimney(8.5,-2.7,7.0,9.2,w=0.85,mat='accent')
    s.box(21.9,22.25,-4.1,-1.9,2.95,3.25,mat='trim')
    for v in (-7.85,1.85):  # corner pilasters, facade
        s.box(21.95,22.14,v-0.22,v+0.22,0,6.55,mat='trim')
    for t in (0.14,0.32,0.68,0.86):  # dark shutters flanking facade windows, both floors
        v=-8+10*t
        for dv in (-0.72,0.72):
            s.box(22.02,22.10,v+dv-0.19,v+dv+0.19,1.1,3.1,mat='roof')
            s.box(22.02,22.10,v+dv-0.19,v+dv+0.19,4.2,6.2,mat='roof')
    for v0,v1 in ((2,4.2),(-10,-8)):  # side porch columns + rails (were plain shed boxes)
        vf=v1 if v1>0 else v0
        for u in (14.4,16.5,18.6): s.column(u,vf-0.25 if vf>0 else vf+0.25,0,2.95,0.11)
        s.rail(((14.2,vf),(18.8,vf)),0.55,1.35,n=9)
    s.steps(F,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination/web form + photo proportion; Overture height 4.6764655113220215 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
