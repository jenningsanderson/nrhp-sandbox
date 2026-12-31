#!/usr/bin/env python3
"""Crow, Oscar, House (92001343), 404 Washington St., Star City.
Evidence: 1929 single-story Craftsman wood-frame house, novelty siding on brick piers, asphalt gable roof exposed rafters, no masonry chimneys, gable-end east front recessed porch on 2 box columns with balustrade, rectangular vent in pediment, central single-leaf entry flanked by 3/1 windows; north side 4 irregular 3/1 windows; south 2 windows; west recessed porch, door north flanked by pairs of 6/6, projecting porch roof on 4 turned posts. Photos in Text PDF viewed (front/sides). Garage/tool shed contributing, not modelled.
MATCH: Chosen candidate idx1 score 32.4 dist 7.6m area 105.1m2, explicitly rejecting nearest idx0 (32.7/7.3m, 148.9m2 L-plan too wide for shotgun-like plan): chosen 13.3x8.0m E-W rectangle + ML height 5.0m matches gable-end-front single-story form. Margin negligible: identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 13.3m at -2deg, v depth 8.0m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92001343"; NAME='Crow, Oscar, House'; GERS="b3d6fc66-7045-409d-8816-846e4e7ea38d"
ANG=-2; EAVE=3.2; TOTAL=5.2; W=13.3; D=8.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-91.84757255,33.93912535)
FOOTPRINTS=[
 {'gersId': 'b3d6fc66-7045-409d-8816-846e4e7ea38d', 'version': 4, 'outline': [[-91.8476432, 33.9391632], [-91.8476465, 33.9390921], [-91.8475019, 33.9390875], [-91.8474986, 33.9391586], [-91.8476432, 33.9391632]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000050ab43c93ff656c0a9cdee7f36f8404068041bd73ff656c04bb7802b34f8404010f39b783df656c08c4aea0434f84040f899c46a3df656c0ea60585936f8404050ab43c93ff656c0a9cdee7f36f84040",-91.84757255,33.93912535)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    F=((W2,-D2),(W2,D2)); Bk=((-W2,D2),(-W2,-D2)); Lf=((-W2,-D2),(W2,-D2)); Rt=((W2,D2),(-W2,D2))
    s.win(F,0.5,1.1,0.2,2.5,'door'); s.win(F,0.22,0.95,0.9,2.5); s.win(F,0.78,0.95,0.9,2.5)
    for t in (0.18,0.42,0.66,0.88): s.win(Rt,t,0.9,0.9,2.5)
    for t in (0.72,0.88): s.win(Lf,t,0.9,0.9,2.5)
    s.win(Bk,0.72,1.05,0.2,2.45,'door')
    for t in (0.18,0.32,0.46): s.win(Bk,t,0.85,0.9,2.4)
    s.box(W2-0.12,W2+0.05,-0.55,0.55,3.85,4.35,mat='accent')  # pediment vent
    # Stage 3: materials/refinement
    for v in (-2.6,2.6): s.box(W2+0.55,W2+0.95,v-0.2,v+0.2,0,2.95,mat='trim')  # box porch columns
    s.box(W2+0.2,W2+1.15,-3.3,3.3,2.95,3.25,mat='roof')  # recessed porch roof edge
    s.rail(((W2+0.85,-2.6),(W2+0.85,-0.8)),0.15,0.95,n=6); s.rail(((W2+0.85,0.8),(W2+0.85,2.6)),0.15,0.95,n=6)
    for v in (-3.0,-1.0,1.0,3.0): s.column(-W2-1.15,v,0,2.7,0.09)
    s.roof_shed_u(-W2-1.5,-W2,-D2+0.3,D2-0.3,2.7,3.15,over=0.15)  # west porch roof
    s.brackets(Lf,3.15,n=10); s.brackets(Rt,3.15,n=10)
    s.steps(F,0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/total 5.2m single storey + gable, consistent ML height 5.0m.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
