#!/usr/bin/env python3
"""Mt. Zion Presbyterian Church (87002496), AR 81, Relfs Bluff.
Evidence: 1925 one-story Craftsman/neoclassical church, weatherboard, brick foundation, metal high-pitched gable roof wide overhanging eaves/exposed rafters/brackets; west gable front recessed entry double doors, 2 free Tuscan columns + 2 engaged, arch motif above, narrow paired 6/6 windows with keystones flanking; N/S sides identical: slightly projecting central gabled bay trio (12/12 centre, 9/9 flanks), pair of 9/9 each side + single 9/9 at end; rear east two disused 5-panel doors; brick flues NW/SE. Photos in Text PDF viewed (front/sides/interior).
MATCH: score 62.0, dist 1.6m, name-sim 0.95 'Mount Zion Presbyterian Church', margin 62 over next; 22.8x10.3m rectangle fits rectangular plan. Identity high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 22.8m at -10.9deg, v depth 10.3m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87002496"; NAME='Mt. Zion Presbyterian Church'; GERS="62e5e3db-95bf-41d0-a9ee-b9df761667b4"
ANG=-10.9; EAVE=4.6; TOTAL=7.4; W=22.8; D=10.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.25, 0.27, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-91.83861945,33.79219435)
FOOTPRINTS=[
 {'gersId': '62e5e3db-95bf-41d0-a9ee-b9df761667b4', 'version': 2, 'outline': [[-91.8384876, 33.7922205], [-91.83873, 33.7922595], [-91.8387513, 33.7921682], [-91.8385089, 33.7921292], [-91.8384876, 33.7922205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007f06e5c7a9f556c0425c397b67e54040240b98c0adf556c0003961c268e540408fbeee19aef556c031f77fc465e54040eab93b21aaf556c0731a587d64e540407f06e5c7a9f556c0425c397b67e54040",-91.83861945,33.79219435)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.55)
    s.box(-1.6,1.6,D2-0.4,D2+0.9,0,3.9)  # north projecting bay
    s.box(-1.6,1.6,-D2-0.9,-D2+0.4,0,3.9)  # south projecting bay
    s.roof_gable(-1.7,1.7,D2-0.5,D2+1.0,3.9,5.2,axis='v',over=0.2)
    s.roof_gable(-1.7,1.7,-D2-1.0,-D2+0.5,3.9,5.2,axis='v',over=0.2)
    # Stage 2: openings/features
    F=((-W2,-D2),(-W2,D2)); Bk=((W2,D2),(W2,-D2)); Lf=((-W2,-D2),(W2,-D2)); Rt=((W2,D2),(-W2,D2))
    s.win(F,0.5,1.6,0.2,3.0,'door')
    for t in (0.16,0.26,0.74,0.84): s.win(F,t,0.75,1.2,3.4)
    for seg in (Lf,Rt):
        for t in (0.08,0.22,0.30,0.44,0.50,0.56,0.70,0.78,0.92):
            s.win(seg,t,0.85,1.1,3.6)
    s.win(Bk,0.25,1.0,0.2,2.6,'door'); s.win(Bk,0.75,1.0,0.2,2.6,'door')
    # Stage 3: materials/refinement
    for v in (-1.7,1.7): s.column(-W2-0.7,v,0,3.6,0.16)
    s.box(-W2-1.0,-W2+0.2,-2.6,2.6,3.6,3.95,mat='trim')  # entry entablature/arch band
    s.brackets(Lf,4.55,n=14); s.brackets(Rt,4.55,n=14)
    s.chimney(-W2+1.2,D2-1.0,5.2,7.6,0.55); s.chimney(W2-1.2,-D2+1.0,5.2,7.6,0.55)
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    s.box(-W2-0.75,-W2-0.55,-1.8,1.8,4.15,4.55,mat='accent')  # name sign band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 7.4m from photo proportion, one tall storey + high-pitched roof; Overture height 4.1m not used as ridge.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
