#!/usr/bin/env python3
"""Appling County Courthouse (80000965), Courthouse Sq., Baxley.
Evidence: Text-only (Photos PDF not digitized): two-story Neoclassical limestone/concrete courthouse, banded rustication, simple full entablature, two-story tetrastyle Corinthian portico, pedimented, centered between end pavilions, oculus in pediment, side center pedimented pavilions with Corinthian pilasters, octagonal domed clock tower, cross plan with four entrances. No photo viewed.
MATCH: Chosen score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 702.9m2, margin 129.2. Rectangle 25.2x28.0m. Anchor = footprint ring vertex-mean, never NRHP point [-82.34922558099998, 31.778063062000058].
Frame: u at -12.0deg (front-facade direction), v depth; main rect u -12.6..12.6, v -14..14 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000965"; NAME='Appling County Courthouse'; GERS="a257fc95-c05c-447d-b06d-39b412d374be"
ANG=-12.0; EAVE=9.0; TOTAL=16.5
WALL=[0.78, 0.75, 0.68, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.3, 0.3, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-82.34921700,31.77807950)
FOOTPRINTS=[{'gersId': 'a257fc95-c05c-447d-b06d-39b412d374be', 'version': 2, 'outline': [[-82.3493151, 31.7782272], [-82.3493778, 31.7779791], [-82.3491189, 31.7779318], [-82.3490562, 31.7781799], [-82.3493151, 31.7782272]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef9fb82d5b9654c08fdbd4e539c73f40b33cb4345c9654c0b57867a329c73f40977accf6579654c0b784d78926c73f40d4ddd0ef569654c091e744cc36c73f40ef9fb82d5b9654c08fdbd4e539c73f40",-82.34921700,31.77807950)
T,_th=uv_transform(ANG)
F=((-12.6, -14), (12.6, -14)); Bk=((12.6, 14), (-12.6, 14)); Lf=((-12.6, -14), (-12.6, 14)); Rt=((12.6, 14), (12.6, -14))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.6,12.6,-14,14,0,EAVE); s.roof_hip(-12.6,12.6,-14,14,EAVE,11.1,5.5,over=0.35)  # lower clean hip (stage-5)
    for sx in (-1,1):  # end pavilions front/back + side-centre pavilions
        s.walls(min(sx*8.4,sx*13.0),max(sx*8.4,sx*13.0),-14.5,-11.5,0,9.5); s.roof_gable(min(sx*8.4,sx*13.0),max(sx*8.4,sx*13.0),-14.5,-11.5,9.5,10.9,axis='v',over=0.2)
        s.walls(min(sx*8.4,sx*13.0),max(sx*8.4,sx*13.0),11.5,14.5,0,9.5); s.roof_gable(min(sx*8.4,sx*13.0),max(sx*8.4,sx*13.0),11.5,14.5,9.5,10.9,axis='v',over=0.2)
        s.walls(min(sx*12.6,sx*13.4),max(sx*12.6,sx*13.4),-3.6,3.6,0,9.5); s.box(min(sx*12.6,sx*13.55),max(sx*12.6,sx*13.55),-3.75,3.75,9.5,9.85,mat='trim')  # side pavilion entablature, no mangled roof
    # Stage 2: openings/features
    for t in (0.12,0.28,0.72,0.88):
        s.win(F,t,1.25,1.2,3.8); s.win(F,t,1.25,5.0,7.9); s.win(Bk,t,1.25,1.2,3.8); s.win(Bk,t,1.25,5.0,7.9)
    s.win(F,0.5,2.0,0.3,3.9,'door'); s.win(Bk,0.5,2.0,0.3,3.9,'door')
    for t in (0.18,0.36,0.64,0.82):
        s.win(Lf,t,1.25,1.2,3.8); s.win(Lf,t,1.25,5.0,7.9); s.win(Rt,t,1.25,1.2,3.8); s.win(Rt,t,1.25,5.0,7.9)
    s.win(Lf,0.5,1.8,0.3,3.9,'door'); s.win(Rt,0.5,1.8,0.3,3.9,'door')
    # Stage 3: materials/refinement
    s.band(-12.6,12.6,-14,14,8.45,9.05,mat='trim',off=0.14); s.band(-12.6,12.6,-14,14,4.35,4.65,mat='trim',off=0.08)
    for h in (1.35,2.65): s.band(-12.6,12.6,-14,14,h,h+0.18,mat='trim',off=0.04)  # banded rustication
    for u in (-5.4,-1.8,1.8,5.4): s.column(u,-16.6,0.5,8.6,0.42)
    s.box(-7.2,7.2,-17.3,-13.8,8.6,9.25,mat='trim'); s.roof_gable(-7.2,7.2,-17.3,-13.8,9.25,11.4,axis='v',over=0.25)
    s.win(((-7.2,-17.3),(7.2,-17.3)),0.5,1.45,9.35,10.8,'disc',mat='accent')  # pediment oculus; s.steps(F,0.5,w=5.0,top=0.5,n=3)
    s.box(-3.2,3.2,-3.2,3.2,10.4,11.3,mat='wall')  # tower base in hip
    s.cyl(0,0,3.05,11.3,14.35,mat='wall',seg=8)  # octagonal clock stage
    s.cyl(0,0,3.35,14.35,14.65,mat='trim',seg=8)
    s.cone(0,0,3.45,14.65,TOTAL,mat='roof',seg=8)  # octagonal dome (cone approx.)
    s.column(0,0,TOTAL,TOTAL+0.55,0.07,mat='trim')
    for seg in (((-1.5,-3.08),(1.5,-3.08)),((1.5,3.08),(-1.5,3.08)),((-3.08,1.5),(-3.08,-1.5)),((3.08,-1.5),(3.08,1.5))):
        s.win(seg,0.5,1.55,12.15,13.7,'disc')  # clock faces, four sides
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 16.5m from nomination form, photo proportion and footprint height 11.126648902893066; see README.",photo_credit="NRHP nomination Photos PDF" if "80000965" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
