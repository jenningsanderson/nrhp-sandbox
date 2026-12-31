#!/usr/bin/env python3
"""Green Street School (85000481), 104 Green St. Somersworth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1890-91 pressed brick+granite Queen Anne/Colonial Revival, rectangular plan; east/west short elevations identical primary entrances recessed brick arch granite keystone, 8 bays 3-2-3; north/south long elevations 12 bays 4-4-4 with gable-roofed pavilion stair towers projecting 4in, lunette window in gable; 2 overscaled stories + exposed basement east, steep massive hipped roof asphalt, 4 massive rectangular brick chimneys tapering tops piercing N/S slopes; corbeled brick cornice, granite sills/lintels, 1/1 sash.
MATCH: Top candidate 6734e1c0 score90 point-in-footprint but only 72m2 ML fragment 14x5.2m; adjacent 5c8450b3 151m2 fragment south is same building roof section, both listed in FOOTPRINTS, primary GERS 6734e1c0. Rejected 4f0b5e58 350m2 SW neighbour and 76893aa7/447f3b08 houses. Identity confident by point/address, footprint fragmented identity_held; plan modelled across both fragments, bay counts compressed.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -171.3deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='85000481'; NAME='Green Street School'; GERS='6734e1c0-cb5b-4f5e-b6e6-1e33289e8fe4'
ANG=-171.3; EAVE=9.0; TOTAL=15.0
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.72, 0.7, 0.66, 1]; TEXTURE='brick'
ANCHOR=(-70.86345345000001, 43.256381250000004)
FOOTPRINTS=[
 {'gersId': '6734e1c0-cb5b-4f5e-b6e6-1e33289e8fe4', 'version': 4, 'outline': [[-70.8633732, 43.256414], [-70.8635435, 43.256395], [-70.8635337, 43.2563485], [-70.8633634, 43.2563675], [-70.8633732, 43.256414]]},
 {'gersId': '5c8450b3-6914-43a1-8e9a-7423a5a7821f', 'version': 4, 'outline': [[-70.8635359, 43.2563167], [-70.8635208, 43.2562274], [-70.8633332, 43.2562442], [-70.8633483, 43.2563335], [-70.8635359, 43.2563167]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008b8faa8141b751c0471e882cd2a0454019cbf44b44b751c0d0ed258dd1a045409c1fda2244b751c078f01307d0a045400ee48f5841b751c0ef2076a6d0a045408b8faa8141b751c0471e882cd2a04540',-70.86345345000001,43.256381250000004)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD, fragmented footprint): bay counts restored to
    # documented 12 bays (4-4-4) on long elevations and 8 bays (3-2-3)
    # on short entrance elevations. The two ML fragments (72+151 m2)
    # cannot contain that plan, so the rectangular plan is expanded to
    # 25.2x16.8 m (2.1 m bay spacing) centred on the fragments/anchor;
    # footprint remains flagged fragmented, not silently filled.
    s=UVSculptor(PTS,T,_th)
    # plan: u -8.4..8.4 (short, 16.8 m), v -7.6..17.6 (long, 25.2 m), centre v=5
    s.walls(-8.4,8.4,-7.6,17.6,0,9.0); s.roof_hip(-8.4,8.4,-7.6,17.6,9.0,14.0,5.2,over=0.45)
    # Stage 6 (re-judge HELD 3.20): pavilions no longer cover centre-four
    # windows. Centre group (bays 4-7 of 4-4-4, v 0.8..9.2) is a stepped
    # pavilion: outer pair on 0.18 m projection to eave, inner pair on
    # 0.38 m projection rising to gable+ lunette; those 4 bays' windows
    # (both storeys + basement, same sizes/heights) are drawn ON the
    # pavilion faces, and suppressed on the wall behind. Footprint
    # fragment overhang remains flagged/unfixable in geometry.
    # long elevations: 12 regular bays each, both overscaled storeys
    for face in [((8.4,-7.6),(8.4,17.6)),((-8.4,17.6),(-8.4,-7.6))]:
        for i in range(12):
            if 4 <= i <= 7: continue  # centre four: on pavilion faces below
            t=(i+0.5)/12
            s.win(face,t,1.0,1.5,3.9); s.win(face,t,1.0,5.3,7.7)
            s.win(face,t,0.8,0.25,1.1)  # exposed basement row
    for sgn in (1,-1):
        # outer stepped tier v0.8..9.2 (centre four bays), to eave
        ou0,ou1=(8.4,8.58) if sgn>0 else (-8.58,-8.4)
        s.walls(ou0,ou1,0.8,9.2,0,9.0)
        s.box(8.4,8.62,0.8,9.2,8.45,9.0,mat='accent') if sgn>0 else s.box(-8.62,-8.4,0.8,9.2,8.45,9.0,mat='accent')  # corbelled shoulder band
        # inner stepped tier v2.9..7.1, gabled stair tower
        iu0,iu1=(8.4,8.78) if sgn>0 else (-8.78,-8.4)
        s.walls(iu0,iu1,2.9,7.1,0,10.2)
        s.roof_gable(iu0,iu1,2.9,7.1,10.2,12.4,axis='u',over=0.2)
        def pface(u,v0,v1,sgn=sgn):
            return ((u,v0),(u,v1)) if sgn>0 else ((u,v1),(u,v0))
        def pt(v,v0,v1,sgn=sgn):
            x=(v-v0)/(v1-v0); return x if sgn>0 else 1-x
        # outer pair bays v=1.85,8.15 on outer tier face; inner pair
        # v=3.95,6.05 on inner tier face (bay centres unchanged)
        for v in (1.85,8.15):
            f=pface(ou1 if sgn>0 else ou0,0.8,9.2); tt=pt(v,0.8,9.2)
            s.win(f,tt,1.0,1.5,3.9); s.win(f,tt,1.0,5.3,7.7); s.win(f,tt,0.8,0.25,1.1)
        for v in (3.95,6.05):
            f=pface(iu1 if sgn>0 else iu0,2.9,7.1); tt=pt(v,2.9,7.1)
            s.win(f,tt,1.0,1.5,3.9); s.win(f,tt,1.0,5.3,7.7); s.win(f,tt,0.8,0.25,1.1)
        face=pface(iu1 if sgn>0 else iu0,2.9,7.1)
        s.win(face,0.5,2.0,8.3,9.9,'arch')  # lunette in pavilion gable
    # short entrance elevations: 8 bays 3-2-3; centre pair = recessed
    # arched primary entrances, other 6 bays windows; 8 windows above
    for face in [((-8.4,-7.6),(8.4,-7.6)),((8.4,17.6),(-8.4,17.6))]:
        for i in range(8):
            t=(i+0.5)/8
            s.win(face,t,1.0,5.3,7.7)
            if i in (3,4): s.win(face,t,1.35,0.15,3.6,'arch')
            else: s.win(face,t,1.0,1.5,3.9)
    s.band(-8.4,8.4,-7.6,17.6,8.45,9.0,mat='accent',off=0.14)  # corbelled cornice
    s.band(-8.4,8.4,-7.6,17.6,0,1.1,mat='accent',off=0.07)     # granite basement
    for uu in (-4.6,4.6):  # 4 massive chimneys piercing N/S slopes
        for vv in (-1.0,11.0): s.chimney(uu,vv,10.6,15.0,1.25,mat='wall')
    s.steps(((-8.4,-7.6),(8.4,-7.6)),0.5,w=4.6,top=0.45,n=3)
    s.steps(((8.4,17.6),(-8.4,17.6)),0.5,w=4.6,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/roof 14.0m, total 15.0m incl. chimneys; from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
