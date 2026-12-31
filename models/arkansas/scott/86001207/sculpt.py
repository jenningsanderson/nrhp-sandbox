#!/usr/bin/env python3
"""Mount Pleasant Methodist Church (86001207), AR 248, Waldron.
Evidence: 1891 one-story rectangular frame church, cut fieldstone foundation, horizontal weatherboards, steep asphalt-shingle gable roof, plain trim/cornerboards. Front (north) projecting one-third-width narthex with central double door, single double-pane transom, gable roof; square bell tower projects from narthex, pierces front gable ridge, pyramid roof, simple finial, louvered vents below cornice on three sides, original cast-iron bell. Single 6/1 window each side of narthex; five symmetrically placed 6/1 windows on east and west elevations. Full rear shed addition 1964, low-pitched shed roof, novelty siding. Photo: front/side elevation viewed; Photos PDF placeholder.
MATCH: Chosen score 90.0 point-in-footprint, area 254 m2, margin 72.5. Footprint 16.8x15.1 m is wider than the nave in photos (likely ML widening/merging); nave modelled 10.4 m wide centred in footprint, footprint_problem too-big flagged.
Frame: u width 16.8 m at 1.5 deg, v depth 15.1 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001207"; NAME="Mount Pleasant Methodist Church"; GERS="91e494e0-3965-4e76-9e99-9b206b94e5dd"
ANG=1.5; EAVE=4.2; TOTAL=7.0; W=16.8; D=15.1
WALL=[0.9, 0.89, 0.85, 1]; ROOF=[0.3, 0.3, 0.31, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.0242055,34.9229005)
FOOTPRINTS=[{'gersId': '91e494e0-3965-4e76-9e99-9b206b94e5dd', 'version': 2, 'outline': [[-94.0241156, 34.9229708], [-94.0242998, 34.9229668], [-94.0242955, 34.9228303], [-94.0241112, 34.9228342], [-94.0241156, 34.9229708]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b354281c8b8157c0dc943ce8237641402893bf208e8157c09aa5aec623764140287cb60e8e8157c00221a34d1f764140e8ddb3098b8157c0ae505a6e1f764140b354281c8b8157c0dc943ce823764140",-94.0242055,34.9229005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.2,5.2,-D2+2.2,D2-1.8,0,EAVE)
    s.roof_gable(-5.2,5.2,-D2+2.2,D2-1.8,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-1.9,1.9,D2-1.8,D2,0,3.6)
    s.roof_gable(-1.9,1.9,D2-1.8,D2,3.6,5.0,axis='v',over=0.25)
    s.walls(-5.2,5.2,-D2,-D2+2.2,0,3.0)
    s.roof_shed_v(-5.2,5.2,-D2,-D2+2.2,2.7,3.35,over=0.2)
    # Stage 2: openings/features
    NF=((-1.9,D2),(1.9,D2)); s.win(NF,0.5,1.5,0.15,2.6,'door')
    for t in (0.16,0.34,0.5,0.66,0.84):
     s.win(((-5.2,-D2+2.2),(-5.2,D2-1.8)),t,0.85,1.2,3.4)
     s.win(((5.2,D2-1.8),(5.2,-D2+2.2)),t,0.85,1.2,3.4)
    FF=((-5.2,D2-1.8),(5.2,D2-1.8)); s.win(FF,0.18,0.85,1.2,3.4); s.win(FF,0.82,0.85,1.2,3.4)
    # Stage 3: materials/refinement
    s.box(-0.85,0.85,D2-2.5,D2-0.8,4.6,8.6,mat='wall')
    s.pyramid(0,D2-1.65,1.05,1.05,8.6,10.1,mat='roof')
    s.column(0,D2-1.65,10.0,10.7,0.04,mat='accent')
    for seg in (((-0.85,D2-0.8),(0.85,D2-0.8)),((-0.85,D2-2.5),(-0.85,D2-0.8)),((0.85,D2-0.8),(0.85,D2-2.5))): s.win(seg,0.5,0.7,7.2,8.3)
    s.band(-5.2,5.2,-D2+2.2,D2-1.8,0,0.45,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2 m/ridge 7.0 m, tower to approx 10.7 m, from one-story form and photo proportion; Overture height 5.33 m is below ridge.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
