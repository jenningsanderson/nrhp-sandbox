#!/usr/bin/env python3
"""Tooele Valley Railroad Complex (35 N. Broadway, Tooele).
Evidence: 1909 one-story brick Tooele Valley Railroad depot 61ft4x31ft3 raised concrete foundation, wood dock east/north/south 4ft high 8ft wide, three-part bay window south telegrapher, arched brick window rows, doorways square transoms, hip roof. Section house/shed/cars in complex NOT modelled. Photos viewed: hip depot bay, dock.
MATCH: Score 106.7 point-in named 'Tooele Valley Railway Depot', 259.5m2 vs 61x31ft=177m2 trace includes dock; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="84002426"; NAME='Tooele Valley Railroad Complex'; GERS="4a602a74-89cc-4e24-b030-b5d4fffa851d"
ANG=0; EAVE=4.6; TOTAL=7.2
WALL=[0.6, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.28870216, 40.5310755)
FOOTPRINTS=[
 {'gersId': '4a602a74-89cc-4e24-b030-b5d4fffa851d', 'version': 3, 'outline': [[-112.2886112, 40.5311392], [-112.2888616, 40.5311145], [-112.2888429, 40.5310055], [-112.2885926, 40.5310302], [-112.2886025, 40.5310881], [-112.2886112, 40.5311392]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000099501c9b78125cc0d2cf8a5efc4344407f445db57c125cc038f7578ffb434440a34bee667c125cc0813ffcfcf743444087b7184d78125cc01b182fccf8434440cec29e7678125cc0bb65e2b1fa43444099501c9b78125cc0d2cf8a5efc434440",-112.28870216,40.5310755)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-13.5,9.3,-7.7,7.0  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+2,b-2,c+2,d-2,0,0.9,mat='trim'); s.walls(a+2,b-2,c+2,d-2,0.9,4.6)
    s.roof_hip(a+2,b-2,c+2,d-2,4.6,7.2,3.4,over=0.65)
    s.walls(-2.5,2.5,c,c+2.4,0.9,4.2); s.roof_hip(-2.5,2.5,c,c+2.4,4.2,5.6,1.4,over=0.4)
    # identity: openings/features

    W(((-2.5,c),(2.5,c)),[.5],2.2,1.5,4.0)
    for seg in [((a+2,c+2),(b-2,c+2)),((b-2,d-2),(a+2,d-2))]:
        W(seg,[.16,.84],1.15,0.9,3.8,'door'); W(seg,[.34,.66],1.1,1.7,4.1,'arch')
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2))]:
        W(seg,[.35,.7],1.1,1.7,4.1,'arch')
    # materials/refinement

    s.box(a,b,c-0.5,c+2.2,0.55,0.95,mat='accent'); s.box(a,b,d-2.2,d+0.5,0.55,0.95,mat='accent')
    s.box(b-2.2,b+0.5,c,d,0.55,0.95,mat='accent')
    s.band(a+2,b-2,c+2,d-2,4.25,4.6,off=0.16)
    s.chimney(a+5,0,6.2,7.8,0.8,mat='accent')
    s.steps(((a+2,c+2),(b-2,c+2)),0.16,w=2.0,top=0.95,n=4)
    # Stage 5: dock as platform, enlarged 3-part telegrapher bay, arched rows, transom doors
    s.walls(-3.1,3.1,c-0.55,c+2.45,0.9,4.35); s.roof_hip(-3.1,3.1,c-0.55,c+2.45,4.35,5.85,1.55,over=0.4)
    W(((-3.1,c-0.55),(3.1,c-0.55)),[.2,.5,.8],1.15,1.5,4.05,'arch')
    for seg in [((a+2,c+2),(b-2,c+2)),((b-2,d-2),(a+2,d-2))]:
        W(seg,[.25,.5,.75],1.08,1.7,4.1,'arch')
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2))]: W(seg,[.52],1.08,1.7,4.1,'arch')
    s.box(a-0.3,b+0.3,c-1.15,c+2.2,0.5,0.92,mat='accent'); s.box(a-0.3,b+0.3,d-2.2,d+0.85,0.5,0.92,mat='accent')
    s.band(a+2,b-2,c+2,d-2,4.2,4.62,mat='accent',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, hip ridge 7.2 from photos; Overture ML 4.8 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
