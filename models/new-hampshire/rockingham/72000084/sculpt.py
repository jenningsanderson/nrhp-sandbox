#!/usr/bin/env python3
"""Jones, John Paul, House (72000084), Middle and State Sts., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1758 large rectangular 2.5-story wood Georgian house, gambrel roof, two interior chimneys, five bays wide/two deep, center south door with segmental pediment, first-floor windows triangular pediments, center hall; two-story frame wing added early 19th c. at northeast corner. Photo 1971: white clapboard, dark shutters, gambrel gable end with 2+2+1 windows and tall brick chimney, 2-story wing behind left with hip roof.
MATCH: confident: top candidate score 73.7, dist 0.5 m, area 292.0 m2, margin over next (25.5). Outline main block u -11.7..4.8, v -9.8..1.5 plus NE wing to u 11.9, v 14.6, matching text wing.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000084"; NAME="Jones, John Paul, House"; GERS="1dce00a5-c559-4e56-85d6-d04f29a3ce3d"
ANG=0; EAVE=7.0; TOTAL=10.3
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.42, 0.26, 0.20, 1]; TEXTURE="clapboard"
ANCHOR=(-70.760290956,43.075241822)
FOOTPRINTS=[
 {'gersId': '1dce00a5-c559-4e56-85d6-d04f29a3ce3d', 'version': 2, 'outline': [[-70.7602821, 43.0752558], [-70.7604344, 43.0752456], [-70.7604228, 43.0751529], [-70.7603205, 43.0751598], [-70.7602325, 43.0751643], [-70.7602384, 43.075232], [-70.7601449, 43.0752594], [-70.7602108, 43.0753739], [-70.7603322, 43.0753327], [-70.7602821, 43.0752558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000fdce4076a8b051c0cbea67fba189454037b00bf5aab051c07e95d7a5a18945407f4864c4aab051c08bd9379c9e8945409e7e5017a9b051c0a97c19d69e894540ce3637a6a7b051c0d229d9fb9e894540754af6bea7b051c06ccec133a1894540286ecb36a6b051c0b9db9a19a28945403904334ba7b051c06abc19daa589454020466348a9b051c0e1687d80a4894540fdce4076a8b051c0cbea67fba1894540",-70.760290956,43.075241822)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.0,4.5,-9.5,1.0,0,7.0)  # main 2.5-story block
    # stage-5: TRUE gambrel profile - steep lower slope, shallow upper slope, break at 9.0m both sides
    s.roof_shed_v(-11.0,4.5,-9.85,-7.4,6.85,9.0,over=0.12)   # front lower (steep)
    s.roof_shed_v(-11.0,4.5,-7.4,-4.25,9.0,10.3,over=0.12)   # front upper (shallow) to ridge
    s.roof_shed_v(-11.0,4.5,-4.25,-1.1,10.3,9.0,over=0.12)   # rear upper
    s.roof_shed_v(-11.0,4.5,-1.1,1.35,9.0,6.85,over=0.12)    # rear lower (steep)
    for u in (-8.6,-3.25,2.1): s.dormer(u,-9.35,'S',7.05,w=1.1,h=1.5,depth=1.7)  # three front dormers (photo)
    s.prism([(4.3,-1.1),(11.9,1.9),(6.5,14.6),(-3.4,10.0),(0.7,1.5)],0,6.2)  # NE wing on footprint polygon
    s.roof_hip(-1.0,9.0,2.0,11.0,6.2,8.2,3.0,over=0.35)
    F=((-11.0,-9.5),(4.5,-9.5))
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,0.95,1.0,3.2); s.win(F,t,0.95,4.3,6.6)
    s.win(F,0.5,1.15,0.6,3.3,'door'); s.win(F,0.5,0.95,4.3,6.6)
    for t in (0.3,0.7): s.win(((4.5,-9.5),(4.5,1.0)),t,0.95,1.0,3.2); s.win(((4.5,-9.5),(4.5,1.0)),t,0.95,4.3,6.6); s.win(((4.5,-9.5),(4.5,1.0)),t,0.8,7.6,9.2)
    s.win(((4.5,-9.5),(4.5,1.0)),0.5,0.75,9.3,10.0)  # gambrel attic window, east end
    for t in (0.2,0.45,0.7,0.9): s.win(((4.3,-1.1),(11.9,1.9)),t,0.9,1.0,3.0); s.win(((4.3,-1.1),(11.9,1.9)),t,0.9,3.9,5.9)
    for seg in (((11.9,1.9),(6.5,14.6)),((6.5,14.6),(-3.4,10.0))):  # wing other faces (stage-5)
        for t in (0.35,0.7): s.win(seg,t,0.9,1.0,3.0); s.win(seg,t,0.9,3.9,5.9)
    for t in (0.3,0.7): s.win(((-11.0,1.0),(-11.0,-9.5)),t,0.9,1.0,3.2); s.win(((-11.0,1.0),(-11.0,-9.5)),t,0.9,4.3,6.6)
    s.chimney(-7.5,-4.2,8.8,12.0,w=1.15,mat='accent'); s.chimney(0.8,-4.2,8.8,12.0,w=1.15,mat='accent')
    s.band(-11.0,4.5,-9.5,1.0,6.7,7.0,mat='trim',off=0.1)
    s.box(-4.35,-2.15,-9.85,-9.45,3.45,3.7,mat='trim')  # segmental-pediment door hood slab
    for u in (-9.45,-6.35,-0.15,2.95): s.pyramid(u,-9.68,0.72,0.2,3.3,3.68,mat='trim')  # triangular window pediments
    s.steps(F,0.5,w=1.8,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/gambrel ridge 10.3m from 2.5-story form + photo; wing eave 6.2m; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
