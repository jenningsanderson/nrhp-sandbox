#!/usr/bin/env python3
""" Marion County Courthouse and Sheriff's House (Adams and Jefferson Sts., Fairmont).
Evidence: Section7: Marion County Courthouse rectangular two-story raised basement, monumental porticoes + dome, hexastyle front Corinthian portico paired outer columns, tetrastyle east/west porticoes, stone; Sheriff's house behind facing Adams square hipped roof, hipped dormers, Palladian front dormer, one-story full-width front porch 3 square stone columns, dentiled cornice, paneled chimneys. Exact-name candidate score107.6, footprint 1559m2 merged courthouse+sheriff - flag merged complex; model courthouse block+dome+porticoes and sheriff house volume.
MATCH: Top candidate score 107.6, dist 0.0m, area 1559.9m2, name Marion County Courthouse, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.71 'Marion County Courthouse'"]; flag: exact-name; merged courthouse+sheriff footprint.
Frame u at 25 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="79003149"; NAME="Marion County Courthouse and Sheriff's House"; GERS="02c6d325-e3eb-4c83-a14b-a24706260eba"
ANG=25; EAVE=11.0; TOTAL=20.6
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.67, 0.69, 0.67, 1]; ACCENT=[0.22, 0.28, 0.32, 1]; TEXTURE="ashlar"
ANCHOR=(-80.143293415, 39.485011535)
FOOTPRINTS=[
 {'gersId': '02c6d325-e3eb-4c83-a14b-a24706260eba', 'version': 2, 'outline': [[-80.1435027, 39.4851215], [-80.1435171, 39.4851162], [-80.1434912, 39.4850743], [-80.1435203, 39.4850636], [-80.1435227, 39.4850674], [-80.1435725, 39.4850492], [-80.143549, 39.4850109], [-80.1435441, 39.4850126], [-80.1435169, 39.4849678], [-80.143552, 39.4849551], [-80.1434906, 39.4848535], [-80.1434546, 39.4848665], [-80.1434284, 39.4848233], [-80.1434345, 39.4848211], [-80.1434113, 39.484783], [-80.1433622, 39.4848008], [-80.1433652, 39.4848057], [-80.1432674, 39.4848413], [-80.1432515, 39.4848153], [-80.1430897, 39.4848742], [-80.1431099, 39.4849073], [-80.1430097, 39.4849439], [-80.1430061, 39.4849379], [-80.1429713, 39.4849508], [-80.1429909, 39.4849824], [-80.1429987, 39.4849795], [-80.1430331, 39.4850346], [-80.1429911, 39.4850503], [-80.1430426, 39.4851326], [-80.1430828, 39.4851176], [-80.1431161, 39.4851708], [-80.1431083, 39.4851737], [-80.1431317, 39.4852113], [-80.1431938, 39.4851882], [-80.1431905, 39.485183], [-80.1432124, 39.4851749], [-80.1432395, 39.4852186], [-80.1434735, 39.4851323], [-80.143488, 39.4851269], [-80.1435027, 39.4851215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000028000000d0d8f2252f0954c0118b187618be4340acba58622f0954c041e1a24918be4340e2d0b6f52e0954c0a75027ea16be4340fab3c46f2f0954c0713d659016be4340f4aed5792f0954c089ad45b016be4340b806b64a300954c0b979991716be4340e71725e82f0954c00dda50d614be434029c297d32f0954c0ef9293e414be434017fb81612f0954c0794ec46c13be4340a051baf42f0954c0a3433b0213be4340249232f32e0954c0f2ecf2ad0fbe43407ddd335c2e0954c08736001b10be434054d44fee2d0954c05eeb9cb00ebe43408fa7e5072e0954c09374289e0ebe43401ed896a62d0954c011548d5e0dbe4340e31ea6d82c0954c08e89def30dbe43409c583be52c0954c00b35f91c0ebe43404f65074b2b0954c004a09b470fbe434097e656082b0954c0db0c816d0ebe43403f79b361280954c04bd6975b10be4340f70e6db6280954c0bc8b417111be4340b0202812270954c0857247a412be434039a80e03270954c0a38bf27112be434010711871260954c0a31529de12be43400ac84dc3260954c05b913de713be4340b7f704e4260954c07fdde9ce13be4340b6af4d74270954c0d736209d15be43409f8724c4260954c01eb5d32016be4340d43b269c270954c09a9c35d318be4340b0a7c244280954c0655b615518be4340fd416ed0280954c0b17ca7131abe43405012b7af280954c08d30fb2b1abe434056a1dc11290954c0289364671bbe43405cff53162a0954c0dbb39da51abe434044a67c082a0954c09fc9fe791abe43406d9857642a0954c0872b0c361abe4340b5ff01d62a0954c09934a1a41bbe4340ee9579ab2e0954c0db5db1d018be434095d74ae82e0954c076f464a318be4340d0d8f2252f0954c0118b187618be4340",-80.143293415,39.485011535)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-18.92,21.5,-19.18,4.8,0,11.0)
    for _rv in range(-189,46,23):  # flat roof: long strips + parapet (stage-6, reads flat not hip)
        s.box(-18.72,21.3,_rv/10,min(_rv/10+2.3,4.6),11.0,11.22,mat='roof')
    s.band(-18.92,21.5,-19.18,4.8,11.0,11.45,mat='trim',off=0.08)  # flat roof parapet (not segmented pitched cap)
    s.walls(-8.5,10.5,9.2,17.59,0,7.6)  # stage-6: gap separates Sheriff's House
    s.roof_hip(-8.5,10.5,9.2,17.59,7.6,10.4,inset=3.71,over=0.35)
    s.box(-7.2,9.78,-22.38,-19.18,0,0.35,mat='trim')  # porch deck
    s.roof_gable(-7.2,9.78,-22.38,-19.18,10.6,11.9,axis='v',over=0.3)  # shallow pediment over flat roof
    # --- openings/features ---
    W(((21.5,-19.18),(-18.92,-19.18)),[0.056, 0.167, 0.278, 0.389, 0.611, 0.722, 0.833, 0.944],1.05,1.6,5.2)  # front bays story 1
    W(((-18.92,4.8),(21.5,4.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.6,5.2)  # rear bays
    W(((21.5,4.8),(21.5,-19.18)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.6,5.2)  # side bays
    W(((-18.92,-19.18),(-18.92,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.6,5.2)  # side bays
    W(((21.5,-19.18),(-18.92,-19.18)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,6.4,10.2)  # front bays story 2
    W(((-18.92,4.8),(21.5,4.8)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,6.4,10.2)  # rear bays
    W(((21.5,4.8),(21.5,-19.18)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,6.4,10.2)  # side bays
    W(((-18.92,-19.18),(-18.92,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,6.4,10.2)  # side bays
    W(((11.88,6.0),(-9.3,6.0)),[0.25,0.5,0.75],0.95,1.1,3.1)  # secondary volume front
    W(((11.88,17.59),(11.88,6.0)),[0.3,0.7],0.95,1.1,3.1)
    W(((21.5,-19.18),(-18.92,-19.18)),[0.5],2.2,0.25,2.7,'door')  # main entrance
    s.column(-7.2,-22.13,0.35,10.6,r=0.22,mat='trim')  # porch/portico column
    s.column(-3.8,-22.13,0.35,10.6,r=0.22,mat='trim')  # porch/portico column
    s.column(-0.41,-22.13,0.35,10.6,r=0.22,mat='trim')  # porch/portico column
    s.column(2.99,-22.13,0.35,10.6,r=0.22,mat='trim')  # porch/portico column
    s.column(6.38,-22.13,0.35,10.6,r=0.22,mat='trim')  # porch/portico column
    s.column(9.78,-22.13,0.35,10.6,r=0.22,mat='trim')  # porch/portico column
    s.steps(((9.78,-22.38),(-7.2,-22.38)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-5.45,11.59,7.8,11.0,w=1.1,mat='wall')
    s.chimney(8.03,11.59,7.8,11.0,w=1.1,mat='wall')
    # Broad domed belvedere (photo): octagonal drum + stepped dome profile, NOT a cone
    s.cyl(1.29,-7.19,5.3,11.25,13.5,mat='wall',seg=8)  # octagonal drum
    s.cyl(1.29,-7.19,5.65,13.5,13.85,mat='trim',seg=8)  # drum cornice
    for _r,_h0,_h1 in [(5.05,13.85,14.8),(4.6,14.8,15.65),(3.9,15.65,16.45),(2.95,16.45,17.1),(1.85,17.1,17.65)]:
        s.cyl(1.29,-7.19,_r,_h0,_h1,mat='roof',seg=16)  # dome shell course
    s.cyl(1.29,-7.19,1.0,17.65,18.75,mat='trim',seg=8)  # lantern
    s.cone(1.29,-7.19,1.2,18.75,19.25,mat='roof',seg=8)  # lantern cap
    s.column(1.29,-7.19,19.25,20.35,r=0.17,mat='trim')  # crowning figure (statue)
    s.box(1.05,1.53,-7.35,-7.03,19.9,20.6,mat='trim')  # figure torso/head block
    # --- materials/refinement ---
    s.band(-18.92,21.5,-19.18,4.8,10.58,11.0,mat='trim',off=0.07)  # cornice/eave band
    s.band(-18.92,21.5,-19.18,4.8,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-8.5,10.5,9.2,17.59,7.18,7.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-8.5,10.5,9.2,17.59,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-18.92,21.5,-19.18,4.8,5.8,6.08,mat='trim',off=0.05)  # floor band
    # --- stage-5 fix: balustrade, side porticoes, paired columns, Sheriff's House ---
    for _seg,_n in [(((-18.5,-18.78),(21.1,-18.78)),26),(((21.1,4.4),(-18.5,4.4)),26),
                    (((21.1,-18.78),(21.1,4.4)),15),(((-18.5,4.4),(-18.5,-18.78)),15)]:
        s.rail(_seg,11.45,12.05,n=_n)  # roof balustrade (photo)
    s.brackets(((21.5,-19.18),(-18.92,-19.18)),11.0,n=28)  # dentiled main cornice
    for _u in (-6.35,8.93):
        s.column(_u,-22.13,0.35,10.6,r=0.22,mat='trim')  # paired outer hexastyle columns
    s.steps(((9.78,-22.38),(-7.2,-22.38)),0.5,w=7.0,top=0.35,n=3)  # monumental front steps
    for _side,_uw in ((-1,-18.92),(1,21.5)):  # tetrastyle east/west porticoes
        _uo=_uw+_side*2.7; _a,_b=min(_uw,_uo),max(_uw,_uo)
        s.box(_a,_b,-13.2,-1.2,0,0.35,mat='trim')
        s.box(_a-0.15,_b+0.15,-13.45,-0.95,10.25,10.7,mat='trim')  # entablature
        s.roof_gable(_a,_b,-13.45,-0.95,10.7,11.95,axis='u',over=0.15,gable='trim')  # pediment
        for _v in (-12.1,-8.85,-5.6,-2.35):
            s.column(_uo-_side*0.35,_v,0.35,10.25,r=0.24,mat='trim')
    # Sheriff's House, separately readable behind courthouse: full-width porch, 3 square columns
    s.box(-8.5,10.5,6.9,9.2,0,0.3,mat='trim')  # porch deck
    s.roof_hip(-8.5,10.5,6.9,9.2,3.55,4.25,inset=1.0,over=0.2)  # porch hip roof
    s.box(-8.65,10.65,6.75,9.3,3.3,3.55,mat='trim')
    for _u in (-7.6,1.0,9.6):
        s.box(_u-0.24,_u+0.24,7.05,7.53,0.3,3.3,mat='trim')  # square stone column
    W(((10.5,9.2),(-8.5,9.2)),[0.5],1.7,0.25,2.9,'door')  # sheriff entrance
    W(((10.5,9.2),(-8.5,9.2)),[0.14,0.32,0.68,0.86],1.0,1.0,3.0)
    W(((10.5,9.2),(-8.5,9.2)),[0.14,0.32,0.5,0.68,0.86],1.0,4.5,6.8)  # sheriff upper front
    W(((-8.5,17.59),(10.5,17.59)),[0.2,0.5,0.8],1.0,1.0,3.0)
    W(((-8.5,17.59),(10.5,17.59)),[0.2,0.5,0.8],1.0,4.5,6.8)
    s.dormer(1.0,9.9,'S',6.9,w=2.3,h=1.7,depth=1.7)  # Palladian front dormer
    W((( -0.15,9.9),(2.15,9.9)),[0.5],1.1,7.15,8.45,'arch')
    for _u in (-5.2,7.2):
        s.dormer(_u,9.9,'S',6.9,w=1.25,h=1.45,depth=1.5)  # hipped-roof dormers (gable cap approx.)
    s.brackets(((10.5,9.2),(-8.5,9.2)),7.6,n=18)  # sheriff dentiled cornice
    # --- stage-6 fix: flat roof parapet cap, sheriff legibility, sash rails ---
    s.band(-18.92,21.5,-19.18,4.8,11.35,11.62,mat='trim',off=0.16)  # raised parapet coping over flat roof
    for _u in (-15.2,-10.7,-6.2,8.7,13.2,17.7):  # front sash meeting rails + sills
        for _h in (3.4,8.3):
            s.box(_u-0.55,_u+0.55,-19.36,-19.16,_h,_h+0.13,mat='trim')
    for _u in (-8.5,10.5):  # sheriff quoins (visible ends)
        for _h in (0.9,2.2,3.5,4.8,6.1):
            s.box(_u-0.28,_u+0.28,9.05,9.45,_h,_h+0.55,mat='trim')
            s.box(_u-0.28,_u+0.28,17.25,17.65,_h,_h+0.55,mat='trim')
    for _u in (-5.45,8.03):  # paneled sheriff chimneys: panel strips
        s.box(_u-0.62,_u+0.62,11.0,12.18,10.55,10.8,mat='trim')
    W(((-8.5,17.59),(10.5,17.59)),[0.2,0.5,0.8],1.0,4.5,6.8)  # sheriff rear upper (visible)
    for _seg in [((-8.5,9.2),(-8.5,17.59)),((10.5,17.59),(10.5,9.2))]:
        W(_seg,[0.3,0.7],1.0,1.0,3.0); W(_seg,[0.3,0.7],1.0,4.5,6.8)  # sheriff side sash
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 monumental stories raised basement + dome; sheriff 2-story hip.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
