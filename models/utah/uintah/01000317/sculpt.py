#!/usr/bin/env python3
"""Smith, Francis 'Frank' and Eunice, House (1847 N 3000 W, Vernal).
Evidence: Smith House (1913-14): two-story hipped-roof foursquare-variant brick house on stone foundation, Prairie School influence; central two-story foursquare surrounded on three sides by single-story hipped-roof bungalow portion, wide eaves with grooved planking and stylized dentils, brick stringcourse, full-width east front porch on four brick columns, brick box bay into porch, central brick chimney, hipped dormer rear. Contributing cellar/coop outbuildings not modelled.
MATCH: Nearest footprint 7.6 m, 166 m2, 13.6x16.1 m; size/form convergent with foursquare+wrap; second candidate 18.5 m north rejected as separate building. Score 32.4 (<34) so identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="01000317"; NAME="Smith, Francis 'Frank' and Eunice, House"; GERS="ed0af209-69ab-4643-b012-f1cb4a44b78f"
ANG=0; EAVE=6.4; TOTAL=8.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-109.58708921666668, 40.47322568333333)
FOOTPRINTS=[
 {'gersId': 'ed0af209-69ab-4643-b012-f1cb4a44b78f', 'version': 5, 'outline': [[-109.5870862, 40.4732982], [-109.5871722, 40.4732971], [-109.5871692, 40.4731522], [-109.5870112, 40.4731542], [-109.5870122, 40.4732262], [-109.5870843, 40.4732262], [-109.5870862, 40.4732982]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b53bffd192655bc0ba201109953c4440b407b53a94655bc055e5d6ff943c4440fccd1f2e94655bc0e6835440903c4440b0986c9791655bc0877b1b51903c444098569e9b91655bc0204e16ad923c4440af1f07ca92655bc0204e16ad923c4440b53bffd192655bc0ba201109953c4440",-109.58708921666668,40.47322568333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-7.0272,6.6066,-8.1228,8.016,0,0.6,mat='trim')  # stone foundation
    s.walls(-6.7272,6.3066,-7.8228,7.716,0.6,3.4)  # one-story wrap
    s.roof_hip(-6.7272,6.3066,-7.8228,7.716,3.4,4.9,3.2,over=0.7)  # wide-eaved wrap hip
    s.walls(-4.2,3.0,-5.2,5.2,0.6,6.4)  # central two-story foursquare
    s.roof_hip(-4.2,3.0,-5.2,5.2,6.4,8.4,2.6,over=0.8)
    s.box(3.0,6.0066,-3.4,-0.6,0.6,3.4)  # brick box bay into porch
    W((6.0066,-3.4),(6.0066,-0.6),[0.5],1.6,1.0,2.9)
    W((6.3066,-7.8228),(6.3066,7.716),[0.72],1.0,1.0,2.8)
    W((3.0,-7.8228),(3.0,7.716),[0.32,0.5,0.68],1.0,4.2,5.9)  # upper front windows, regular
    W((-6.7272,7.716),(6.3066,7.716),[0.25,0.55,0.82],1.0,1.0,2.8); W((-6.7272,-7.8228),(6.3066,-7.8228),[0.3,0.65],1.0,1.0,2.8)
    W((-6.7272,-7.8228),(-6.7272,7.716),[0.35,0.65],1.0,1.0,2.8)
    for v in (-6.8,-2.3,2.3,6.8): s.box(5.72,6.52,v-0.4,v+0.4,0.6,3.4,mat='wall')  # four brick porch columns, enlarged
    s.box(3.0,6.65,-7.95,7.85,0.32,0.62,mat='trim')  # concrete porch deck, full east width
    W((6.3066,-7.8228),(6.3066,7.716),[0.5],1.2,0.6,2.9,'door')
    s.band(-6.7272,6.3066,-7.8228,7.716,3.05,3.35,mat='trim',off=0.08)  # stringcourse/dentil cornice
    s.band(-4.2,3.0,-5.2,5.2,6.0,6.4,mat='trim',off=0.1)
    s.chimney(-0.6,0,7.4,8.9,0.9,mat='wall')
    s.dormer(-5.4272,0,'W',3.9,w=1.5,h=1.2,depth=1.4)  # rear hipped dormer (gable approx)
    s.steps(((6.3066,-7.8228),(6.3066,7.716)),0.5,w=1.8,top=0.6,n=3)
    s.brackets(((6.75,-7.8228),(6.75,7.716)),3.35,n=16); s.brackets(((-6.7272,8.15),(6.3066,8.15)),3.35,n=14); s.brackets(((3.45,-5.2),(3.45,5.2)),6.35,n=11)  # Prairie stylized dentils, wrap + foursquare eaves
    s.band(-4.2,3.0,-5.2,5.2,3.35,3.68,mat='trim',off=0.09)  # brick stringcourse at foursquare story break
    W((6.0066,-3.4),(6.0066,-0.6),[0.5],1.6,1.0,2.9); W((3.0,-3.4),(6.0066,-3.4),[0.5],0.95,1.0,2.9); W((3.0,-0.6),(6.0066,-0.6),[0.5],0.95,1.0,2.9)  # box-bay front + side sash into porch
    W((-4.2,5.2),(3.0,5.2),[0.3,0.7],1.0,4.2,5.9); W((-4.2,-5.2),(3.0,-5.2),[0.3,0.7],1.0,4.2,5.9)  # foursquare upper side sash
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 8.6 m from two-story foursquare photo proportion; Overture height 3.3 m is ML single-story read, rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
