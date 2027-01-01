#!/usr/bin/env python3
"""Kanabec County Courthouse (77000748), 18 N. Vine St., Mora.
Evidence: 1894 Romanesque Revival, buff brick, sandstone (brown) trim, rubble stone foundation, SE corner Maple/Vine, principal facade west dominated by central four-storey tower with peaked roof and corner tourelles; I-plan, flared gables with stone coping at short legs; arched windows/entry, corbelled brick eaves; two storeys + attic (courtroom 2nd, glass-block windows); 1937 east addition doubling space in original design/materials; 1974 one/two-storey buff-brick south addition; 2000 40,000sqft east extension faithful to style (in footprint). NPS Section 7 + Photos (NW perspective, west elevation) viewed; county history for additions.
MATCH: Score 115 point-in + exact name, 2335.1m2 complex footprint, margin 115. Anchor vertex-mean; model sub-blocks placed on footprint xy extents (west historic x~-40, east extension to x~34, south block to y~-30). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000748"; NAME="Kanabec County Courthouse"; GERS="d4fe28bb-5aa6-4a36-8db0-df646df01e35"
ANG=0.0; EAVE=9.2; TOTAL=18.0
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.42, 0.3, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-93.29325016,45.87728513)
FOOTPRINTS=[
 {'gersId': 'd4fe28bb-5aa6-4a36-8db0-df646df01e35', 'version': 2, 'outline': [[-93.2932461, 45.8775412], [-93.2932452, 45.8774963], [-93.2937614, 45.8774916], [-93.2937591, 45.8773696], [-93.2937032, 45.8773701], [-93.2937018, 45.8772948], [-93.2933386, 45.8772981], [-93.293336, 45.8771586], [-93.2934345, 45.8771577], [-93.2934318, 45.8770135], [-93.2930735, 45.8770167], [-93.293076, 45.8771515], [-93.293151, 45.8771508], [-93.2931521, 45.8772105], [-93.2932216, 45.8772099], [-93.2932234, 45.8773077], [-93.2930498, 45.8773093], [-93.2930493, 45.8772842], [-93.2929556, 45.8772851], [-93.292956, 45.8773046], [-93.2928165, 45.8773059], [-93.2928211, 45.8775451], [-93.2932461, 45.8775412]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000007e4b4a8bc45257c04172214553f0464060ed8387c45257c0356e7bcc51f04640f0749dfccc5257c0e2410ea551f04640c1d9f7f2cc5257c09740a5a54df04640c1ae8108cc5257c07ffed6a94df04640af71a202cc5257c0b6792d324bf04640e269430fc65257c0e52bdc4d4bf0464053af5b04c65257c0dc33a6bb46f0464029417fa1c75257c0a07719b446f04640cf262c96c75257c0435376fa41f04640c1745ab7c15257c0de454e1542f0464085cfd6c1c15257c09411178046f046408a7269fcc25257c083d4377a46f046403d900601c35257c0999a046f48f04640c59e8724c45257c01c1dfc6948f04640015b142cc45257c0b603649e4bf046405cc6f253c15257c003fdcfab4bf0464068e7d951c15257c0152642d94af04640864bd8c8bf5257c051e2cee04af04640b0ca85cabf5257c0b0d062844bf04640abce6a81bd5257c03f8b4a8f4bf046400a05b694bd5257c0eda1d86553f046407e4b4a8bc45257c04172214553f04640",-93.29325016,45.87728513)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-39.5,-7.0,1.0,22.8,0,EAVE)  # 1894/1937 west block
    s.roof_hip(-39.5,-7.0,1.0,22.8,EAVE,12.4,5.0)
    s.walls(-7.0,33.5,0.0,28.6,0,EAVE)  # east extension (1937/2000)
    s.roof_hip(-7.0,33.5,0.0,28.6,EAVE,12.2,7.0)
    s.walls(-14.2,13.6,-29.8,-14.2,0,6.4)  # 1974 south addition
    s.box(-14.2,13.6,-29.8,-14.2,6.4,6.7,mat='roof')
    s.walls(-40.2,-34.6,8.2,15.6,0,14.6)  # central west tower, 4 storeys
    s.pyramid(-37.4,11.9,3.1,4.0,14.6,TOTAL)
    # Stage 2: openings/features
    WF=((-40.2,15.6),(-40.2,8.2)); N=((-39.5,22.8),(-7.0,22.8)); NE=((-7.0,28.6),(33.5,28.6)); E=((33.5,28.6),(33.5,0.0)); S=((-39.5,1.0),(-7.0,1.0)); SA=((-14.2,-29.8),(13.6,-29.8))
    s.win(WF,0.5,1.9,0.2,3.6,'arch')  # arched west entry
    for t in (0.22,0.78): s.win(WF,t,0.9,1.4,4.2,'arch'); s.win(WF,t,0.9,5.2,8.2,'arch')
    s.win(WF,0.5,0.85,9.8,12.6,'arch'); s.win(WF,0.5,0.8,13.0,14.3,'arch')
    for seg,n in ((N,7),(NE,9),(E,6),(S,7)):
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.0,1.4,4.2,'arch'); s.win(seg,t,1.0,5.2,8.2,'arch')
    for i in range(6):
        t=(i+0.5)/6; s.win(SA,t,1.3,1.2,3.2); s.win(SA,t,1.3,3.9,5.9)
    # Stage 3: materials/refinement
    s.band(-39.5,-7.0,1.0,22.8,8.8,9.2,mat='accent')  # corbelled eaves / sandstone trim
    s.band(-7.0,33.5,0.0,28.6,8.8,9.2,mat='accent')
    for u,v in ((-40.2,8.2),(-40.2,15.6),(-34.6,8.2),(-34.6,15.6)):  # tower tourelles
        s.cyl(u,v,0.55,11.8,15.0,mat='wall',seg=8); s.cone(u,v,0.7,15.0,16.1,seg=8)
    s.box(-40.4,-34.4,8.0,15.8,-0.05,0.8,mat='accent')  # rubble stone foundation
    s.steps(((-40.2,15.6),(-40.2,8.2)),0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 18.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF / MN SHPO nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
