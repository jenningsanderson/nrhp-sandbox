#!/usr/bin/env python3
"""Grundy County Courthouse, 706 G Ave. (Grundy Ave. between 7th & 8th Sts.) Grundy Center (81000239).
Nomination Section 7 read: 1891-93, Kramer & Zoll architects, Seeley Son & Co. builders; stone Richardsonian Romanesque, 'clock tower is a prominent feature; its slender form balances the otherwise weighty mass'; tile roof replaced 1957, entrance tympana/transoms filled. Photos viewed: raised basement, two main stories, west pavilion projecting with pyramidal roof and third-story stone front, arched central entry, paired arched windows, gabled dormer, curved bay, slender clock tower with peaked red roof at NE. REASSIGNED match: top candidate 18c1c099 (120 m2, 7.2 m from NRHP point) is a fragment/other building; candidate c778a680 is named 'Grundy County Courthouse', 530.7 m2, height 12.53 m, centroid 42.3610,-92.7733 matching published courthouse coordinates/address 706 G Ave.; NRHP point is ~290 m SE in error. Evidence converges, reassignment recorded. footprintProblem: reassigned outline merges tower and curved east bay into the main polygon and straightens the north front; tower/bay modelled from photos within/against that outline.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c778a680-ab89-41d9-a487-d4a88425ee37', 'version': 2, 'outline': [[-92.7733259, 42.361103], [-92.7734588, 42.3611031], [-92.7734589, 42.3610268], [-92.7734934, 42.3610268], [-92.7734935, 42.3609759], [-92.773459, 42.3609758], [-92.7734591, 42.3608996], [-92.7732932, 42.3608995], [-92.7732746, 42.360911], [-92.7731572, 42.3609109], [-92.7731572, 42.3609844], [-92.7731511, 42.3609878], [-92.7731461, 42.3609921], [-92.7731411, 42.3609998], [-92.7731397, 42.3610084], [-92.7731423, 42.3610173], [-92.7731487, 42.3610251], [-92.7731581, 42.3610308], [-92.7731728, 42.3610343], [-92.7731736, 42.3610832], [-92.773326, 42.3610822], [-92.7733259, 42.361103]]},
]
import math, sys
from pathlib import Path
REF="81000239"; NAME="Grundy County Courthouse"; GERS="c778a680-ab89-41d9-a487-d4a88425ee37"
ANG=0; EAVE=11.0; TOTAL=23.5
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.45, 0.22, 0.16, 1]; ACCENT=[0.35, 0.42, 0.5, 1]; TEXTURE="stone"
ANCHOR=(-92.77327287, 42.3610037)
WKB="010300000001000000160000009669ea2b7e3157c066be839f382e45406bb35659803157c0fb7d5aa0382e45403513c259803157c0617d4d20362e4540002b76ea803157c0617d4d20362e4540ca8ae1ea803157c074925275342e454000732d5a803157c0dfd27b74342e4540cad2985a803157c0db9145f5312e4540070ec3a27d3157c046d26ef4312e4540f574bf547d3157c022e2e654322e4540af2a56687b3157c08d221054322e4540af2a56687b3157c0df2ea0bc342e45407457c04e7b3157c0a3a025d9342e4540eba1c7397b3157c0a3ce37fd342e454062ecce247b3157c0686ecf3d352e454050afef1e7b3157c068caf385352e4540df69d7297b3157c026659cd0352e4540795caf447b3157c07fc40a12362e4540cd881c6c7b3157c0a36cdb41362e4540088ac4a97b3157c0fc9d375f362e45405c881fad7b3157c049916bf9372e454060c9552c7e3157c0781508f1372e45409669ea2b7e3157c066be839f382e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)

    s.walls(-15.3,9.5,-11.5,8.7,0,EAVE); s.roof_hip(-15.3,9.5,-11.5,8.7,EAVE,13.2,6.0,over=0.35)  # lower main hip
    s.walls(-15.3,-4.4,8.7,11.0,0,EAVE,sides="NEW")
    s.walls(-15.3,-9.8,8.7,11.2,EAVE,12.7,sides="NEW")       # west pavilion third-storey stone front
    s.pyramid(-12.55,9.95,3.0,1.55,12.7,15.2)                # west pavilion pyramidal roof
    s.walls(4.7,8.4,5.2,9.6,0,19.6)                          # slender clock tower, projecting NE (~2x eave)
    s.pyramid(6.55,7.4,2.05,2.4,19.6,TOTAL)                  # peaked tower roof
    s.cyl(9.5,0.5,3.1,0,8.6,mat="wall",seg=16); s.cone(9.5,0.5,3.4,8.6,10.4,seg=16)

    N=((-4.4,8.7),(2.5,8.7)); NW=((-15.3,11.0),(-4.4,11.0)); W=((-15.3,-11.5),(-15.3,11.0)); S=((-15.3,-11.5),(9.5,-11.5)); E=((9.5,-11.5),(9.5,-2.6))
    s.win(N,0.5,2.2,0.6,4.2,kind="arch"); s.steps(N,0.5,w=3.2,top=0.6)
    for seg,ts in [(N,[0.15,0.85]),(NW,[0.2,0.5,0.8]),(W,[0.2,0.45,0.7,0.9]),(S,[0.15,0.35,0.55,0.75,0.9]),(E,[0.3,0.7])]:
        for t in ts:
            s.win(seg,t,1.5,1.4,4.4,kind="arch"); s.win(seg,t,1.5,5.6,9.2,kind="arch")
    TN=((4.7,9.6),(8.4,9.6)); TE=((8.4,5.2),(8.4,9.6))
    for seg in (TN,TE):
        s.win(seg,0.5,1.4,5.6,9.2,kind="arch"); s.win(seg,0.5,1.5,13.6,15.8,kind="arch")  # belfry arch
        s.win(seg,0.5,2.3,16.3,18.6,kind="disc")             # large clock face high on tower
    for t in (0.25,0.5,0.75): s.win(((-15.3,11.2),(-9.8,11.2)),t,1.2,11.25,12.45,kind="arch")  # pavilion 3rd storey
    s.dormer(-1.0,7.2,"N",10.2,w=2.2,h=2.2,depth=1.8)

    s.band(-15.3,9.5,-11.5,8.7,1.1,1.45); s.band(-15.3,9.5,-11.5,8.7,5.0,5.35); s.band(-15.3,9.5,-11.5,8.7,10.55,11.0)
    s.band(4.7,8.4,5.2,9.6,11.6,12.0); s.band(4.7,8.4,5.2,9.6,15.9,16.2); s.band(4.7,8.4,5.2,9.6,19.0,19.6)
    for u,v in ((4.7,9.6),(8.4,9.6),(8.4,5.2)): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,19.6,mat="trim")  # tower corner pilasters
    s.box(6.45,6.65,7.3,7.5,TOTAL,TOTAL+0.7,mat="trim")      # finial
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
