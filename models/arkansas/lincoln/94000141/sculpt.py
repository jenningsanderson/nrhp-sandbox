#!/usr/bin/env python3
"""Lincoln County Courthouse (94000141), 300 S. Drew St., Star City.
Evidence: 1943 two-story buff-brick/limestone Art Deco courthouse (Wittenberg & Deloney), flat roof behind parapet, one brick chimney, full basement. West front central taller limestone section, 4 triangular stepped pilasters dividing 5 bays, central double-leaf entry under flat metal canopy, 2 tiers concrete steps brick parapets, two 10-pane awning windows each side 1st floor, five 16-pane awning windows 11ft2.5in 2nd floor, limestone inscription band above; flanking wings project 5ft3.5in, centre-bay triple windows each floor; north 5 bays central entry/glass porch, east rear similar without limestone, T-stair, south like north no entry, breezeway to noncontributing jail (not modelled). Text PDF photos pages present in cache.
MATCH: score 115.0 point-in-footprint, name-sim 1.00, margin 66.5 over Sheriff's Office south; 36.2x16.6m fits long N-S block. Identity high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 36.2m at 90deg, v depth 16.6m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000141"; NAME='Lincoln County Courthouse'; GERS="7ed06dc2-ce3b-4b11-8a85-76435fbe4f46"
ANG=90; EAVE=8.2; TOTAL=9.0; W=36.2; D=16.6
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-91.84455672,33.93980495)
FOOTPRINTS=[
 {'gersId': '7ed06dc2-ce3b-4b11-8a85-76435fbe4f46', 'version': 4, 'outline': [[-91.8444662, 33.9399682], [-91.8446454, 33.9399689], [-91.8446463, 33.9398068], [-91.8446472, 33.9396411], [-91.8444681, 33.9396404], [-91.8444671, 33.9398043], [-91.8444662, 33.9399682]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f4e4f5bb0bf656c0d723c3e050f84040e16d94ab0ef656c0e860a2e650f84040fecb5aaf0ef656c07a47d7964bf840401c2a21b30ef656c01e3dd92846f84040fa00eec30bf656c00c00fa2246f840401243bcbf0bf656c0f191de814bf84040f4e4f5bb0bf656c0d723c3e050f84040",-91.84455672,33.93980495)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-7.5,7.5,D2-0.3,D2+0.55,0,TOTAL,mat='trim')  # taller limestone centre, west front (+v)
    s.box(-W2,W2,-D2,D2,EAVE-0.35,EAVE,mat='trim')  # parapet coping band (flat roof)
    # Stage 2: openings/features
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    s.win(F,0.5,1.9,0.3,3.4,'door')
    for t in (0.36,0.42,0.58,0.64): s.win(F,t,1.5,1.0,3.2)
    for t in (0.34,0.42,0.5,0.58,0.66): s.win(F,t,1.6,4.4,7.8)
    for t in (0.10,0.90):
        s.win(F,t,2.6,1.0,3.4); s.win(F,t,2.6,4.4,7.6); s.win(Bk,1-t,2.6,1.0,3.4); s.win(Bk,1-t,2.6,4.4,7.6)
    s.win(Bk,0.5,1.9,0.3,3.4,'door')
    for t in (0.36,0.42,0.58,0.64): s.win(Bk,t,1.5,1.0,3.2)
    for t in (0.34,0.42,0.5,0.58,0.66): s.win(Bk,t,1.6,4.4,7.8)
    for seg in (Lf,Rt):
        s.win(seg,0.5,1.7,0.3,3.2,'door')
        for t in (0.14,0.26,0.38,0.62,0.74,0.86):
            s.win(seg,t,1.1,1.0,3.2); s.win(seg,t,1.1,4.4,7.4)
    # Stage 3: materials/refinement
    for u in (-6.0,-2.0,2.0,6.0): s.box(u-0.35,u+0.35,D2+0.45,D2+0.85,0,8.6,mat='trim')  # triangular pilasters approx
    s.box(-5.5,5.5,D2+0.5,D2+0.72,8.0,8.75,mat='trim')  # inscription band, lettering not modelled
    s.box(-1.8,1.8,D2+0.4,D2+1.7,3.55,3.75,mat='accent')  # entry canopy
    s.box(-1.8,1.8,-D2-1.7,-D2-0.4,3.55,3.75,mat='accent')
    s.steps(F,0.5,w=4.2,top=0.6,n=3); s.steps(Bk,0.5,w=4.2,top=0.6,n=3)
    s.chimney(9.0,0,8.2,9.6,0.8)
    s.band(-W2,W2,-D2,D2,3.9,4.15,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 9.0m central section, from two tall storeys + documented 3.4m second-story windows; Overture height 6.0m is below eave, not used.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
