#!/usr/bin/env python3
"""Newton County Jail (94001414), Jct. of Spring and Elm Sts., Jasper.
Evidence: 1902-03 two-storey stone masonry jail, native Ozark tradition with minimal Italianate influence, rough-hewn stone, flat built-up tar roof behind stone parapet, continuous stone foundation, two stone chimneys behind parapet, raised stone orbs/balls at cornice corners, dentil cornice frieze, projecting watertable at first-storey floor level. West/front: central single-leaf entrance via low stone steps, two rectangular 2/2 windows with security bars symmetrically placed, second storey single central arched opening with paired windows, arched transom, stone lintel and central keystone. North: two windows each floor flanking chimney. South: single window each floor west of chimney, second-floor window, first-floor entrance. East obscured by later single-story concrete-block addition. Section 7 text read; Photos PDF placeholder.
MATCH: Chosen score 39.7, dist 0.3 m, area 171 m2, margin 15.1 over 77 m2 neighbour; sheriff-office candidate rejected by name/dist. Irregular footprint includes east addition; main block modelled 17x11 m in footprint frame with lower east addition, complex flagged.
Frame: u width 17.0 m at 19.4 deg, v depth 11.0 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001414"; NAME="Newton County Jail"; GERS="45bb159a-11d6-4639-b9f5-28a320644db2"
ANG=19.4; EAVE=7.4; TOTAL=7.9; W=17.0; D=11.0
WALL=[0.66, 0.6, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.5, 0.45, 0.38, 1]; TEXTURE="stone"
ANCHOR=(-93.1867080,36.0088203)
FOOTPRINTS=[{'gersId': '45bb159a-11d6-4639-b9f5-28a320644db2', 'version': 4, 'outline': [[-93.1865964, 36.0087881], [-93.1866432, 36.0088948], [-93.1867087, 36.008876], [-93.1866901, 36.0088336], [-93.1868188, 36.0087967], [-93.1867906, 36.0087324], [-93.1865964, 36.0087881]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000049e30632f14b57c0070cedf71f014240550152f6f14b57c05f8dfd76230142403c180c09f34b57c012dc48d9220142402b7f08bbf24b57c0908d9b7521014240ca11d7d6f44b57c00768114020014240d08c8f60f44b57c03235ae241e01424049e30632f14b57c0070cedf71f014240",-93.1867080,36.0088203)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+1.5,W2-2.5,-D2,D2,0,EAVE)
    s.box(-W2+1.35,W2-2.35,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.walls(W2-2.5,W2+0.5,-D2+1.0,D2-1.0,0,3.4)
    s.box(W2-2.6,W2+0.6,-D2+0.9,D2-0.9,3.4,3.65,mat='roof')
    # Stage 2: openings/features
    WF=((-W2+1.5,D2),(-W2+1.5,-D2)); s.win(WF,0.5,1.2,0.25,2.7,'door')
    s.win(WF,0.22,1.0,1.1,2.9); s.win(WF,0.78,1.0,1.1,2.9)
    s.win(WF,0.5,1.9,4.3,6.9,'arch')
    for seg in (((-W2+1.5,D2),(W2-2.5,D2)),((W2-2.5,-D2),(-W2+1.5,-D2))):
     for t in (0.3,0.7): s.win(seg,t,1.0,1.1,2.9); s.win(seg,t,1.0,4.4,6.4)
    s.win(((W2-2.5,-D2),(-W2+1.5,-D2)),0.85,1.1,0.2,2.6,'door')
    # Stage 3: materials/refinement
    s.band(-W2+1.5,W2-2.5,-D2,D2,6.9,7.25,mat='trim',off=0.1)
    s.band(-W2+1.5,W2-2.5,-D2,D2,0.85,1.1,mat='trim',off=0.09)
    for u,v in ((-W2+1.5,-D2),(-W2+1.5,D2),(W2-2.5,-D2),(W2-2.5,D2)): s.cyl(u,v,0.32,TOTAL,TOTAL+0.55,mat='trim',seg=10)
    s.chimney(-1.0,D2-1.2,7.4,9.0,0.8,mat='wall'); s.chimney(2.5,-D2+1.2,7.4,9.0,0.8,mat='wall')
    s.steps(((-W2+1.5,D2),(-W2+1.5,-D2)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4 m/parapet 7.9 m from two-storey form; Overture height 4.85 m appears low and was not used.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
