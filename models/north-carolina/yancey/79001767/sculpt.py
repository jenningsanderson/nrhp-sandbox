#!/usr/bin/env python3
"""Yancey County Courthouse (79001767), W. Main at Town Square, Burnsville.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. 1908 two-story Classical Revival stuccoed concrete-block old courthouse, now Burnsville Town Hall at 2 Town Square, SW corner of square; central pedimented entrance pavilion on north side surmounted by blocky cupola (original cupola moved to 1965 courthouse, later clock tower here), Corinthian pilasters, polygonal corner projections (visible in footprint corners). Replica relationship: Mitchell courthouse nomination calls Mitchell a replica of Yancey being built same time. Front = north (+v).
MATCH: CHOSEN candidate idx5 'Burnsville Town Hall' score 15.2, dist 24.8m, area 339.6m2 by name/address/size convergence: old courthouse IS Town Hall. REJECTED top tiny candidates Book Cellar 81.3m2/4.9m and unnamed 89.1m2/7.5m (too small, wrong identity), Citizens Bank footprint 204.2m2 (90000545), District Attorney/Town Center etc. REJECTED named 'Yancey County Courthouse' 1396.0m2 east of Chase-Coletta: that is the 1965 present courthouse, not 1908. identity_held: score<34, chosen on documented current-name identity; dist 24.8m is NRHP point offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.5m at 0deg, v depth 18.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001767"; NAME='Yancey County Courthouse'; GERS="5149a800-be3d-46d1-b036-7c2e50bcce70"
ANG=0; EAVE=7.8; TOTAL=13.2; W=24.5; D=18.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.22, 0.24, 0.27, 1]; TEXTURE="ashlar"
ANCHOR=(-82.30052952916667,35.91699343333333)
FOOTPRINTS=[
 {'gersId': '5149a800-be3d-46d1-b036-7c2e50bcce70', 'version': 1, 'outline': [[-82.3004272, 35.9170629], [-82.3004354, 35.9170562], [-82.30061, 35.9170635], [-82.3006205, 35.9170738], [-82.3006415, 35.9170751], [-82.3006527, 35.9170641], [-82.3006572, 35.9170453], [-82.300646, 35.9170362], [-82.3006505, 35.9169646], [-82.3006662, 35.9169531], [-82.3006662, 35.9169331], [-82.3006565, 35.9169246], [-82.3006295, 35.9169215], [-82.3006197, 35.9169306], [-82.3004497, 35.916924], [-82.3004399, 35.916913], [-82.3004152, 35.9169124], [-82.3004025, 35.9169215], [-82.300401, 35.9169422], [-82.3004152, 35.9169513], [-82.30041, 35.9170259], [-82.3003957, 35.9170338], [-82.3003942, 35.9170508], [-82.3004062, 35.9170629], [-82.3004272, 35.9170629]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000000cb501333a9354c0fdef2d5162f54140e26366553a9354c009ccf91862f5414070b6b9313d9354c07a6d365662f541407500c45d3d9354c05c829dac62f541408194d8b53d9354c0eb3c85b762f54140107dd2e43d9354c0f7ea3e5b62f54140a553b2f73d9354c0aa398abd61f54140166bb8c83d9354c0c21f347161f54140ab4198db3d9354c07c4b94185ff54140ce00721d3e9354c0a03b1cb85ef54140ce00721d3e9354c0598f56105ef541401cb5c2f43d9354c0eef208c95df541409fad83833d9354c0e8bf07af5df541402202695a3d9354c0d0d95dfb5df54140f4e560913a9354c0717500c45df54140773a46683a9354c07d23ba675df541402aceac003a9354c000a6b1625df54140bf4868cb399354c0e8bf07af5df54140e2ab1dc5399354c041a9ac5c5ef541402aceac003a9354c029c302a95ef541400c59ddea399354c0e00acd1a61f54140fad6e2ae399354c0ce29125d61f541401e3a98a8399354c0a462adeb61f541400021edda399354c0fdef2d5162f541400cb501333a9354c0fdef2d5162f54140",-82.30052952916667,35.91699343333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,9.4,5.0,over=0.35)
    s.box(-3.4,3.4,D2,D2+1.5,0,8.5,mat='wall')  # central pedimented entrance pavilion, north
    s.pyramid(0,D2+0.7,3.7,1.15,8.5,9.7,mat='roof')  # pediment (simplified)
    s.box(-1.9,1.9,-1.9,1.9,8.8,11.4,mat='wall')  # blocky cupola / clock tower stage
    s.pyramid(0,0,2.25,2.25,11.4,TOTAL,mat='roof')
    # --- openings/features ---
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    for seg in (N,S):
        for i in range(7):
            t=(i+0.5)/7; s.win(seg,t,1.25,1.15,3.55); s.win(seg,t,1.25,4.55,6.95)
    s.win(N,0.5,1.9,0.3,3.5,'door')
    for seg in (E,Wd):
        for i in range(5):
            t=(i+0.5)/5; s.win(seg,t,1.2,1.15,3.55); s.win(seg,t,1.2,4.55,6.95)
    for u in (-8.75,-5.25,-1.75,1.75,5.25,8.75): s.box(u-0.28,u+0.28,D2-0.05,D2+0.28,0.7,7.5,mat='trim')  # Corinthian pilasters simplified
    # --- materials/refinement ---
    s.band(-W2,W2,-D2,D2,0.0,0.9,mat='trim',off=0.1)  # rusticated/base band
    s.band(-W2,W2,-D2,D2,7.35,7.8,mat='trim',off=0.14)  # cornice
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.07)
    for u,v in ((-W2+0.6,D2-0.6),(W2-0.6,D2-0.6),(-W2+0.6,-D2+0.6),(W2-0.6,-D2+0.6)):
        s.cyl(u,v,1.15,0,EAVE,mat='wall',seg=8)  # polygonal corner projections
    s.win(((-1.9,1.92),(1.9,1.92)),0.5,1.5,9.4,11.0,'arch')  # cupola opening / clock face zone
    s.steps(((-2.6,D2+1.55),(2.6,D2+1.55)),0.5,w=3.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, hip ridge 9.4m, cupola/clock tower top 13.2m inferred from documented two stories + blocky cupola; Overture height 21.0 implausible, not used.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
