#!/usr/bin/env python3
"""United States Post Office and Custom House (100000817), St. Albans, Franklin County, VT.
Evidence: 1938 Colonial Revival post office/custom house: two-story L core under transverse gables, one-story flat workroom wing, Flemish-bond brick and Vermont marble trim (Section 7).
Evidence: Symmetrical nine-bay east front, three-arch loggia, iron balcony/French doors, marble cornice/frieze, rondelle gable windows, twin chimneys.
Evidence: 1967 three-story flat-roof FOB addition west/south with 1/1 aluminium windows; Photos PDF placeholder, photos in Text PDF.
Match: confident: point-in large footprint. Chosen 1560bd9f-f435-4210-90e7-1dfc0937ea43 score 90.0 dist 0.0m.
Footprint problem: merged complex: original L core, workroom and 1967 FOB merged; modelled as gabled core + flat addition mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -7.2 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 1.90 HELD): 1967 FOB raised to three stories so no windows float, whole-complex band removed, three-arch loggia with balcony, marble trim, rondelles."""
import sys
from pathlib import Path
REF="100000817"; NAME='United States Post Office and Custom House'; GERS="1560bd9f-f435-4210-90e7-1dfc0937ea43"
ANG=-7.2; EAVE=8.2; TOTAL=13.0
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-73.08438915, 44.80946451666667)
FOOTPRINTS=[
 {'gersId': '1560bd9f-f435-4210-90e7-1dfc0937ea43', 'version': 2, 'outline': [[-73.084446, 44.8094382], [-73.0847575, 44.8094663], [-73.084777, 44.809358], [-73.084, 44.8092878], [-73.0839445, 44.8095974], [-73.0844099, 44.8096394], [-73.084446, 44.8094382]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cb113290674552c00a91c2ab9b674640cea5b8aa6c4552c068db7a979c674640fe9c82fc6c4552c0c460fe0a996746404c378941604552c0a1061dbe96674640768bc0585f4552c09cf639e3a06746405afdc7f8664552c0cb468c43a2674640cb113290674552c00a91c2ab9b674640",-73.08438915,44.80946451666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-28.9,0.0,-15.5,0.0,0,8.2)
    s.roof_gable(-28.9,0.0,-15.5,0.0,8.2,11.8,axis='u')
    s.walls(0.0,33.0,-15.5,19.0,0,10.9)  # 1967 three-story flat-roof FOB
    s.box(0.0,33.0,-15.5,19.0,10.9,11.35,mat='roof')
    W(((-28.9,-15.5),(0.0,-15.5)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.15,1.0,3.6,'rect')
    W(((0.0,0.0),(-28.9,0.0)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.15,1.0,3.6,'rect')
    W(((-28.9,0.0),(-28.9,-15.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,1.0,3.6,'rect')
    W(((0.0,-15.5),(0.0,0.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,1.0,3.6,'rect')
    W(((-28.9,-15.5),(0.0,-15.5)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.15,5.0,7.7,'rect')
    W(((0.0,0.0),(-28.9,0.0)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.15,5.0,7.7,'rect')
    W(((-28.9,0.0),(-28.9,-15.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,5.0,7.7,'rect')
    W(((0.0,-15.5),(0.0,0.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,5.0,7.7,'rect')
    W(((0.0,-15.5),(33.0,-15.5)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.15,1.0,3.4,'rect')
    W(((33.0,19.0),(0.0,19.0)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.15,1.0,3.4,'rect')
    W(((0.0,19.0),(0.0,-15.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,1.0,3.4,'rect')
    W(((33.0,-15.5),(33.0,19.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,1.0,3.4,'rect')
    W(((0.0,-15.5),(33.0,-15.5)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.15,4.8,7.0,'rect')
    W(((33.0,19.0),(0.0,19.0)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.15,4.8,7.0,'rect')
    W(((0.0,19.0),(0.0,-15.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,4.8,7.0,'rect')
    W(((33.0,-15.5),(33.0,19.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,4.8,7.0,'rect')
    W(((0.0,-15.5),(33.0,-15.5)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.15,8.2,10.4,'rect')
    W(((33.0,19.0),(0.0,19.0)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.15,8.2,10.4,'rect')
    W(((0.0,19.0),(0.0,-15.5)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,8.2,10.4,'rect')
    W(((33.0,-15.5),(33.0,19.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,8.2,10.4,'rect')
    s.win(((-28.9,-15.5),(0.0,-15.5)),0.5,1.25,0.25,2.85,'door')
    for t in (0.38,0.5,0.62): s.win(((-28.9,-15.5),(0.0,-15.5)),t,2.0,0.4,4.2,'arch')
    s.box(-19.5,-9.5,-16.6,-15.5,4.2,4.55,mat='trim'); s.rail(((-19.5,-16.4),(-9.5,-16.4)),4.55,5.5,n=13)
    for t in (0.38,0.5,0.62): s.win(((-28.9,-15.5),(0.0,-15.5)),t,1.5,4.7,7.6)
    s.win(((-28.9,-15.5),(-28.9,0.0)),0.5,1.3,8.6,10.2,'disc')  # rondelle, core gable
    s.win(((0.0,-15.5),(0.0,0.0)),0.5,1.3,8.6,10.2,'disc')
    for u in (-22,-7): s.chimney(u,-7.7,11.0,13.0,w=1.0,mat='wall')
    s.band(-28.9,0.0,-15.5,0.0,7.75,8.2,mat='trim',off=0.11)  # marble cornice/frieze, core only
    s.band(0.0,33.0,-15.5,19.0,10.55,10.9,mat='trim',off=0.09)  # FOB cornice
    for u in (-18.6,-14.45,-10.3):  # loggia piers between the three arches
        s.box(u-0.34,u+0.34,-16.05,-15.45,0,4.35,mat='trim')
    s.box(-19.7,-9.3,-16.75,-15.45,4.35,4.62,mat='trim')  # balcony slab over loggia
    s.rail(((-19.6,-16.6),(-9.4,-16.6)),4.62,5.55,n=15)  # iron balcony rail
    s.roof_gable(-19.5,-9.5,-15.5,0.0,8.2,11.8,axis='v')  # transverse gable over front bays
    s.band(-28.9,0.0,-15.5,0.0,0,0.7,mat='trim',off=0.06)  # marble water table
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/ridge 11.8m; Overture height 7.0m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
