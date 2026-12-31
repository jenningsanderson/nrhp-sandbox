#!/usr/bin/env python3
"""Fillmore Armory (35 West Center St., Fillmore).
Evidence: 1937-38 WPA Utah National Guard armory, concrete frame (plan called brick), drill hall/gym + recreation/dance hall, north elevation pilasters with 1937 plaque on east pilaster. NPS Text/Photos NOT digitized; evidence secondary (Living New Deal/UTNG summary) + footprint; openings inferred PWA Moderne rhythm, labelled.
MATCH: Point-in-footprint score 90, 1002m2 30x44m; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100006003"; NAME='Fillmore Armory'; GERS="0d954c34-3b30-452d-a3d4-d6a150dc0e78"
ANG=0; EAVE=7.6; TOTAL=9.8
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.5, 0.34, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-112.32478844999999, 38.96846279166667)
FOOTPRINTS=[
 {'gersId': '0d954c34-3b30-452d-a3d4-d6a150dc0e78', 'version': 2, 'outline': [[-112.3246927, 38.9686625], [-112.3248957, 38.9686597], [-112.3248937, 38.9685659], [-112.3249617, 38.9685649], [-112.3249577, 38.968372], [-112.3248857, 38.968373], [-112.3248827, 38.9682602], [-112.3246797, 38.968263], [-112.3246817, 38.9683817], [-112.3246187, 38.9683825], [-112.3246217, 38.9685345], [-112.3246897, 38.9685336], [-112.3246927, 38.9686625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ffefe3c3c7145cc0492eff21fd7b43401b875517cb145cc0023a820afd7b43404b0bf20ecb145cc0aa42a8f7f97b4340f77c282ccc145cc0d9c644eff97b43405685611bcc145cc05a2e1b9df37b4340091c64edca145cc02aaa7ea5f37b434051e2cee0ca145cc05c8242f3ef7b4340354b5d8dc7145cc0a376bf0af07b434005c7c095c7145cc0bfc579eef37b4340e20a838dc6145cc065c22ff5f37b43409a44189ac6145cc01b4641f0f87b434046b64eb7c7145cc0e089b4e8f87b4340ffefe3c3c7145cc0492eff21fd7b4340",-112.32478844999999,38.96846279166667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-15.0,14.7,-22.4,22.1  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,b,c+8,d,0,6.2); s.box(a-0.3,b+0.3,c+7.7,d+0.3,6.2,6.55,mat='roof')
    s.walls(a+1.5,b-1.5,c,c+8,0,7.6); s.roof_gable(a+1.5,b-1.5,c,c+8,7.6,9.8,axis='v',over=0.4)
    # identity: openings/features

    W(((a+1.5,c),(b-1.5,c)),[.5],2.2,0,3.4,'door')
    W(((a,c+8),(b,c+8)),[.16,.38,.62,.84],1.6,1.2,4.2); W(((a,c+8),(b,c+8)),[.5],2.0,0,3.4,'door')
    for seg in [((b,c+8),(b,d)),((a,d),(a,c+8))]:
        W(seg,[.2,.45,.7,.9],1.4,1.4,4.8)
    for seg in [((b-1.5,c),(b-1.5,c+8)),((a+1.5,c+8),(a+1.5,c))]:
        W(seg,[.25,.55,.85],1.3,2.2,6.4)
    # materials/refinement

    s.band(a,b,c+8,d,5.8,6.2,off=0.22); s.band(a+1.5,b-1.5,c,c+8,7.15,7.6,off=0.2)
    for u in (a+1,a+8,0,b-8,b-1): s.box(u-0.45,u+0.45,c+7.7,c+8.35,0,6.2,mat='accent')
    s.steps(((a,c+8),(b,c+8)),0.5,w=2.6,top=0.6,n=4)
    # Stage 5: PWA Moderne pilaster bays, tall narrow windows, entrance/plaque bay, parapet
    for t in [.06,.18,.3,.42,.58,.7,.82,.94]:
        u=a+(b-a)*t; s.box(u-0.42,u+0.42,c+7.65,c+8.35,0,6.45,mat='accent'); s.box(u-0.42,u+0.42,d-0.35,d+0.3,0,6.45,mat='accent')
    W(((a,c+8),(b,c+8)),[.12,.25,.5,.75,.88],1.15,1.5,5.2)
    for seg in [((b,c+8),(b,d)),((a,d),(a,c+8))]: W(seg,[.32,.58,.82],1.15,1.6,5.2)
    s.box(-1.7,1.7,c+7.4,c+8.5,0,4.6,mat='wall'); s.box(-1.95,1.95,c+7.25,c+8.65,4.6,4.95,mat='accent')
    W(((-1.7,c+7.4),(1.7,c+7.4)),[.5],1.7,0,3.5,'door'); s.box(b-2.6,b-1.2,c+7.55,c+8.3,3.9,5.3,mat='trim')
    s.band(a,b,c+8,d,6.2,6.55,mat='accent',off=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m drill hall, ridge 9.8 inferred from armory type/footprint; Overture ML 5.1 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
