#!/usr/bin/env python3
"""New Mexico Supreme Court Building (01001468), 237 Don Gaspar Ave., Santa Fe.
Evidence read/viewed: 1935-37 PWA Territorial Revival, Y-plan: three-story stepped core flanked by two-story stepped wings at oblique angles, brick faced cream stucco, brick coping/sills, brass Zia-symbol double doors under columned portale facing west to Don Gaspar Ave, steel casement windows single/paired, balconies, three-story 1964 east addition, law-library rear wing with ribbon casements. Photos 1-3,5 viewed (front, entry, Zia window).
MATCH: Chosen top GERS, score 111.1 point-in-footprint, name-sim 0.84 'New Mexico Supreme Court', area 2406m2; Y-plan plus east addition fills footprint. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 49.1m at 90deg, v depth 74.5m, centre offset (-1.5,-3.8) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01001468'; NAME='New Mexico Supreme Court Building'; GERS='97ab6418-7397-4415-b503-5c5cfb788acb'
ANG=90; EAVE=10.5; TOTAL=11.0; W=49.1; D=74.5; CU=-1.5; CV=-3.8
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.72, 0.66, 0.58, 1]; ACCENT=[0.35, 0.22, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-105.93981310294117,35.684533367647056)
FOOTPRINTS=[
 {'gersId': '97ab6418-7397-4415-b503-5c5cfb788acb', 'version': 2, 'outline': [[-105.9400548, 35.6846112], [-105.9401801, 35.6846588], [-105.9402078, 35.6845812], [-105.9401726, 35.6845695], [-105.9401796, 35.684556], [-105.9401884, 35.6845387], [-105.9402186, 35.6844796], [-105.9400994, 35.6844377], [-105.9400893, 35.684454], [-105.9399027, 35.684384], [-105.9398912, 35.684398], [-105.9398596, 35.6844108], [-105.9397907, 35.6843], [-105.9397031, 35.684279], [-105.9396571, 35.6842977], [-105.9396413, 35.6843432], [-105.9395766, 35.6843309], [-105.9394317, 35.6843035], [-105.9393849, 35.6844646], [-105.9393226, 35.6846791], [-105.9394834, 35.6847129], [-105.9394705, 35.6847572], [-105.9395521, 35.6847615], [-105.939561, 35.6847344], [-105.9396946, 35.6847581], [-105.9397074, 35.6847129], [-105.9397351, 35.684716], [-105.9397623, 35.6846164], [-105.9397809, 35.6845636], [-105.9397727, 35.6845521], [-105.9398168, 35.6845336], [-105.9398361, 35.6845253], [-105.9398539, 35.6845193], [-105.9400666, 35.6845937], [-105.9400548, 35.6846112]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000023000000a99c9bdb297c5ac0d73cfd56a1d74140677627e92b7c5ac0957549e6a2d741406c1c565d2c7c5ac06cba545ba0d741401966b2c92b7c5ac0672b2ff99fd7414072970ee72b7c5ac0ea23f0879fd741400785f70b2c7c5ac055acd0f69ed74140d185a28a2c7c5ac0bc630c079dd741404f7fac962a7c5ac021d390a79bd7414073b44f6c2a7c5ac0e6ce4c309cd74140047ba75d277c5ac0edf318e599d7414016736b2d277c5ac052b9895a9ad741403a35e1a8267c5ac0bd83e9c59ad741407065e487257c5ac08f53742497d74140ca9c7818247c5ac0772b4b7496d74140127d8857237c5ac0301d291197d74140245e4315237c5ac0b89ed78e98d741408f45e405227c5ac03592a92798d74140d81423a61f7c5ac0e884d04197d74140ccf6d7e11e7c5ac0862238899cd7414032d989dc1d7c5ac09a609390a3d74140a288fb7e207c5ac01d531caca4d74140a243e048207c5ac0abd9b91fa6d74140d798219f217c5ac0ab07cc43a6d7414036e675c4217c5ac01d397760a5d7414094ced1f4237c5ac0e7954627a6d74140cab3812a247c5ac01d531caca4d74140cf59b09e247c5ac023861dc6a4d74140e120c610257c5ac013279c82a1d74140f3b9c95e257c5ac01904b1c79fd741401d0b653c257c5ac03df438679fd74140cf0e5df5257c5ac0af8108cc9ed7414069465046267c5ac06d6468869ed7414028e1f890267c5ac08b7d13549ed74140f6c3190d2a7c5ac0194630c4a0d74140a99c9bdb297c5ac0d73cfd56a1d74140',-105.93981310294117,35.684533367647056)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Y-plan stepped core and wings plus east addition massing
    s.walls(U0+W*0.3,U0+W*0.7,V0+D*0.38,V0+D*0.72,0,10.5); s.box(U0+W*0.3-0.12,U0+W*0.7+0.12,V0+D*0.38-0.12,V0+D*0.72+0.12,10.22,10.72,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.02,U0+W*0.42,V0+D*0.55,V0+D*0.98,0,7.2); s.box(U0+W*0.02-0.12,U0+W*0.42+0.12,V0+D*0.55-0.12,V0+D*0.98+0.12,6.92,7.42,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.58,U0+W*0.98,V0+D*0.55,V0+D*0.98,0,7.2); s.box(U0+W*0.58-0.12,U0+W*0.98+0.12,V0+D*0.55-0.12,V0+D*0.98+0.12,6.92,7.42,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.3,U0+W*0.7,V0+D*0.02,V0+D*0.42,0,10.5); s.box(U0+W*0.3-0.12,U0+W*0.7+0.12,V0+D*0.02-0.12,V0+D*0.42+0.12,10.22,10.72,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.05,U0+W*0.95,V0+D*0.0,V0+D*0.3,0,10.5); s.box(U0+W*0.05-0.12,U0+W*0.95+0.12,V0+D*0.0-0.12,V0+D*0.3+0.12,10.22,10.72,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Casement rows on three floors, brass entry
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.05,1.2,3.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.05,4.6,6.8,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.05,1.2,3.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.05,4.6,6.8,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.05,7.8,9.9,'rect')
    for t in (0.071, 0.214, 0.643, 0.786, 0.929): s.win(Lf,t,1.05,1.2,3.4,'rect')
    for t in (0.071, 0.214, 0.643, 0.786, 0.929): s.win(Lf,t,1.05,4.6,6.8,'rect')
    for t in (0.071, 0.214): s.win(Lf,t,1.05,7.8,9.9,'rect')
    for t in (0.071, 0.214, 0.357, 0.786, 0.929): s.win(Rt,t,1.05,1.2,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.786, 0.929): s.win(Rt,t,1.05,4.6,6.8,'rect')
    for t in (0.786, 0.929): s.win(Rt,t,1.05,7.8,9.9,'rect')
    s.win(F,0.5,2.0,0.15,3.75,'door')  # principal entry
    # Stage 3: materials/refinement - Brick coping band, portale columns, inscription band
    s.band(U0+W*0.3,U0+W*0.7,V0+D*0.38,V0+D*0.72,10.08,10.42,mat='accent',off=0.09)  # coping/cornice band
    s.band(U0+W*0.3,U0+W*0.7,V0+D*0.02,V0+D*0.42,10.08,10.42,mat='accent',off=0.09)  # coping/cornice band
    s.band(U0+W*0.05,U0+W*0.95,V0+D*0.0,V0+D*0.3,10.08,10.42,mat='accent',off=0.09)  # coping/cornice band
    s.box(U0+W*0.39,U0+W*0.61,V1,V1+2.2,3.92,4.2,mat='roof')  # portal/portale roof
    for i in range(4): s.column(U0+W*0.39+i*W*0.0733,V1+1.9500000000000002,0,3.92,0.12)  # portal posts
    s.box(U0+W*0.39,U0+W*0.61,V1,V1+2.2,0,0.16,mat='accent')  # portal floor/banco slab
    s.box(U0+W*0.39,U0+W*0.61,V1,V1+0.18,4.25,4.75,mat='trim')  # SUPREME COURT BUILDING inscription band (lettering not modelled)

    # Stage 5 (judge fix): portale/Zia/balconies at scale, stepped parapets.
    # Pale flat-roof caps (ROOF lightened) so dark slabs no longer dominate.
    for i in range(6): s.column(U0+W*0.385+i*W*0.046,V1+2.05,0,4.05,0.21,mat='trim')  # massive portale columns
    s.box(U0+W*0.37,U0+W*0.63,V1-0.1,V1+2.45,4.05,4.38,mat='accent')  # portale beam/coping at scale
    s.win(F,0.5,1.7,4.55,6.25,'disc',mat='accent')  # Zia-symbol round window over entry
    s.win(F,0.5,2.3,0.12,3.85,'door',mat='trim')  # brass double doors, larger
    for cx in (0.22,0.78):  # balconies on the two stepped wings, front face
        s.box(U0+W*(cx-0.13),U0+W*(cx+0.13),V0+D*0.98,V0+D*0.98+1.15,3.55,3.72,mat='accent')
        s.rail(((U0+W*(cx-0.13),V0+D*0.98+1.08),(U0+W*(cx+0.13),V0+D*0.98+1.08)),3.72,4.55,n=9)
        s.win(((U0+W*(cx-0.13),V0+D*0.98),(U0+W*(cx+0.13),V0+D*0.98)),0.5,1.5,3.72,6.1,'door',mat='trim')
    for (a,b,c,d,h) in ((0.3,0.7,0.38,0.72,10.5),(0.02,0.42,0.55,0.98,7.2),(0.58,0.98,0.55,0.98,7.2)):
        s.band(U0+W*a,U0+W*b,V0+D*c,V0+D*d,h-0.42,h-0.08,mat='accent',off=0.1)  # brick coping on every stepped tier
        s.box(U0+W*(a+0.04),U0+W*(b-0.04),V0+D*(c+0.04),V0+D*(d-0.04),h+0.2,h+0.55,mat='wall')  # stepped parapet tier
    for t in (0.167,0.278,0.389,0.611,0.722,0.833):  # brick sills, regular casement rhythm
        s.box(U0+W*t-0.65,U0+W*t+0.65,V1-0.05,V1+0.14,1.02,1.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three-story core / two-story wings from Section 7; Overture height 7.30m is wing-scale and not used for core.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage 5: explicit baseColorFactor on every material
if __name__=="__main__":
    main()
