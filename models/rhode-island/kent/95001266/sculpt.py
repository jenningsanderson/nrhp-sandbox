#!/usr/bin/env python3
"""Weaver, Clement--Daniel Howland House (95001266), East Greenwich, Kent County, RI.
Evidence: Clement Weaver-Daniel Howland 1679: story-and-half clapboarded/shingled gable roof, large stone/brick chimney near centre, single-story south ell massive stone end chimney, faces east, asymmetrical five-bay facade, saltbox rear lean-to profile, enclosed entry porch centre east, deeper enclosed porch south corner, 6/6 or 12/12 sash. Photo ph-01 east front: white main right with big chimney, shingled south ell left with end chimney, small gabled entry porch.
Match: Chosen 3313de27 score45.4 dist9.1m area115.9 name-sim 0.58 'Clement Weaver House', plan main N + ell S converges. Rejected cb20f011 (64.3m2 garage E), 91af2347 (46.4m2). Identity: confident named.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="95001266"; NAME="Weaver, Clement--Daniel Howland House"; GERS="3313de27-0229-42f9-ae28-182626101fd5"
ANG=12; EAVE=3.4; TOTAL=6.9
WALL=[0.88, 0.85, 0.78]; ROOF=[0.34, 0.31, 0.28]; ACCENT=[0.42, 0.36, 0.32]; TEXTURE="clapboard"
ANCHOR=(-71.47733779, 41.65913887)
FOOTPRINTS=[
 {'gersId': '3313de27-0229-42f9-ae28-182626101fd5', 'version': 2, 'outline': [[-71.4773009, 41.6590775], [-71.4773169, 41.6591289], [-71.4772835, 41.6591344], [-71.477314, 41.6592373], [-71.4774139, 41.6592208], [-71.4773834, 41.6591179], [-71.4773529, 41.6591229], [-71.4773368, 41.6590713], [-71.4773009, 41.6590775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007df612198cde51c0c503caa65cd4444000d52e5c8cde51c09aacf6555ed44440e8da17d08bde51c094d519845ed4444012fb04508cde51c0d4e649e361d44440f9c907f38dde51c0e66be05861d44440cfa91a738dde51c0a65ab0f95dd44440a6892df38cde51c0b8c5a1235ed44440594ba6af8cde51c0b99dc7725cd444407df612198cde51c0c503caa65cd44440",-71.47733779,41.65913887)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: saltbox main N (ridge offset E), south ell
    s.walls(-4.3,4.3,-1.5,10.2,0,3.4)
    s.roof_shed_u(-4.3,1.2,-1.5,10.2,3.6,6.9); s.roof_shed_u(1.2,4.3,-1.5,10.2,6.9,3.4)
    s.walls(-1.6,1.6,-7.3,-1.4,0,3.1); s.roof_gable(-1.6,1.6,-7.3,-1.4,3.1,5.4,axis="v")
    s.walls(2.6,4.35,2.2,4.4,0,2.7); s.roof_gable(2.6,4.35,2.2,4.4,2.7,3.6,axis="u")
    # STAGE2
    for v in (0.2,1.8,6.2,8.6):
        s.win(((4.3,-1.5),(4.3,10.2)),(v+1.5)/11.7,0.9,1.0,2.7)
    s.win(((4.35,2.2),(4.35,4.4)),0.5,1.05,0.25,2.45,"door")
    for v in (-6.2,-4.2,-2.4): s.win(((1.6,-7.3),(1.6,-1.4)),(v+7.3)/5.9,0.9,0.95,2.55)
    s.win(((1.6,-7.3),(1.6,-1.4)),0.82,0.95,0.25,2.35,"door")
    for u in (-2.5,0.5,3.0):
        s.win(((-4.3,10.2),(4.3,10.2)),(u+4.3)/8.6,0.85,1.0,2.7); s.win(((-4.3,10.2),(4.3,10.2)),(u+4.3)/8.6,0.75,4.2,5.7)
    for v in (1.0,4.0,7.5): s.win(((-4.3,10.2),(-4.3,-1.5)),(v+1.5)/11.7,0.85,0.95,2.5)
    s.chimney(0.7,5.4,6.2,8.3,w=1.35,mat="accent"); s.chimney(0.0,-7.15,4.6,6.6,w=1.25,mat="accent")
    # STAGE3
    s.band(-4.3,4.3,-1.5,10.2,0,0.45,mat="accent",off=0.07); s.band(-1.6,1.6,-7.3,-1.4,0,0.45,mat="accent",off=0.07)
    s.box(4.22,4.42,-1.5,10.2,3.18,3.45,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'East eave 3.4m/ridge 6.9m story-and-half saltbox photo; Overture h7.02 approx ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
