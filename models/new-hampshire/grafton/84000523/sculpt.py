#!/usr/bin/env python3
"""Holderness Inn (84000523), Rt. 3, Holderness.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Late-19th-c. 3.5-story main block gabled mansard, narrow south gable to Route 3, three-story perpendicular wing, one-story veranda around main (except rear) and wing south/east, clapboard lower stories, decorative shingle mansard slopes/gables, dormers, tall brick chimney west slope, triple windows flanking south entry, four second-story/three third/one gable south windows. Photo 1 viewed.
MATCH: Chosen a21265df v4 (main, 259.9m2, dist8.0m) + 7ec7e1db v4 (wing, 354.9m2, dist5.7m, score34.3) adjacent L forming inn; identity_held on wing compass (text NE, footprint west-north). Rejected 71d2d584 similar rect 24.7m south across road and library/church name-similar. Identity: assumptive identity_held: two adjacent footprints form main+wing L; nearest rect south rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="84000523"; NAME='Holderness Inn'; GERS="a21265df-ec9b-48af-9067-7fc31a122a1e"
ANG=0.0; EAVE=7.2; TOTAL=11.8
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.36, 0.33, 0.32, 1]; ACCENT=[0.92, 0.89, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-71.589392125, 43.731715)
FOOTPRINTS=[
 {'gersId': 'a21265df-ec9b-48af-9067-7fc31a122a1e', 'version': 4, 'outline': [[-71.589298, 43.731612], [-71.589293, 43.731727], [-71.589331, 43.731728], [-71.589329, 43.731782], [-71.589451, 43.731785], [-71.589453, 43.731734], [-71.589488, 43.731735], [-71.589494, 43.731617], [-71.589298, 43.731612]]},
 {'gersId': '7ec7e1db-58df-4377-a2bc-1c1701f13554', 'version': 4, 'outline': [[-71.589819, 43.731794], [-71.589827, 43.731664], [-71.589519, 43.731655], [-71.589512, 43.731784], [-71.589819, 43.731794]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004966f50eb7e551c03aae4676a5dd4540c0b0fcf9b6e551c0d34cf73aa9dd454037e15e99b7e551c0a3c85a43a9dd45406765fb90b7e551c097e65608abdd45400ce6af90b9e551c0085a8121abdd4540dd611399b9e551c086afaf75a9dd45409b58e02bbae551c0562b137ea9dd45400ccc0a45bae551c04c1938a0a5dd45404966f50eb7e551c03aae4676a5dd4540",-71.589392125,43.731715)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7,7,-9,9,0,7.2)
    s.roof_gable(-7,7,-9,9,7.2,10.0,axis='v',over=.5)  # steep decorative-shingle mansard tier
    s.roof_gable(-4.6,4.6,-9,9,9.85,11.8,axis='v',over=.35)  # shallow upper mansard tier, broken profile (was plain gable)
    s.walls(-34,-10,-7,7,0,7.0); s.roof_gable(-34,-10,-7,7,7.0,11.2,axis='u',over=.5)
    # open veranda: deck + columns + rails + roof slab, NO solid walls (was solid-walled)
    s.box(-8.7,8.7,-10.7,-8.9,0,.28,mat='trim'); s.box(-8.8,8.8,-10.8,-8.8,3.1,3.45,mat='trim')
    s.box(-8.7,-6.9,-9,9,0,.28,mat='trim'); s.box(-8.8,-6.8,-9.2,9.2,3.1,3.45,mat='trim')
    s.box(6.9,8.7,-9,7,0,.28,mat='trim'); s.box(6.8,8.8,-9.2,7.2,3.1,3.45,mat='trim')
    s.chimney(-4.5,2,9.0,12.6,.95,mat='accent')
    # Stage 6: decorative shingle materially distinguished from clapboard --
    # proud dark shingle courses stepping up both mansard slopes (segmented
    # clear of the dormers), a flared shingle eave band, and shingle courses
    # across the south gable; clapboard lower stories stay plain taupe wall.
    s.band(-7,7,-9,9,7.2,7.58,mat='roof',off=.2)
    for i in range(6):
        z=7.75+i*0.42; hw=7.35-(z-7.2)*(2.75/2.8)  # slope half-width at course height
        for v0,v1 in ((-9.2,-6.35),(-4.65,-0.85),(0.85,4.65),(6.35,9.2)):
            s.box(hw-.07,hw+.07,v0,v1,z,z+.16,mat='roof'); s.box(-hw-.07,-hw+.07,v0,v1,z,z+.16,mat='roof')
    for i in range(8):  # south gable shingle courses, width following gable
        z=7.55+i*0.52; hw=max(0.9,6.9-(z-7.2)*1.45)
        s.box(-hw,hw,-9.16,-9.02,z,z+.14,mat='roof')

    F=((-7,-9),(7,-9))
    s.win(F,.52,1.7,.25,3.0,'door')
    for u in (-4.6,4.9): s.win(F,(u+7)/14,2.2,.95,2.95)
    for u in (-4.8,-1.6,1.6,4.8): s.win(F,(u+7)/14,1.05,4.15,6.35)
    for u in (-3.4,0,3.4): s.win(F,(u+7)/14,1.0,7.7,9.7)
    s.win(F,.5,.95,10.15,11.25)
    for sd in (-7,7):
     seg=((sd,-9),(sd,9))
     for t in (.16,.39,.62,.85): s.win(seg,t,1.05,.95,2.95); s.win(seg,t,1.05,4.15,6.35)
    for t in (.14,.32,.5,.68,.86): s.win(((-34,-7),(-10,-7)),t,1.1,1.0,3.0); s.win(((-34,-7),(-10,-7)),t,1.1,4.1,6.3)
    for v in (-5.5,0,5.5): s.dormer(6.55,v,'E',7.55,w=1.15,h=1.55,depth=1.7); s.dormer(-6.55,v,'W',7.55,w=1.15,h=1.55,depth=1.7)  # dormers in mansard slopes, regular

    for u in (-8.3,-5.5,-2.8,0,2.8,5.5,8.3): s.column(u,-10.45,.2,3.15,.13)
    for v in (-6,-3,0,3,6): s.column(-8.45,v,.2,3.15,.13); s.column(8.45,v,.2,3.15,.13)
    s.rail(((-8.5,-10.55),(8.5,-10.55)),.35,1.15,n=17); s.rail(((-8.55,-9),(-8.55,9)),.35,1.15,n=17); s.rail(((8.55,-9),(8.55,7)),.35,1.15,n=15)
    s.steps(F,.52,w=2.6,top=.35,n=3)
    s.band(-7,7,-9,9,6.75,7.2,mat='trim',off=.12); s.band(-34,-10,-7,7,6.55,7.0,mat='trim',off=.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 11.8m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
