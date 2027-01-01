#!/usr/bin/env python3
"""Davis, E. C., House (84001648), 406 Grant St., Crookston.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1879-80 Italianate house, yellow brick made on site, nearly square two-story main section with 1.5-story rectangular rear wing, two-story semi-octagonal bay off east side, double-sash windows between decorative wood panels / segmental-arched openings, brick sills and hood molds, low hipped main roof, gabled rear wing, wide eaves on large paired scroll brackets, exaggerated round arch at front roofline enclosing porthole window, second porthole on east rear wing, two chimneys, front single panelled door left of two windows under frame porch extending width of front facade. Photo 1 viewed.
MATCH: score 24.5, dist 15.5m, area 255.2m2, margin 9.7; nearest <=25m assumptive (identity_held, road match unverified). Footprint main+rear wing+east bay protrusion matches nomination plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.2deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001648"; NAME="Davis, E. C., House"; GERS="cbd5a078-6dd3-436e-9d23-4ad25f9c874f"
ANG=0.2; EAVE=7.0; TOTAL=9.4
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.60540121,47.78283610)
FOOTPRINTS=[
 {'gersId': 'cbd5a078-6dd3-436e-9d23-4ad25f9c874f', 'version': 2, 'outline': [[-96.6053589, 47.7829419], [-96.6054534, 47.7829417], [-96.6054532, 47.7828948], [-96.6055007, 47.7828947], [-96.6055002, 47.7827803], [-96.6054827, 47.7827803], [-96.6054825, 47.7827318], [-96.6053641, 47.782732], [-96.6053644, 47.7827952], [-96.6053404, 47.7827953], [-96.6053404, 47.7828152], [-96.6053085, 47.7828153], [-96.6053088, 47.7828935], [-96.6053587, 47.7828934], [-96.6053589, 47.7829419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000ec754133be2658c08495af7037e4474021109ebfbf2658c05b16026f37e447408c50c7bebf2658c0af1a95e535e44740200d0286c02658c01a5bbee435e447402c2ee983c02658c0fe39162532e44740cdb2823ac02658c0fe39162532e4474038f3ab39c02658c005453d8e30e447400aeb1049be2658c02fc4ea8f30e44740690a534abe2658c09fbb13a232e44740a53ca9e5bd2658c0337beaa232e44740a53ca9e5bd2658c0e667d94933e447406adfdc5fbd2658c07b27b04a33e44740c9fe1e61bd2658c02060adda35e4474057b66a32be2658c08ba0d6d935e44740ec754133be2658c08495af7037e44740",-96.60540121,47.78283610)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.4,4.5,-2.0,11.7,0,EAVE)
    s.roof_hip(-7.4,4.5,-2.0,11.7,EAVE,9.0,3.2,over=0.65)
    s.walls(-6.1,2.7,-11.5,-2.0,0,5.0)  # 1.5-story rear wing
    s.roof_gable(-6.1,2.7,-11.5,-2.0,5.0,7.4,axis='v',over=0.45)
    s.prism([(4.5,-2.3),(6.9,-0.8),(6.9,4.8),(4.5,6.3)],0,6.6,mat='wall',cap='roof')  # semi-octagonal east bay
    # Stage 2: openings/features
    for t in (0.22,0.5,0.78):
        s.win(((-7.4,11.7),(4.5,11.7)),t,1.05,4.1,6.3,'arch')
    s.win(((-7.4,11.7),(4.5,11.7)),0.22,1.1,0.35,3.0,'door')
    for t in (0.52,0.8): s.win(((-7.4,11.7),(4.5,11.7)),t,1.05,0.9,3.1,'arch')
    for t in (0.25,0.55,0.85):
        s.win(((-7.4,-2.0),(-7.4,11.7)),t,1.0,1.0,3.0,'arch'); s.win(((-7.4,-2.0),(-7.4,11.7)),t,1.0,4.1,6.3,'arch')
    for t in (0.3,0.7):
        s.win(((6.9,-0.8),(6.9,4.8)),t,1.0,1.0,3.0,'arch'); s.win(((6.9,-0.8),(6.9,4.8)),t,1.0,4.1,6.3,'arch')
        s.win(((-6.1,-11.5),(2.7,-11.5)),t,0.95,1.0,2.8,'arch')
    # Stage 3: materials/refinement
    s.box(-7.6,4.7,11.7,13.9,3.35,3.65,mat='roof')  # full-front porch
    for u in (-7.2,-3.8,-0.4,3.0,4.3): s.column(u,13.55,0,3.35,0.14,mat='trim')
    s.brackets(((-7.4,11.7),(4.5,11.7)),EAVE,n=10)
    s.brackets(((-7.4,-2.0),(-7.4,11.7)),EAVE,n=10)
    s.cyl(-1.45,11.85,1.55,6.55,8.35,mat='wall',seg=16)  # round-arch front feature mass
    s.win(((-7.4,11.85),(4.5,11.85)),0.5,0.8,7.15,7.95,'disc')  # porthole
    s.chimney(-4.5,3.0,8.0,9.9,0.75); s.chimney(1.5,7.5,8.0,9.9,0.75)
    s.steps(((-7.4,13.9),(4.5,13.9)),0.22,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
