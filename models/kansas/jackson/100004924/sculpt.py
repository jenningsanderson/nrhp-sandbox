#!/usr/bin/env python3
"""Delia State Bank (100004924), 501 Washington Ave., Delia.
Evidence: ca.1920 one-part commercial block, 22x60ft, east main facade two bays: recessed door (south bay) with leaded transom, two large fixed storefront windows with leaded gridded upper third (north bay); tri-colored red brick east/south with white glazed brick bulkhead/beltcourse/signband; south elevation four 1/1 double-hung wood windows + wood door with transom + two small basement windows west end; north structural clay tile blank; west CMU/vertical boards; hipped asphalt roof (2011, altered), 12ft ceilings. KHRI nomination text+Photos 1-4 viewed (NPS pdfhost not digitized).
MATCH: score 90.0 point-in-footprint, margin 56.1 over 171.8m2 neighbour north; 18.9x8.2m vs documented 18.3x6.7m (footprint ~1.5m wide N-S, flagged). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east 18.9m at 0.4deg, v north 8.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100004924"; NAME="Delia State Bank"; GERS="69c8441c-a639-44a2-81d6-d5516788e85e"
ANG=0.4; EAVE=4.6; TOTAL=5.0; W=18.9; D=8.2
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.35, 0.25, 0.2, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-95.96751545,39.241045400000004)
FOOTPRINTS=[
 {'gersId': '69c8441c-a639-44a2-81d6-d5516788e85e', 'version': 4, 'outline': [[-95.967625, 39.2410078], [-95.9674051, 39.2410091], [-95.9674059, 39.241083], [-95.9676258, 39.2410817], [-95.967625, 39.2410078]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b0726891edfd57c05b8af557d99e4340f39e14f7e9fd57c0ea44dd62d99e4340479d6ffae9fd57c0904fc8cedb9e43400371c394edfd57c00195e0c3db9e4340b0726891edfd57c05b8af557d99e4340",-95.96751545,39.241045400000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=3.2,over=0.3)
    E=((W2,-D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); Ws=((-W2,D2),(-W2,-D2))
    s.win(E,0.22,1.1,0.1,2.9,'door'); s.win(E,0.22,1.1,3.0,3.7)  # recessed door + leaded transom, south bay
    s.win(E,0.50,1.55,0.7,2.75); s.win(E,0.74,1.55,0.7,2.75)  # two fixed storefront windows, north bay
    for t in (0.44,0.50,0.56,0.68,0.74,0.80): s.win(E,t,0.42,2.85,3.7)  # leaded gridded upper third
    for t in (0.22,0.42,0.60,0.76): s.win(S,t,0.95,1.2,3.1)  # four 1/1 south windows, east to west
    s.win(S,0.90,1.0,0.1,2.9,'door')  # south wood door, west end
    for t in (0.82,0.93): s.win(S,t,0.7,0.25,0.85)  # two small south basement windows, west end
    for i in range(9):  # west CMU/vertical-board elevation, no invented windows
        v=-D2+0.5+i*0.9; s.box(-W2-0.07,-W2,v-0.09,v+0.09,0,EAVE,mat='trim')
    s.box(-W2,W2,D2,D2+0.07,0,EAVE,mat='roof')  # north structural clay-tile blank wall
    s.band(-W2,W2,-D2,D2,3.85,4.05,mat='trim',off=0.07)  # white glazed beltcourse
    s.box(W2,W2+0.09,-3.2,3.2,4.15,4.6,mat='trim')  # white glazed signband, east facade
    for v in (-1.7,1.7): s.box(W2+0.09,W2+0.13,v-1.25,v+1.25,4.24,4.51,mat='wall')  # outlined signband rectangles
    s.box(W2,W2+0.09,0.2,3.6,0.0,0.65,mat='trim')  # storefront bulkhead
    # no chimneys: absent in Photos 3-8 (stage-5 fix)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.0m near-flat hip per photos; see README heights note.",photo_credit="NRHP nomination/KHRI photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
