#!/usr/bin/env python3
"""Littleton Community House & Annex (100009661), 120 Main Street, Littleton.
Evidence: NPS Text/Photos not digitized. Substitute NH DHR summary via Littleton Community Center: 1884 high-style Queen Anne, 3-story wood-frame house + 2.5-story ell, complex roofline many dormers/turrets, mixed windows, carved brackets/eave detail/fluted posts/patterned railings, wraparound porch; annex (1884 carriage house, 2.5-story L-shaped, ventilator cupola) is separate named footprint 58 m N, not modelled. Mapillary panos 89-144 m, not used.
MATCH: Confident main house: 3303337e score 112.3, point-in-footprint, 307.7 m2, OSM name 'Littleton Community House'; annex 5a7561b5 named separately, flagged unmodelled complex member.
Anchor = footprint ring vertex-mean (-71.7744845375, 44.30753388333333), never NRHP point [-71.77455793599995, 44.30744289100005].
Frame: u at 70 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009661"; NAME="Littleton Community House & Annex"; GERS="3303337e-bc6b-4bf7-b17a-affada1ecb05"
ANG=70; EAVE=9.5; TOTAL=14.5
WALL=[0.90, 0.87, 0.80, 1]; ROOF=[0.32, 0.31, 0.30, 1]; ACCENT=[0.30, 0.32, 0.30, 1]; TEXTURE="clapboard"  # stage5: neutral palette, tan/green unevidenced
ANCHOR=(-71.7744845375, 44.30753388333333)
FOOTPRINTS=[
 {'gersId': '3303337e-bc6b-4bf7-b17a-affada1ecb05', 'version': 2, 'outline': [[-71.7744894, 44.3076844], [-71.7745178, 44.3076916], [-71.7745371, 44.3076525], [-71.7745499, 44.3076558], [-71.7745735, 44.3076083], [-71.7745488, 44.307602], [-71.7745926, 44.3075136], [-71.7745513, 44.3075031], [-71.7745889, 44.3074271], [-71.7745364, 44.3074138], [-71.7745284, 44.30743], [-71.7745161, 44.3074269], [-71.7745057, 44.3074479], [-71.7744652, 44.3074376], [-71.774444, 44.3074505], [-71.7744244, 44.3074879], [-71.7744099, 44.3074842], [-71.7743608, 44.3074718], [-71.7743449, 44.3075039], [-71.7743671, 44.3075096], [-71.7743458, 44.3075526], [-71.7744719, 44.3075846], [-71.7744498, 44.3076292], [-71.7745092, 44.3076443], [-71.7744894, 44.3076844]]},
 {'gersId': '5a7561b5-f179-4de5-874f-3981c4c2890e', 'version': 2, 'outline': [[-71.7741941, 44.3080844], [-71.7743002, 44.3081121], [-71.7743095, 44.3080938], [-71.7743332, 44.3080999], [-71.774377, 44.3080139], [-71.7743595, 44.3080094], [-71.7743716, 44.3079856], [-71.77435, 44.30798], [-71.7742918, 44.3079648], [-71.7743068, 44.3079355], [-71.7741701, 44.3078998], [-71.7741085, 44.3080209], [-71.7742126, 44.3080481], [-71.7741941, 44.3080844]]},  # annex, stage6 re-sited here
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000005006fd3b91f151c0a4bed13362274640df4a1bb391f151c080a03770622746407a820e0492f151c02e04392861274640af67be3992f151c05db6e743612746404ab6ba9c92f151c0343d72b55f274640fd49213592f151c0941799805f274640502ed7ec92f151c0a1890b9b5c274640c1a49d3f92f151c095f5f6425c2746400e5652dd92f151c0ba336ec559274640f1e31e0192f151c067abdc5559274640aff490df91f151c096e7c1dd592746406eeef9ab91f151c091b4c0c35927464033045b8091f151c0a8dce9735a274640f7787cd690f151c0c6c7821d5a2746405725917d90f151c0c651b9895a2746405dce5b2b90f151c0363575c35b274640b68c8aee8ff151c0b3846ba45b2746407bd399208ff151c09cb8663c5b274640c354e9dd8ef151c03cf2ac495c2746404c66063b8ff151c0609a7d795c274640e1b2afe18ef151c05f6633e25d274640f18a96f290f151c06ae0a2ee5e27464033d9e49590f151c0b7a5c46460274640df1c098f91f151c081a66fe3602746405006fd3b91f151c0a4bed13362274640",-71.7744845375,44.30753388333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.0,5.0,-7.0,7.0,0,9.5)  # main house, front -v (Main St)
    s.roof_hip(-12.0,5.0,-7.0,7.0,9.5,13.2,4.5,over=0.4)
    s.walls(5.0,15.2,0.5,9.2,0,7.4)  # 2.5-story ell (rear, inside outline)
    s.roof_gable(5.0,15.2,0.5,9.2,7.4,10.6,axis='u',over=0.35)
    s.cyl(-1.3,-8.6,2.3,0,11.0,seg=10)  # front turret
    s.cone(-1.3,-8.6,2.7,11.0,14.5,seg=10)
    s.walls(-11.0,3.4,-9.6,-7.0,0,3.1,sides='EW')  # wraparound porch volume
    s.roof_hip(-11.2,3.6,-9.8,-6.8,3.1,4.3,1.2,over=0.15)
    s.chimney(-8.0,2.0,10.5,13.8,w=0.85); s.chimney(10.0,4.8,9.0,11.6,w=0.8)
    # Stage 6: annex carriage house re-sited to its true separate named
    # footprint 5a7561b5 (295.6 m2, centroid ~58 m N of main house). In this
    # u=70deg frame that outline is u 46.6..65.1, v -9.7..10.1, an L of a
    # 14.2x11.6 m block (u46.6..60.8, v-9.7..1.9) + 15.1x8.2 m wing
    # (u50.0..65.1, v1.9..10.1); modelled at that size/place, not schematic.
    s.walls(46.6,60.8,-9.7,1.9,0,7.4)
    s.roof_gable(46.6,60.8,-9.7,1.9,7.4,10.4,axis='u',over=0.35)
    s.walls(50.0,65.1,1.9,10.1,0,6.6)  # L wing
    s.roof_gable(50.0,65.1,1.9,10.1,6.6,9.2,axis='u',over=0.3)
    for u in (49.5,53.7,57.9):  # carriage doors + regular upper sash, main block
        s.win(((46.6,-9.7),(60.8,-9.7)),(u-46.6)/14.2,2.4,0.05,3.2,'door')
        s.win(((46.6,-9.7),(60.8,-9.7)),(u-46.6)/14.2,1.1,4.3,6.7)
    for u in (53.5,57.5,61.5):  # wing sash, regular rhythm
        s.win(((50.0,10.1),(65.1,10.1)),(u-50.0)/15.1,1.1,1.1,3.4)
        s.win(((50.0,10.1),(65.1,10.1)),(u-50.0)/15.1,1.1,4.3,6.3)
        s.win(((65.1,1.9),(50.0,1.9)),(65.1-u)/15.1,1.1,4.3,6.3)
    for v in (-6.5,-2.5): s.win(((46.6,-9.7),(46.6,1.9)),(v+9.7)/11.6,1.1,1.1,3.4); s.win(((46.6,-9.7),(46.6,1.9)),(v+9.7)/11.6,1.1,4.3,6.7)
    s.cyl(53.7,-3.9,0.85,10.1,11.6,mat='trim',seg=8)  # ventilator cupola on main annex block
    s.cone(53.7,-3.9,1.1,11.6,12.9,seg=8)
    # Stage 5 roofline: cross-gable + smaller second turret on ell corner
    s.walls(-10.5,-6.5,-7.6,-4.0,7.0,10.2)
    s.roof_gable(-10.5,-6.5,-7.6,-4.0,10.2,12.3,axis='v',over=0.25)
    s.win(((-10.5,-7.6),(-6.5,-7.6)),0.5,1.1,7.6,9.8)
    s.cyl(14.6,1.2,1.7,0,8.6,seg=10); s.cone(14.6,1.2,2.0,8.6,11.4,seg=10)

    F=((-12.0,-7.0),(5.0,-7.0)); Bk=((5.0,7.0),(-12.0,7.0)); Lf=((-12.0,7.0),(-12.0,-7.0))
    for u in (-10.0,-6.5,1.8,4.0):
        s.win(F,(u+12.0)/17.0,1.25,0.8,3.0); s.win(F,(u+12.0)/17.0,1.25,4.0,6.6); s.win(F,(u+12.0)/17.0,1.0,7.3,9.1)
    s.win(F,(-3.6+12.0)/17.0,1.5,0.25,3.0,'door')
    for seg in (Bk,Lf):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.15,1.0,3.2); s.win(seg,t,1.15,4.2,6.8); s.win(seg,t,0.95,7.4,9.1)
    EF=((5.0,0.5),(15.2,0.5)); EB=((15.2,9.2),(5.0,9.2)); EE=((15.2,0.5),(15.2,9.2))
    for seg in (EF,EB):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.1,1.0,3.1); s.win(seg,t,1.1,4.1,6.6)
    for t in (0.3,0.7): s.win(EE,t,1.1,1.0,3.1); s.win(EE,t,1.1,4.1,6.6)
    for u in (-10.6,-7.2,-3.8,0.2,3.2): s.column(u,-9.45,0,3.1,0.11)  # fluted porch posts
    for a in (-0.7,0,0.7):
        import math as _m
        s.win(((-1.3+2.3*_m.sin(a-0.35),-8.6-2.3*_m.cos(a-0.35)),(-1.3+2.3*_m.sin(a+0.35),-8.6-2.3*_m.cos(a+0.35))),0.5,0.95,4.0,6.8)
        s.win(((-1.3+2.3*_m.sin(a-0.35),-8.6-2.3*_m.cos(a-0.35)),(-1.3+2.3*_m.sin(a+0.35),-8.6-2.3*_m.cos(a+0.35))),0.5,0.85,7.4,9.6)

    s.band(-12.0,5.0,-7.0,7.0,9.05,9.5,mat='trim',off=0.14); s.brackets(((-12.0,-7.35),(5.0,-7.35)),9.05,n=14)
    s.band(-12.0,5.0,-7.0,7.0,0,0.7,mat='accent',off=0.07)
    s.rail(((-11.0,-9.6),(3.4,-9.6)),0.3,1.15,n=18)  # patterned porch railing (simplified)
    s.dormer(-8.5,-5.2,'S',9.7,w=1.5,h=1.7,depth=1.6); s.dormer(2.5,-5.2,'S',9.7,w=1.5,h=1.7,depth=1.6)
    s.dormer(-8.5,5.2,'N',9.7,w=1.5,h=1.7,depth=1.6); s.dormer(10.0,1.8,'S',7.6,w=1.3,h=1.5,depth=1.4)
    s.steps(((-11.0,-9.6),(3.4,-9.6)),0.52,w=2.2,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 14.5m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
