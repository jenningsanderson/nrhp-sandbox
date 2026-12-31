#!/usr/bin/env python3
"""West Greenwich Baptist Church and Cemetery (78000066), West Greenwich Center, Kent County, RI.
Evidence: c.1822-25 modest rectangular one-storey clapboard church, no belfry/steeple, gable end to road, two doors in south gable end (photo 1), stone foundation, small chimney at rear gable peak in photo.
Evidence: All windows double-hung 6/6 with solid wood shutters (shuttered in photo); plain molded Federal gable cornice with returns, wide corner boards, unmolded frieze, cornice-topped wide-board doorways, plain board window trim (vernacular Greek Revival).
Evidence: Single audience room, pulpit opposite entrances; closed high window centre of north/rear wall. Sign board between south doors/windows in photo (lettering not modelled).
Match: Chosen candidate 0 (16ddec36) score 34.2 dist 5.8m area 94.9m2: 9.1m gable front x 10.5m depth rectangle at Plain Meeting House/Liberty Hill intersection converges. Rejected neighbours 89-152m.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 25 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="78000066"; NAME="West Greenwich Baptist Church and Cemetery"; GERS="16ddec36-cad8-4ba1-a58b-b1ba87b09eb0"
ANG=25; EAVE=4.3; TOTAL=7.8
WALL=[0.93, 0.92, 0.88]; ROOF=[0.28, 0.27, 0.26]; ACCENT=[0.2, 0.19, 0.17]; TEXTURE="clapboard"
ANCHOR=(-71.752430575, 41.63788535)
FOOTPRINTS=[
 {'gersId': '16ddec36-cad8-4ba1-a58b-b1ba87b09eb0', 'version': 4, 'outline': [[-71.7523537, 41.6378602], [-71.7524081, 41.6379458], [-71.7525075, 41.6379105], [-71.752453, 41.6378249], [-71.7523537, 41.6378602]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009321229026f051c0c3352d67a5d14440b6af4d7427f051c06ecf3d35a8d14440a99f371529f051c033a31f0da7d14440bcb1a03028f051c088090f3fa4d144409321229026f051c0c3352d67a5d14440",-71.752430575,41.63788535)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-1 massing
    s.walls(-4.6,4.6,-5.3,5.3,0,4.3); s.roof_gable(-4.6,4.6,-5.3,5.3,4.3,7.8,axis="v")
    s.chimney(0,4.7,6.6,8.6,w=0.75,mat="accent")
    # stage-2 identity/openings
    for u in (-2.7,2.7): s.win(((u-0.65,-5.3),(u+0.65,-5.3)),0.5,1.1,0.25,2.85,"door")
    s.win(((-0.6,-5.3),(0.6,-5.3)),0.5,1.0,1.15,3.15); s.win(((-0.6,-5.3),(0.6,-5.3)),0.5,1.0,4.75,6.55)
    for v in (-3.4,-1.15,1.15,3.4):
        s.win(((4.6,v-0.6),(4.6,v+0.6)),0.5,0.95,1.35,3.45); s.win(((-4.6,v-0.6),(-4.6,v+0.6)),0.5,0.95,1.35,3.45)
    s.win(((-0.55,5.3),(0.55,5.3)),0.5,0.9,3.9,5.5)
    for u in (-2.7,2.7): s.steps(((u-0.65,-5.3),(u+0.65,-5.3)),0.5,w=1.6,top=0.4,n=2)
    # stage-3 materials/refinement
    s.band(-4.6,4.6,-5.3,5.3,0,0.55,mat="accent",off=0.08); s.band(-4.6,4.6,-5.3,5.3,4.05,4.32,mat="trim",off=0.1)
    for u in (-4.6,4.6):
        for v in (-5.3,5.3): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.5,4.3,mat="trim")
    for u in (-2.7,2.7): s.box(u-0.85,u+0.85,-5.55,-5.28,2.9,3.12,mat="trim")
    s.box(-0.85,0.85,-5.48,-5.3,3.45,4.05,mat="accent")
    for v in (-3.4,-1.15,1.15,3.4):
        for dv in (-0.72,0.72): s.box(4.58,4.72,v+dv-0.26,v+dv+0.26,1.35,3.45,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3m/total 7.8m from documented storeys/form and nomination photos; Overture height 4.592249393463135.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
