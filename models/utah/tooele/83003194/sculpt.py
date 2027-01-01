#!/usr/bin/env python3
"""Tooele County Courthouse and City Hall (71 E. Vine St., Tooele).
Evidence: 1867 Greek Revival temple-form red sandstone courthouse/city hall 27x66ft, gable end street, heavy wood cornice, door centered flanked windows semicircular relieving arches, round date stone gable, three long narrow side windows, picturesque belfry lathe-turned posts scroll brackets spindle band. Photos viewed: stone gable south, belfry, modern addition east not modelled.
MATCH: Score 39.3 but 560.8m2 merged courthouse+library complex; courthouse sculpted in north 9.7x21m strip converging 27x66ft, identity held. Dup-GERS vs Carnegie candidates flagged.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="83003194"; NAME='Tooele County Courthouse and City Hall'; GERS="9dd6e1f6-5e5c-4f8d-b43a-c137de6ff250"
ANG=0; EAVE=5.4; TOTAL=9.2
WALL=[0.62, 0.34, 0.25, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="ashlar"
ANCHOR=(-112.2978135875, 40.5308938375)
FOOTPRINTS=[
 {'gersId': '9dd6e1f6-5e5c-4f8d-b43a-c137de6ff250', 'version': 1, 'outline': [[-112.2979624, 40.5309254], [-112.2979628, 40.5307441], [-112.2976912, 40.5307438], [-112.297691, 40.5308544], [-112.2977435, 40.5308545], [-112.297743, 40.5310516], [-112.2978573, 40.5310517], [-112.2978575, 40.5309252], [-112.2979624, 40.5309254]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000003dce2d011135cc0d0ce0e5df54344402c5b90d211135cc0c105346cef434440a613645f0d135cc003c7af69ef43444011548d5e0d135cc007787709f34344402ec6c03a0e135cc09b374e0af34344403ae7a7380e135cc0863eb37ff9434440fe97101810135cc01bfe8980f94344409357e71810135cc0a64f615bf543444003dce2d011135cc0d0ce0e5df5434440",-112.2978135875,40.5308938375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-12.6,10.4,-16.6,17.5  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-3.7,6.0,c+10,d,0,5.4); s.roof_gable(-3.7,6.0,c+10,d,5.4,7.6,axis='v',over=0.5)
    # identity: openings/features

    W(((-3.7,c+10),(6.0,c+10)),[.5],1.35,0.3,3.6,'arch'); W(((-3.7,c+10),(6.0,c+10)),[.16,.84],1.05,1.4,4.2,'arch'); W(((-3.7,c+10),(6.0,c+10)),[.5],0.75,6.0,6.8,'disc')
    for seg in [((6.0,c+10),(6.0,d)),((-3.7,d),(-3.7,c+10))]: W(seg,[.2,.5,.8],1.0,1.5,4.4,'arch')
    W(((-3.7,d),(6.0,d)),[.35,.7],1.0,1.5,4.2)
    # materials/refinement

    s.band(-3.7,6.0,c+10,d,5.0,5.45,off=0.22)
    s.box(-0.1,2.4,c+11.7,c+14.2,7.2,8.0,mat='trim')
    for du in (-0.85,0.85):
        for dv in (-0.85,0.85): s.column(1.15+du,c+12.95+dv,8.0,8.9,0.11)
    s.box(-0.25,2.55,c+11.55,c+14.35,8.85,9.05,mat='trim'); s.pyramid(1.15,c+12.95,1.7,1.7,9.05,10.4)
    s.rail(((-0.1,c+11.7),(2.4,c+11.7)),8.0,8.55,n=6)
    s.steps(((-3.7,c+10),(6.0,c+10)),0.5,w=2.2,top=0.6,n=4)
    # Stage 5: taller picturesque belfry, relieving arches/date stone, long narrow side windows
    for du in (-0.95,0.95):
        for dv in (-0.95,0.95): s.column(1.15+du,c+12.95+dv,8.0,9.45,0.13)
    s.box(-0.45,2.75,c+11.35,c+14.55,9.4,9.65,mat='trim'); s.pyramid(1.15,c+12.95,1.9,1.9,9.65,11.25)
    s.rail(((-0.1,c+11.7),(2.4,c+11.7)),8.0,8.8,n=8); s.brackets(((-0.1,c+11.55),(2.4,c+11.55)),9.4,n=6)
    W(((-3.7,c+10),(6.0,c+10)),[.5],0.9,5.9,6.95,'disc')
    for seg in [((6.0,c+10),(6.0,d)),((-3.7,d),(-3.7,c+10))]: W(seg,[.35,.65],0.98,1.45,4.45,'arch')
    W(((-3.7,c+10),(6.0,c+10)),[.16,.84],1.12,1.35,4.3,'arch')
    s.band(-3.7,6.0,c+10,d,4.95,5.5,off=0.26)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m, ridge 7.6, belfry 9.2 from photos; Overture ML 5.6 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
