#!/usr/bin/env python3
"""National Park Service Southwest Regional Office (70000067), Old Santa Fe Trail, Santa Fe.
Evidence read/viewed: Adobe NPS Southwest Regional Office (Old Santa Fe Trail Building), two connected sections: two-story eastern section with interior corridors, single-story patio wing offices around grassy central patio 95x70ft entered from patio-bordering portales, walls over three feet thick on native stone foundations, heavy hand-hewn timber lintels, hand-trimmed pine vigas, Spanish Colonial mission/convento configuration, largest all-adobe office building claim. Photos 1-3 viewed (distant massing, two-story facade with vigas, portale).
MATCH: Chosen top GERS, score 115.0 point-in-footprint, named 'Old Santa Fe Trail Building', 2333m2 including patio. No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 86.7m at 143deg, v depth 61.7m, centre offset (0.7,-4.3) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='70000067'; NAME='National Park Service Southwest Regional Office'; GERS='35040bc2-13bc-4315-8a64-e80b59b394e2'
ANG=143; EAVE=7.0; TOTAL=7.5; W=86.7; D=61.7; CU=0.7; CV=-4.3
WALL=[0.84, 0.72, 0.56, 1]; ROOF=[0.7, 0.63, 0.54, 1]; ACCENT=[0.34, 0.25, 0.17, 1]; TEXTURE='stucco'
ANCHOR=(-105.92303726499999,35.6670233025)
FOOTPRINTS=[
 {'gersId': '35040bc2-13bc-4315-8a64-e80b59b394e2', 'version': 4, 'outline': [[-105.9228102, 35.6672517], [-105.9229443, 35.6672702], [-105.922949, 35.6672478], [-105.9232466, 35.6672889], [-105.9232423, 35.6673095], [-105.9232955, 35.6673169], [-105.9232989, 35.6673006], [-105.9234278, 35.6673182], [-105.9234381, 35.6672687], [-105.9233297, 35.6672539], [-105.9233556, 35.6671289], [-105.923467, 35.6671441], [-105.9234823, 35.6670701], [-105.9233866, 35.667057], [-105.9234005, 35.6669901], [-105.9234247, 35.6669934], [-105.9234361, 35.6669383], [-105.923129, 35.6668962], [-105.9231332, 35.6668761], [-105.9230675, 35.6668671], [-105.923064, 35.6668841], [-105.9229236, 35.6668648], [-105.922926, 35.6668535], [-105.9229418, 35.6667778], [-105.9229506, 35.6667358], [-105.9226923, 35.6667003], [-105.9226745, 35.6667857], [-105.9227619, 35.6667978], [-105.9227649, 35.6667835], [-105.9228476, 35.6667949], [-105.9228355, 35.6668529], [-105.9228926, 35.6668608], [-105.9228885, 35.6668802], [-105.9227481, 35.6668607], [-105.9227349, 35.6669235], [-105.922697, 35.6669182], [-105.9226406, 35.6671863], [-105.9226367, 35.667205], [-105.9228046, 35.6672283], [-105.9228, 35.6672503], [-105.9228102, 35.6672517]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000300000029000000935a83520f7b5ac0a7d9f28068d54140e521f884117b5ac0354c231c69d541400fb8ae98117b5ac0faa93b6068d541402a49e878167b5ac0ee3d01b969d541402a32df66167b5ac0b267cf656ad54140d0420246177b5ac0b8c8e2a36ad54140b3fb4454177b5ac0f3cc261b6ad54140e74dea70197b5ac04683caae6ad5414058d81d9c197b5ac07d128e0f69d541403b3b74d5177b5ac07150679368d5414005251642187b5ac0b5dbd37a64d54140dbfb54151a7b5ac0149c55fa64d54140d53b81551a7b5ac0d9d1938d62d5414023241cc4187b5ac0b0c8af1f62d541400b2769fe187b5ac0bd207dee5fd5414064b4e963197b5ac0edd22b0a60d54140885cba93197b5ac09479f53b5ed541404f3fa88b147b5ac0d069ccda5cd5414084f6459d147b5ac0f5fd2f325cd541400820b589137b5ac0a1a3b0e65bd541405b07077b137b5ac077dc4b755cd5414039ad252e117b5ac0426d65d35bd5414033a83638117b5ac090dc9a745bd5414021c77b7a117b5ac0735996f958d54140b5b4649f117b5ac04409449957d54140583101640d7b5ac0e05d786f56d541409a9658190d7b5ac06178db3b59d54140ab9fed870e7b5ac0ba055ca159d5414064d982940e7b5ac09701672959d541404b4c61ef0f7b5ac0de51088959d541409f05a1bc0f7b5ac0135f926f5bd541401bae1fac107b5ac0017ed7b15bd54140b056ed9a107b5ac0cbac94545cd541408efc0b4e0e7b5ac06cbe00b15bd541402e98ae160e7b5ac089b7cebf5dd5414082c7b7770d7b5ac0b80d59935dd541408ebd288b0c7b5ac06c6b555c66d54140b825cd7a0c7b5ac0255d33f966d541404c66063b0f7b5ac09bbba7bc67d54140ec2fbb270f7b5ac0835f347568d54140935a83520f7b5ac0a7d9f28068d5414005000000526bf5300f7b5ac0144031b264d541409ad8d7150e7b5ac0322bca5b64d54140a59afe910e7b5ac06a7e463360d541405d2d1cad0f7b5ac069da6a7b60d54140526bf5300f7b5ac0144031b264d54140050000009dfccc0f127b5ac058ffe7305fd541402a5d5551177b5ac0a5c409a760d54140e3827d85167b5ac0ae122c0e67d54140f114cd5e117b5ac09cdb847b65d541409dfccc0f127b5ac058ffe7305fd54140',-105.92303726499999,35.6670233025)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Two-story east block plus one-story patio wings
    s.walls(U0+W*0.55,U0+W*1.0,V0+D*0.0,V0+D*0.85,0,7.0); s.box(U0+W*0.55-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*0.85+0.12,6.72,7.22,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.62,V0+D*0.55,V0+D*1.0,0,3.8); s.box(U0+W*0.0-0.12,U0+W*0.62+0.12,V0+D*0.55-0.12,V0+D*1.0+0.12,3.5199999999999996,4.02,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.0,U0+W*0.25,V0+D*0.0,V0+D*0.65,0,3.8); s.box(U0+W*0.0-0.12,U0+W*0.25+0.12,V0+D*0.0-0.12,V0+D*0.65+0.12,3.5199999999999996,4.02,mat='roof')  # flat roof/parapet cap
    s.walls(U0+W*0.25,U0+W*0.62,V0+D*0.0,V0+D*0.25,0,3.8); s.box(U0+W*0.25-0.12,U0+W*0.62+0.12,V0+D*0.0-0.12,V0+D*0.25+0.12,3.5199999999999996,4.02,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - Lintelled windows/doors both floors
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.591): s.win(F,t,1.05,1.1,2.9,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955): s.win(Bk,t,1.05,1.1,2.9,'rect')
    for t in (0.045, 0.136, 0.227, 0.318, 0.409): s.win(Bk,t,1.05,4.2,6.0,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.05,1.1,2.9,'rect')
    for t in (0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.05,1.1,2.9,'rect')
    for t in (0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.05,4.2,6.0,'rect')
    s.win(F,0.5,1.8,0.15,3.25,'door')  # principal entry
    # Stage 3: materials/refinement - Portale posts/roof, viga ends, chimney
    # (stage 5: detached floating portale strip removed; patio portales rebuilt attached below)
    s.chimney(U0+W*0.8,V0+D*0.4,6.800000000000001,7.9,0.72,mat='wall')
    for i in range(9): s.box(U0+W*0.58+i*W*0.045-0.13,U0+W*0.58+i*W*0.045+0.13,V0+D*0.85-0.1,V0+D*0.85+0.65,6.55,6.85,mat='accent')  # projecting viga ends, two-story section
    

    # Stage 5: patio-bordering portales attached to wings around central patio.
    # Patio void approx u .25-.55W, v .25-.55D between the four wings.
    s.box(U0+W*0.25,U0+W*0.55,V0+D*0.43,V0+D*0.55,3.0,3.3,mat='roof')  # north patio portale, attached to north wing
    for i in range(7): s.column(U0+W*(0.27+i*0.043),V0+D*0.455,0,3.0,0.19,mat='accent')
    s.box(U0+W*0.25,U0+W*0.37,V0+D*0.25,V0+D*0.55,3.0,3.3,mat='roof')  # west patio portale, attached
    for i in range(5): s.column(U0+W*0.345,V0+D*(0.28+i*0.06),0,3.0,0.19,mat='accent')
    s.box(U0+W*0.25,U0+W*0.55,V0+D*0.25,V0+D*0.37,3.0,3.3,mat='roof')  # south patio portale, attached
    for i in range(7): s.column(U0+W*(0.27+i*0.043),V0+D*0.345,0,3.0,0.19,mat='accent')
    s.box(U0+W*0.25,U0+W*0.55,V0+D*0.25,V0+D*0.55,0,0.16,mat='trim')  # patio floor
    s.band(U0+W*0.55,U1,V0,V0+D*0.85,0,0.85,mat='accent',off=0.1)  # native stone foundation, east block
    s.band(U0+W*0.55,U1,V0,V0+D*0.85,6.6,7.02,mat='wall',off=0.13)  # thick-wall parapet mass
    for t in (0.15,0.35,0.55,0.75,0.9): s.box(U0+W*(0.55+0.45*t)-0.8,U0+W*(0.55+0.45*t)+0.8,V0+D*0.85-0.03,V0+D*0.85+0.16,2.9,3.18,mat='accent')  # hand-hewn lintels
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story east section / one-story patio wing from nomination; Overture height 4.44m is patio-wing scale.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage 5: explicit baseColorFactor on every material
if __name__=="__main__":
    main()
