#!/usr/bin/env python3
"""Drumright, Aaron, House (82003678), 403 S. Creek Ave., Drumright.
Evidence: 1920 two-story frame Drumright House, rectangular box ~1400sqft/floor, wide eaves plain hipped composition roof, stone foundation, brick chimney, paired multi-pane double-sash either side of entry up/down on east front, single multi-light doors sidelights, flat-roof one-story south addition post-1957, front porch lines changed.
MATCH: GERS 4b4a02ed-ed29-466f-8109-50eb5457efe4 v4 score 37.3 dist 2.7m area 167.4m2 sources ['Microsoft ML Buildings']; score37.3 dist2.7. Anchor=footprint ring vertex-mean, never NRHP point [-96.60684774799995, 35.98557821800006].
Frame: ANG 0 (u=east width 13.0m, v=north depth 13.3m), front E. Bbox centre offset (1.30,-1.28)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003678"; NAME="Drumright, Aaron, House"; GERS="4b4a02ed-ed29-466f-8109-50eb5457efe4"
ANG=0.0; EAVE=6.6; TOTAL=9.0; W=13.0; D=13.3; CX=1.304; CY=-1.284
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.55, 0.35, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-96.60676218,35.98563032)
FOOTPRINTS=[{'gersId': '4b4a02ed-ed29-466f-8109-50eb5457efe4', 'version': 4, 'outline': [[-96.6068201, 35.9856768], [-96.6068174, 35.9855585], [-96.6066753, 35.9855606], [-96.606678, 35.9856789], [-96.6068201, 35.9856768]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008c03f923d62658c085364aa82afe414033e9a518d62658c0bde5eac726fe4140a032a3c4d32658c0f29c88d926fe4140f94cf6cfd32658c0bbede7b92afe41408c03f923d62658c085364aa82afe4140",-96.60676218,35.98563032)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((W2,-D2),(W2,D2)); Bk=((-W2,D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.45)
    # Stage 2: openings/bay rhythm (3 bays x 2 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(2):
            for i in range(3): s.win(F,(i+0.5)/3,1.15,0.55+fl*3.30,2.75+fl*3.30)
    for fl in range(2):
            for i in range(3): s.win(Bk,(i+0.5)/3,1.05,0.6+fl*3.30,2.70+fl*3.30)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.win(F,0.5,1.25,0.25,2.8,'door'); s.win(F,0.5,1.25,3.7,6.1,'door')
    for t in (0.22,0.78): s.win(F,t,1.7,1.1,2.9); s.win(F,t,1.7,4.0,6.0)
    s.box(-W2+1,W2-1,-D2-3.2,-D2,0,3.1,mat='wall')  # south flat-roof addition
    s.chimney(2.5,1.5,7.8,9.5,0.75)
    s.box(W2,W2+1.9,-2.6,2.6,0.35,0.6,mat='trim')
    for v in (-2.3,2.3): s.column(W2+1.7,v,0.6,3.3,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.0m from nomination form/story count + photo proportion; Overture height 5.131187438964844 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
