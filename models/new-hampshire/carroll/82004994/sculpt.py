#!/usr/bin/env python3
"""Eastern Slope Inn (82004994), Main St., North Conway.
Evidence read/viewed: NPS nomination Section 7 (OCR text) + Photos PDF page 1 rendered/viewed. 1926 three-story hip-roofed wood-frame T-plan inn, main elevation 190 ft, rear wing 125 ft, Southern Colonial/Mount Vernon inspired; 13 pairs of windows across facade, mostly 8/1 sash, three-story pilasters at end bays, tall central portico on four Corinthian columns over three central bays, modillioned cornice, stucco tympanum with elliptical window, Venetian central window, semi-elliptical fan over door, pale red asphalt shingle roof, eight gable dormers with 6/6 sash on front slope, square balustraded observation platform at roof intersection, first-floor piazza (eastern half enclosed). Photo 1 viewed: white clapboard, dark roof in photo, portico, dormers, pergola piazza.
MATCH: confident: exact Overture name Eastern Slope Inn, point-in-footprint, score 115. Chosen 36aa830c-d481-4cc9-a6c5-aaffd8a934e1 v2 score 115.0 dist 0.0m area 1782m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean, never NRHP point [-71.12975035299996, 44.05442478600003].
Frame: u at 27.9deg, front toward +v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82004994"; NAME="Eastern Slope Inn"; GERS="36aa830c-d481-4cc9-a6c5-aaffd8a934e1"
ANG=27.9; EAVE=10.2; TOTAL=13.8
WALL=[0.94, 0.93, 0.88, 1]; ROOF=[0.45, 0.25, 0.22, 1]; ACCENT=[0.25, 0.28, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-71.12973126428571,44.054385857142854)
FOOTPRINTS=[
 {'gersId': '36aa830c-d481-4cc9-a6c5-aaffd8a934e1', 'version': 2, 'outline': [[-71.130138, 44.0541736], [-71.1299143, 44.0542592], [-71.1297138, 44.0543366], [-71.1296116, 44.0541998], [-71.1295767, 44.0541527], [-71.1293882, 44.0542249], [-71.129523, 44.0544068], [-71.1294725, 44.0544262], [-71.129566, 44.0545523], [-71.1296129, 44.0545343], [-71.1297419, 44.0547083], [-71.129928, 44.0546371], [-71.1298098, 44.0544776], [-71.130241, 44.0543126], [-71.130138, 44.0541736]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000e17d552e54c851c03e271829ef0646401872118450c851c0e9c028f7f1064640c1351c3b4dc851c0e8fc6f80f4064640aacb738e4bc851c09139e004f0064640b63412fc4ac851c0bcbec579ee06464040df71e547c851c07f106ed7f00646401c45d61a4ac851c00b5751cdf6064640cf4e064749c851c0d5850e70f70646401b2b31cf4ac851c0f635dc91fb064640f1a8e7934bc851c05081ddfafa064640f05af8b04dc851c0eea87bae000746406cb587bd50c851c0fbd23659fe064640d26cc3cd4ec851c0aa2e3b1ff90646404be658de55c851c060611cb7f3064640e17d552e54c851c03e271829ef064640",-71.12973126428571,44.054385857142854)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1 massing: main bar u -39.8..20.3 (60.1m) v -5.5..11.9; rear T wing
    # u -0.9..15.9 to v 31.9; subordinate south block in footprint (post-nomination
    # addition, modelled lower so footprint is honoured without inventing 1926 form).
    s.walls(-39.8,20.3,-5.5,11.9,0,10.2); s.roof_hip(-39.8,20.3,-5.5,11.9,10.2,13.2,8.0,over=0.45)
    s.walls(-0.9,15.9,5.0,31.9,0,10.2); s.roof_hip(-0.9,15.9,5.0,31.9,10.2,13.0,6.0,over=0.4)
    s.walls(-1.2,15.9,-28.6,-5.5,0,7.0); s.roof_hip(-1.2,15.9,-28.6,-5.5,7.0,9.0,6.0,over=0.35)
    # central portico (centre u=-9.8) projecting from front v=-5.5
    s.roof_gable(-18.8,-0.8,-10.2,-4.0,11.0,13.8,axis="v",over=0.3)
    for u in (-17.8,-12.4,-7.0,-1.8): s.column(u,-9.6,0,11.0,0.32)
    s.box(-18.8,-0.8,-10.2,-9.2,10.4,11.0,mat='trim')
    # first-floor piazza/pergola across front
    s.roof_shed_v(-39.8,20.3,-7.6,-5.5,3.3,3.9,over=0.15)
    # STAGE2 openings/features
    F=((-39.8,-5.5),(20.3,-5.5)); Bk=((20.3,11.9),(-39.8,11.9))
    for i in range(13):
        u=-36.5+i*4.45; t=(u+39.8)/60.1
        s.win(F,t,1.7,0.9,3.1); s.win(F,t,1.7,4.3,6.7); s.win(F,t,1.7,7.5,9.8)
    s.win(F,( -9.8+39.8)/60.1,1.9,0.2,3.4,'door')
    s.win(F,(-9.8+39.8)/60.1,2.2,7.5,9.9,'arch')  # Venetian centre
    for i in range(10):
        t=0.06+i*0.098; s.win(Bk,t,1.5,4.3,6.7); s.win(Bk,t,1.5,7.5,9.8)
    for v in (-1.0,3.2,7.4):
        s.win(((-39.8,11.9),(-39.8,-5.5)),(11.9-v)/17.4,1.5,4.3,6.7)
        s.win(((20.3,-5.5),(20.3,11.9)),(v+5.5)/17.4,1.5,4.3,6.7)
    for i in range(8): s.dormer(-34.0+i*6.8,-3.6,'S',10.6,w=1.5,h=1.7,depth=1.6)
    for u in (-36.0,-28.0,-20.0,-12.0,-4.0,4.0,12.0,18.0): s.column(u,-7.3,0,3.3,0.13)
    # rear wing + south block windows
    for v in (15.0,20.0,25.0,29.5):
        s.win(((15.9,5.0),(15.9,31.9)),(v-5.0)/26.9,1.5,4.3,6.7)
        s.win(((-0.9,31.9),(-0.9,5.0)),(31.9-v)/26.9,1.5,4.3,6.7)
    for i in range(4):
        u=1.5+i*4.2; s.win(((u,-28.6),(u+0.1,-28.6)),0.5,1.6,1.0,3.0); s.win(((u,-28.6),(u+0.1,-28.6)),0.5,1.6,4.2,6.4)
    # STAGE3 refinement
    s.band(-39.8,20.3,-5.5,11.9,9.7,10.2,mat='trim',off=0.14)
    s.band(-39.8,20.3,-5.5,11.9,3.55,3.85,mat='trim',off=0.1)
    for u in (-39.5,20.0,-18.5,-1.0): s.box(u-0.35,u+0.35,-5.75,-5.35,0,10.2,mat='trim')  # pilasters
    s.win(((-12.0,-10.05),(-7.6,-10.05)),0.5,1.1,11.6,12.7,'disc')  # elliptical tympanum window
    s.box(3.0,12.0,5.0,12.0,13.0,13.45,mat='trim')  # observation platform
    s.rail(((3.0,12.0),(12.0,12.0)),13.45,14.1,n=10); s.rail(((3.0,5.0),(12.0,5.0)),13.45,14.1,n=10)
    s.chimney(-24.0,3.2,11.5,14.2,w=1.0,mat='accent'); s.chimney(7.5,22.0,11.5,14.0,w=1.0,mat='accent')
    s.steps(F,(-9.8+39.8)/60.1,w=4.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 13.8m from nomination form, stated dimensions where given, and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
