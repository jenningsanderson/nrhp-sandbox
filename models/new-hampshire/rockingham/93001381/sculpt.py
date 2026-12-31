#!/usr/bin/env python3
"""Wiggin Memorial Library (93001381), Jct. of Portsmouth Ave. (NH 101) and Stratham Rd., SE corner, Stratham.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-rockingham-10).
1912 one-story rectangular rubble-stone library, split granite trim, slate gable roof, two cross gables front and rear, projecting NW portico 4 monolithic granite Doric columns/architrave on 5-step stereobate, recessed porch door flanked 1/1 sash, flanking pavilions triple windows segmental arches, ends two windows flanking chimney corbelled rising ~3ft above ridge, rear triple groups x3, basement windows, water table. Photos 1 front NW and 2 side/rear viewed.
MATCH (confident): Top candidate score 62.4, dist 2.6m, 156.7m2, named Stratham Historical Society (present use of Wiggin Library), gabled. REJECTED f55328bf Stratham Fire Department 1588m2 behind it, named in nomination as separate rear building.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 36deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93001381"; NAME="Wiggin Memorial Library"; GERS="66771062-8dd6-4297-a94b-f0d82f03e2dd"
ANG=36; EAVE=3.8; TOTAL=6.6
WALL=[0.52, 0.47, 0.42, 1]; ROOF=[0.3, 0.34, 0.4, 1]; ACCENT=[0.25, 0.3, 0.34, 1]; TEXTURE="stone"
ANCHOR=(-70.91134912999999,43.0251432)
FOOTPRINTS=[
 {'gersId': '66771062-8dd6-4297-a94b-f0d82f03e2dd', 'version': 2, 'outline': [[-70.9112213, 43.0251421], [-70.9113107, 43.025207], [-70.9113603, 43.0251704], [-70.9113691, 43.0251767], [-70.9113932, 43.0251589], [-70.9114161, 43.025142], [-70.9114073, 43.0251356], [-70.9114407, 43.025111], [-70.9113513, 43.0250462], [-70.9112213, 43.0251421]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000caba247351ba51c05aa038db37834540ac3f1dea52ba51c0ad50a4fb39834540dbd726ba53ba51c0e3699ec83883454070c50fdf53ba51c0848f77fd38834540fff2244454ba51c0075a26683883454010a331a454ba51c0c6e061da378345407bb5487f54ba51c090fbb1a43783454093af5f0b55ba51c08be255d636834540b22a679453ba51c0cdf1c0b634834540caba247351ba51c05aa038db37834540",-70.91134912999999,43.0251432)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.0,8.0,-6.0,2.6,0,EAVE); s.roof_gable(-8.0,8.0,-6.0,2.6,EAVE,TOTAL,axis='u',over=0.35)
    for a,b in ((-6.5,-2.5),(2.5,6.5)):
        s.walls(a,b,-6.2,3.0,0,EAVE); s.roof_gable(a,b,-6.2,3.0,EAVE,6.2,axis='v',over=0.3)  # cross-gable pavilions
    s.box(-2.4,2.4,2.6,4.35,0,0.8,mat='trim')  # stereobate
    for u in (-1.9,-0.65,0.65,1.9): s.column(u,4.1,0.8,3.55,0.19)
    s.box(-2.4,2.4,2.6,4.4,3.55,4.05,mat='trim')  # architrave/portico roof
    s.chimney(-7.7,-1.7,3.0,7.5,w=1.0,mat='wall'); s.chimney(7.7,-1.7,3.0,7.5,w=1.0,mat='wall')

    for a,b in ((-6.5,-2.5),(2.5,6.5)):
        for t in (0.22,0.5,0.78): s.win(((a,3.0),(b,3.0)),t,0.85,1.25,3.05,'arch')
        s.win(((a,3.0),(b,3.0)),0.5,0.8,0.25,0.95)  # basement
    s.win(((-2.4,2.6),(2.4,2.6)),0.5,1.1,0.8,3.2,'door')
    for t in (0.18,0.82): s.win(((-2.4,2.6),(2.4,2.6)),t,0.8,1.3,3.1)
    for c in (-4.5,0,4.5):
        for du in (-1.1,0,1.1): s.win(((c-2.0,-6.2),(c+2.0,-6.2)),(du+2.0)/4.0,0.85,1.25,3.05)
    for u in (-8.0,8.0):
        seg=((u,2.6),(u,-6.0))
        for t in (0.22,0.78): s.win(seg,t,0.9,1.25,3.05)
    s.win(((-8.0,2.6),(-8.0,-6.0)),0.22,0.8,0.25,0.95); s.win(((-8.0,2.6),(-8.0,-6.0)),0.78,0.8,0.25,0.95)

    s.band(-8.0,8.0,-6.0,2.6,0.75,1.05,mat='trim',off=0.1)  # water table
    s.band(-8.0,8.0,-6.0,2.6,3.55,3.85,mat='trim',off=0.1)
    for u in (-6.5,-2.5,2.5,6.5): s.box(u-0.22,u+0.22,2.85,3.25,3.2,3.65,mat='trim')  # corbels
    s.steps(((-2.4,4.35),(2.4,4.35)),0.5,w=3.6,top=0.8,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.6m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
