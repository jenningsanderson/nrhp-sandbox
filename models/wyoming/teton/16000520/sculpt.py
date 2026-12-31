#!/usr/bin/env python3
"""Alpenhof Lodge, 3255 W Village Dr, Teton Village (16000520). Section 7 read, photos in Text PDF viewed 2026-12-31 (Photos PDF placeholder): 1965 30-room 3-story concrete core + 1977 10-room 2-story frame addition, Swiss-Alpine, intersecting gable pitched shingle roofs, white stucco corners, wood shingle/siding walls, stone veneer base, long heart-cutout balconies S, picture windows, centre porte-cochere with bistro deck above, SW restaurant/bistro + exterior stair, large stone chimney W, simpler N elevation, non-contributing pool N (unmodelled). Named point-in-footprint candidate. Stage-5 fix (judge mean 2.70): deep solid light-wood balconies with heart-cutout abstraction, porte-cochere tied to bistro deck, white stucco corners/bands + stone veneer to sills, enlarged picture-window bands, larger stone chimney/sign/flags, SW stair. Pending re-judge."""
FOOTPRINTS=[
 {'gersId': '0d4c8287-b445-4f27-862c-979b508de2f5', 'version': 3, 'outline': [[-110.8268693, 43.5878321], [-110.8268666, 43.5880198], [-110.8271309, 43.5880203], [-110.8271307, 43.5880943], [-110.8272223, 43.5880944], [-110.8272224, 43.5880591], [-110.8272001, 43.588059], [-110.8272002, 43.58802], [-110.8272736, 43.5880201], [-110.8272735, 43.5880253], [-110.8273064, 43.5880253], [-110.8273065, 43.5880924], [-110.8273431, 43.5880924], [-110.8273431, 43.588099], [-110.827418, 43.5880988], [-110.827418, 43.5880922], [-110.8274666, 43.5880921], [-110.8274649, 43.5878017], [-110.8273477, 43.5877249], [-110.8271658, 43.5877855], [-110.827166, 43.5877264], [-110.827118, 43.5877263], [-110.8270699, 43.5877262], [-110.8270687, 43.587833], [-110.8268693, 43.5878321]]},
]
import math, sys
from pathlib import Path
REF="16000520"; NAME="Alpenhof Lodge"
GERS="0d4c8287-b445-4f27-862c-979b508de2f5"
ANG=0; EAVE=9.6; TOTAL=13.8
WALL=[0.6, 0.46, 0.32, 1]; ROOF=[0.45, 0.41, 0.37, 1]; ACCENT=[0.18, 0.22, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-110.82722467916666, 43.587965024999995)
WKB="010300000001000000190000004064366debb45bc0fe840e153ecb4540e749e361ebb45bc04233993b44cb4540b54071b6efb45bc02af1ca3f44cb454020819ab5efb45bc065bb8cac46cb45406741cd35f1b45bc0fa7a63ad46cb454031a13836f1b45bc0bf4e458545cb4540de2fb0d8f0b45bc02a8f6e8445cb4540a88f1bd9f0b45bc06cb2463d44cb45400736f80cf2b45bc001721d3e44cb45403dd68c0cf2b45bc03c5cbc6944cb454060f18a96f2b45bc03c5cbc6944cb45402b51f696f2b45bc059839c9c46cb45408f447930f3b45bc059839c9c46cb45408f447930f3b45bc0b8e7f9d346cb4540ca87a06af4b45bc08e684cd246cb4540ca87a06af4b45bc02f04ef9a46cb454011627836f5b45bc09a44189a46cb4540a005572ff5b45bc040040b163dcb4540ef7ac443f3b45bc0be45cc913acb4540a9d7d248f0b45bc011c8258e3ccb45403e97a949f0b45bc0777f619e3acb4540b5fb5580efb45bc0e2bf8a9d3acb4540620097b6eeb45bc04d00b49c3acb4540e5828eb1eeb45bc03a419b1c3ecb45404064366debb45bc0fe840e153ecb4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local m: intersecting-gable Swiss-Alpine lodge. East block x 4..28.8,
# y -14.6..6.1 (ridge E-W); west block x -19.5..4.8, y -18..14.3 plus
# diagonal SW restaurant front to (-9.9,-26.5)-(4.75,-19.8) (ridge N-S);
# porte-cochere x 4.7..12.5, y -26.4..-14.6 at south centre.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # (stage-5: no footprint prism base -- it walled the porte-cochere drive;
    # stone veneer is banded on the real walls below)
    s.box(4.0,28.8,-14.6,6.1,0,9.6,"wall")                           # east 3-story block
    s.box(-19.5,4.8,-18.0,14.3,0,9.6,"wall")                         # west block
    s.prism([(-19.4,-18.0),(-9.9,-26.5),(4.75,-19.8),(4.8,-18.0)],0,9.6,mat="wall")
    s.roof_gable(2.0,28.8,-14.6,6.1,9.6,13.8,axis="u",over=0.65)     # alpine eaves
    s.roof_gable(-19.5,4.8,-21.0,14.3,9.6,13.8,axis="v",over=0.65)
    # Porte-cochere tied to building: deck slab reaches south wall (y=-14.6),
    # pitched bistro cover sits on it, posts carry the outer edge.
    s.box(4.5,12.7,-26.6,-14.4,4.05,4.4,"trim")                      # bistro deck / porte roof slab
    s.roof_gable(5.0,12.2,-26.4,-14.8,4.4,6.6,axis="v",over=0.45)    # bistro pitched cover
    s.box(4.5,12.7,-26.6,-26.25,3.55,4.05,"wall")                    # porte fascia beam
    SE=((12.5,-14.6),(28.8,-14.6)); EE=((28.8,-14.6),(28.8,6.1))
    NE=((28.8,6.1),(4.0,6.1)); NW=((4.0,14.3),(-19.5,14.3))
    WW=((-19.5,14.3),(-19.5,-18.0))
    SW1=((-19.4,-18.0),(-9.9,-26.5)); SW2=((-9.9,-26.5),(4.75,-19.8))
    for h0 in (1.25,4.25,7.25):                                     # picture-window bands, E south
        for t in (0.11,0.29,0.47,0.65,0.83): s.win(SE,t,2.55,h0,h0+2.0,"rect")
    for h0 in (1.15,4.15,7.15):
        for t in (0.25,0.55,0.85): s.win(EE,t,2.3,h0,h0+1.95,"rect")
        for t in (0.15,0.35,0.55,0.75,0.92): s.win(NE,t,1.5,h0,h0+1.6,"rect")
        for t in (0.12,0.3,0.48,0.66,0.84): s.win(NW,t,1.5,h0,h0+1.6,"rect")
        for t in (0.15,0.38,0.62,0.85): s.win(WW,t,1.5,h0,h0+1.6,"rect")
    for h0 in (1.25,4.35):                                           # restaurant/bistro SW front
        for t in (0.25,0.55,0.85): s.win(SW1,t,2.2,h0,h0+2.05,"rect")
        for t in (0.2,0.45,0.7,0.9): s.win(SW2,t,2.3,h0,h0+2.05,"rect")
    s.seg((4.7,-14.6),(12.5,-14.6),0,3.4,"accent",off=0.06)           # recessed entrance shadow
    s.win(((4.7,-14.6),(12.5,-14.6)),0.5,2.2,0.1,3.1,"door")         # main entrance under porte
    s.win(EE,0.5,1.5,10.4,12.5,"rect")                               # east gable window, enlarged
    # Long deep balconies, E south: solid light-wood balustrade panels
    # (heart cut-outs abstracted as dark heart/diamond insets) + top rail.
    for h in (3.05,6.05):
        s.box(12.6,28.7,-16.9,-14.55,h,h+0.28,"trim")                # balcony deck, 2.3 m deep
        s.box(12.6,28.7,-16.95,-16.72,h+0.28,h+1.28,"trim")          # solid balustrade
        s.box(12.55,28.75,-17.0,-16.65,h+1.28,h+1.42,"wall")         # wood top rail
        for u in [13.6+1.55*i for i in range(10)]:                   # heart cut-out insets + posts
            s.box(u-0.17,u+0.17,-17.02,-16.9,h+0.62,h+0.98,"accent")
            s.box(u+0.62,u+0.8,-16.98,-16.68,h+0.28,h+1.42,"wall")
        for u in (14.5,19.0,23.5,27.5): s.box(u-0.16,u+0.16,-16.7,-14.6,h-0.55,h,"wall")  # corbels
    s.box(12.6,24.2,-16.9,-14.55,0.85,1.1,"trim")                    # ground balcony (cut short W)
    s.box(12.6,24.2,-16.95,-16.72,1.1,2.05,"trim")
    s.box(12.55,24.25,-17.0,-16.65,2.05,2.18,"wall")
    for u in [13.6+1.55*i for i in range(7)]:
        s.box(u-0.17,u+0.17,-17.02,-16.9,1.38,1.72,"accent")
    for h in (3.2,6.2):                                              # SW bistro balconies (diagonal)
        s.seg((-19.0,-19.9),(-10.2,-28.0),h,h+1.05,"trim",off=0.05)  # solid balustrade panels
        s.seg((-10.2,-28.0),(4.6,-21.2),h,h+1.05,"trim",off=0.05)
        s.rail(((-19.0,-19.9),(-10.2,-28.0)),h+1.05,h+1.2,n=14)
        s.rail(((-10.2,-28.0),(4.6,-21.2)),h+1.05,h+1.2,n=20)
    # SW exterior stair to bistro balcony (stepped boxes + rail)
    for i in range(7):
        s.box(-20.6+i*0.0,-19.4,-24.5+i*0.85,-23.7+i*0.85,0,0.45*(i+1),"trim")
    s.rail(((-20.5,-24.6),(-20.5,-18.8)),1.0,4.2,n=8)
    for (u,v) in ((28.8,-14.6),(28.8,6.1),(-19.5,14.3),(-19.5,-18.0),(12.5,-14.6),(4.0,-14.6)):
        s.box(u-0.75,u+0.75,v-0.75,v+0.75,0,9.6,"trim")              # white stucco corners, wider
    for h in (3.0,6.0,9.05):                                         # white stucco floor bands
        s.band(4.0,28.8,-14.6,6.1,h,h+0.5,mat="trim",off=0.07)
        s.band(-19.5,4.8,-18.0,14.3,h,h+0.5,mat="trim",off=0.07)
    s.band(4.0,28.8,-14.6,6.1,0,1.15,mat="trim",off=0.1)             # stone veneer to sills
    s.band(-19.5,4.8,-18.0,14.3,0,1.15,mat="trim",off=0.1)
    for u in range(6,29,3): s.box(u-0.05,u+0.05,-14.78,-14.6,0.05,1.1,"roof")  # stone joints S
    for u in range(-18,5,3): s.box(u-0.05,u+0.05,14.3,14.48,0.05,1.1,"roof")
    for (u,v) in ((5.2,-25.9),(12.0,-25.9)):                         # porte posts carry outer edge
        s.column(u,v,0,4.05,r=0.3,mat="wall")
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,0.7,"trim")              # stone post bases
    s.rail(((4.7,-26.4),(12.5,-26.4)),4.4,5.35,n=12)                # bistro deck rail
    s.rail(((4.7,-26.4),(4.7,-15.0)),4.4,5.35,n=12)
    s.rail(((12.5,-15.0),(12.5,-26.4)),4.4,5.35,n=12)
    s.chimney(-13.5,-8.0,10.5,15.4,w=2.1,mat="trim")                 # large stone chimney, W
    for h in (11.8,12.9,14.0): s.box(-14.62,-12.38,-9.12,-6.88,h,h+0.12,"roof")  # stone courses
    s.seg((-19.4,-18.0),(-9.9,-26.5),0,1.15,"trim",off=0.1)          # stone veneer, SW diagonal
    s.seg((-9.9,-26.5),(4.75,-19.8),0,1.15,"trim",off=0.1)
    s.box(14.5,23.5,-17.08,-16.95,1.18,1.98,"accent")                # Alpenhof sign on ground balustrade
    for i,u in enumerate([15.2+1.0*i for i in range(8)]):             # sign lettering bars
        s.box(u,u+0.55,-17.14,-17.07,1.42,1.78,"trim")
    for i,u in enumerate((15.5,19.0,22.5,26.0)):                     # alpine flags on top balcony rail
        s.column(u,-16.85,7.47,9.15,r=0.045,mat="wall")
        s.box(u,u+0.95,-16.92,-16.8,8.45,9.05,"trim" if i%2 else "accent")
    s.brackets(((12.5,-15.15),(28.8,-15.15)),9.6,n=13)               # eave brackets
    s.brackets(((-19.5,-14.0),(-19.5,14.0)),9.6,n=13)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,"clapboard",9.6,13.8,
 "3-story lodge; Overture height 5.03 m disregarded as below 3 stories, eave 9.6/ridge 13.8 photo-estimated; stage-5 pending re-judge (judge mean 2.70).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge","footprintProblem":"none",
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 2.70); anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
