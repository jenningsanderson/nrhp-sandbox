#!/usr/bin/env python3
"""District Six Schoolhouse (77000093), Shoreham, Addison County, VT.
Evidence: District Six Schoolhouse: small 20x25ft 1-story gable-roof coursed limestone rubble, wood-shingle roof (Sec.7).
Evidence: Front gable door and small window in deep reveals, arched opening in gable peak, marble block, corbelled brick chimney at ridgeline.
Match: matched (score 37.4, 2.6m). Chosen f5df9b57-9ef2-433d-a8e6-6746f795e850 score 37.4 dist 2.6m.
Footprint problem: footprint 10.2x8.9m larger than documented 25x20ft; model rooted in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 44.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="77000093"; NAME='District Six Schoolhouse'; GERS="f5df9b57-9ef2-433d-a8e6-6746f795e850"
ANG=44.9; EAVE=3.2; TOTAL=5.6
WALL=[0.71, 0.68, 0.61]; ROOF=[0.55, 0.47, 0.38]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="stone"
ANCHOR=(-73.29675843999999, 43.93098972)
FOOTPRINTS=[
 {'gersId': 'f5df9b57-9ef2-433d-a8e6-6746f795e850', 'version': 1, 'outline': [[-73.2967434, 43.9309189], [-73.2966534, 43.9309839], [-73.2967324, 43.9310409], [-73.296739, 43.9310361], [-73.2967463, 43.9310308], [-73.2967464, 43.9310308], [-73.2968224, 43.9309759], [-73.2968204, 43.9309744], [-73.296798, 43.9309583], [-73.2967827, 43.9309472], [-73.2967434, 43.9309189]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000729307d8fd5252c0395dbb5928f74540d2cf8a5efc5252c020cdfd7a2af74540786ae4a9fd5252c0845e24592cf74540a81c93c5fd5252c09c72e0302cf74540606d31e4fd5252c0ccc86a042cf745402bcd9ce4fd5252c0ccc86a042cf74540182e6123ff5252c09deee1372af7454048b2fd1aff5252c0e4b44c2b2af745402ae109bdfe5252c04a383ea429f7454030a1dd7cfe5252c0c126214729f74540729307d8fd5252c0395dbb5928f74540",-73.29675843999999,43.93098972)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-4.7,5.5,-6.4,2.5,0,3.2)
    s.roof_gable(-4.7,5.5,-6.4,2.5,3.2,5.6,axis='v')
    # identity/openings
    W(((5.5,2.5),(-4.7,2.5)),[0.5],1.0,1.0,2.6,'rect')
    W(((-4.7,2.5),(-4.7,-6.4)),[0.25, 0.75],1.05,1.0,2.7,'rect')
    W(((5.5,-6.4),(5.5,2.5)),[0.25, 0.75],1.05,1.0,2.7,'rect')
    s.win(((-4.7,-6.4),(5.5,-6.4)),0.30,1.05,0.12,2.45,'door')
    s.win(((-4.7,-6.4),(5.5,-6.4)),0.72,0.85,1.15,2.55); s.win(((-4.7,-6.4),(5.5,-6.4)),0.5,0.72,4.05,4.95,'arch')
    s.chimney(0.4,-1.95,4.9,6.5,w=0.58,mat='wall')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-4.7,5.5,-6.4,2.5,0,0.4,mat='trim',off=0.07)
    s.box(-2.35,-0.95,-6.62,-6.38,0,2.62,mat='trim'); s.box(2.15,3.05,-6.62,-6.38,0.95,2.72,mat='trim')
    s.box(3.6,4.5,-6.75,-6.35,0.9,1.75,mat='trim'); s.box(-0.02,0.82,-2.37,-1.53,6.05,6.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/ridge 5.6m; Overture height 5.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
