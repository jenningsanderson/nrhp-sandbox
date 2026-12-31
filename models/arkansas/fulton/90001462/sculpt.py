#!/usr/bin/env python3
"""Morris, T. H., House (90001462), Jct. of 6th and Bethel Sts., Mammoth Spring.
Evidence: Two-and-one-half story American Foursquare wood frame, weatherboard, cut-stone/brick foundation, hipped composition shingle roof, central hipped dormer 6 panes front + dormers east/west, single-story front porch across almost entire front flat roof balustrades deck+roof, 4 box columns + 2 pilasters, tall wood stair, entry off-centre east, 1/1 windows, front (north) western 1st-floor 77-pane leaded stained glass over large fixed window, east stair stained glass + east 1st-floor stained transom over single pane (stage-5 fix: stained glass modelled in accent amber, regular sash dark; rear ell grouped pair added), 3-sided hipped bay west south, single-story hipped kitchen/lattice porch rear south + shed well-house, 2 brick chimneys (centre + rear exterior). Text PDF; Photos PDF not digitized.
MATCH: nearest score 19.3 dist 20.7m area 153.8m2 OSM+ML L-outline (main + rear ell notch SW) south of NRHP point at 6th/Bethel; rival ML rectangle 27.5m north - identity_held, nearest OSM form chosen. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 12.1m at 0deg, v depth 13.5m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90001462"; NAME='Morris, T. H., House'; GERS="ae7daf0b-a11a-4eca-8e6a-6cef5979436e"
ANG=0; EAVE=7.8; TOTAL=10.2; W=12.1; D=13.5
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.62, 0.4, 0.16, 1]; TEXTURE="wood"
ANCHOR=(-91.54395625,36.49447905)
FOOTPRINTS=[
 {'gersId': 'ae7daf0b-a11a-4eca-8e6a-6cef5979436e', 'version': 2, 'outline': [[-91.543874, 36.4945477], [-91.5440082, 36.494548], [-91.5440085, 36.4944637], [-91.5439861, 36.4944636], [-91.5439863, 36.4944258], [-91.5438744, 36.4944255], [-91.543874, 36.4945477]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000043c9e4d4cee256c0f0e7ca564d3f42405ff0c407d1e256c0af264f594d3f4240bf0f0709d1e256c0924726964a3f4240a13e13abd0e256c0fe874f954a3f424036fee9abd0e256c03aa63858493f42406d4892d6cee256c07b67b455493f424043c9e4d4cee256c0f0e7ca564d3f4240",-91.54395625,36.49447905)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2+2.6,D2,0,EAVE)  # main foursquare block, front north +v
    s.roof_hip(-W2,W2,-D2+2.6,D2,EAVE,TOTAL,inset=3.2,over=0.45)
    s.walls(-1.0,W2,-D2,-D2+2.8,0,3.4)  # rear kitchen/lattice ell
    s.roof_hip(-1.0,W2,-D2,-D2+2.8,3.4,4.6,inset=1.6,over=0.3)
    s.box(-W2-0.9,-W2+0.3,-1.8,1.4,0,3.6)  # west 3-sided bay approx
    s.pyramid(-W2-0.3,-0.2,0.85,1.75,3.6,4.5)
    # Stage 2: openings/features
    F=((-W2,D2),(W2,D2)); Lf=((-W2,-D2+2.6),(W2,-D2+2.6)); Wseg=((-W2,D2),(-W2,-D2+2.6)); Eseg=((W2,-D2+2.6),(W2,D2))
    s.win(F,0.62,1.15,0.4,2.9,'door')
    s.win(F,0.28,1.8,0.9,2.15,mat='roof')  # large single-pane fixed below
    s.win(F,0.28,1.8,2.2,3.15)  # 77-pane leaded stained glass above (accent amber)
    s.win(F,0.86,1.0,0.9,3.0,mat='roof')
    for t in (0.25,0.5,0.78): s.win(F,t,1.0,4.4,6.6,mat='roof')
    for seg in (Wseg,Eseg):
        for t in (0.25,0.75):
            s.win(seg,t,1.0,4.4,6.6,mat='roof'); s.win(seg,t,1.0,0.9,3.0,mat='roof')
    s.win(Eseg,0.5,0.8,3.3,4.3)  # east stair stained glass (documented, accent)
    for t in (0.3,0.7): s.win(Lf,t,1.0,4.4,6.6,mat='roof')
    Ell=(( -1.0,-D2),(W2,-D2))
    for t in (0.42,0.58): s.win(Ell,t,0.9,1.0,2.7,mat='roof')  # rear ell grouped pair
    # Stage 3: materials/refinement
    s.box(-W2+0.3,W2-0.3,D2,D2+2.0,3.45,3.75,mat='roof')  # flat porch roof
    for u in (-4.8,-1.8,1.8,4.8): s.box(u-0.22,u+0.22,D2+1.55,D2+1.99,0.4,3.45,mat='trim')
    s.rail(((-5.4,D2+1.9),(5.4,D2+1.9)),0.5,1.35,n=18)
    s.rail(((-5.4,D2+1.9),(5.4,D2+1.9)),3.75,4.55,n=18)
    s.dormer(0,D2-0.6,'N',7.3,w=1.9,h=1.5,depth=1.6)
    s.dormer(-W2+0.6,1.2,'W',7.3,w=1.7,h=1.4,depth=1.5)
    s.dormer(W2-0.6,1.2,'E',7.3,w=1.7,h=1.4,depth=1.5)
    s.chimney(0,0.8,8.6,10.7,0.75); s.chimney(2.5,-D2+2.4,5.5,8.4,0.7)
    s.steps(F,0.62,w=2.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m/total 10.2m 2.5 storeys + hip roof; ML height 5.8m disregarded.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
