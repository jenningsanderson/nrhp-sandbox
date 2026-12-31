#!/usr/bin/env python3
"""Deming School, 715 W Fifth Ave, Cheyenne (05000701). Evidence
read/seen: NPS nomination Section 7 continuation sheets + Photos
(north facade entrance, south/playground side with east addition)
fetched paced to shared Wyoming NPS cache 2026-12-31. 1945 Art
Deco/International one-story flat-roofed common-bond tan brick school,
about 280x57 ft original component, 1952 east/west end additions
85x25 ft forming a capital-I plan with east/west entrances, 1948
gymnasium/auditorium with rounded brick south wall, brick parapet
with fluted cast-stone coping, geometric decorative brick band above
windows, cast-stone sill band with lighter brick below, north main
entrance with pilasters, raised parapet, geometric ornament and
'Deming School A.D. 1945' signboard, regularly spaced pilasters,
window banks of narrow two-light units with opaque panels above
alternating with glass block, tall rectangular chimney near north
side, south doors to playground, some south windows filled/awnings.
Match: top candidate 2469b849 v2 point-in-footprint score 90,
1660.4 m2, 83 m long with rounded south gym wall in outline.
footprintProblem: none. Frame u east along north facade (ANG 0),
v north (front v>0); origin = footprint ring vertex-mean.
Stage 1 massing, 2 openings, 3 materials (brick texture carries
the tan colour). No arguments; candidate.gltf ==
rounds/stage-5.gltf. No generator, no photo textures, no Mapillary.
Stage 5 fix (judge HELD 3.3): near-continuous north window banks
with large opaque upper panels, patterned geometric band, taller
pilastered entrance with signboard lettering, reduced base band,
lighter tan brick. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '2469b849-53f2-4519-85e4-9aa9133b2243', 'version': 2, 'outline': [[-104.829739, 41.1504426], [-104.8298327, 41.1504434], [-104.8298359, 41.1502308], [-104.8297519, 41.1502301], [-104.8297515, 41.1502571], [-104.8296099, 41.1502559], [-104.8296105, 41.1502183], [-104.8295967, 41.150218], [-104.8295974, 41.150205], [-104.8295829, 41.1501867], [-104.8295465, 41.1501717], [-104.8295285, 41.1501622], [-104.8295096, 41.1501537], [-104.8294882, 41.1501494], [-104.8294659, 41.1501479], [-104.8294452, 41.1501495], [-104.8294259, 41.1501538], [-104.8294096, 41.1501604], [-104.829396, 41.1501683], [-104.8293966, 41.1501757], [-104.8293891, 41.150176], [-104.8293885, 41.1502099], [-104.8293764, 41.1502098], [-104.829376, 41.1502347], [-104.8293878, 41.1502348], [-104.8293875, 41.1502543], [-104.829025, 41.1502511], [-104.8290253, 41.1502346], [-104.8289618, 41.150234], [-104.8289616, 41.1502509], [-104.8289307, 41.1502506], [-104.8289313, 41.1502109], [-104.8288494, 41.1502102], [-104.828846, 41.1504353], [-104.828924, 41.1504359], [-104.8289246, 41.1503972], [-104.8297396, 41.1504042], [-104.829739, 41.1504426]]}]
import sys
from pathlib import Path
REF="05000701"; NAME="Deming School"
GERS="2469b849-53f2-4519-85e4-9aa9133b2243"
ANG=0; EAVE=5.3; TOTAL=8.6
WALL=[0.80, 0.66, 0.48, 1]; ROOF=[0.44, 0.41, 0.38, 1]; ACCENT=[0.28, 0.36, 0.40, 1]
TEXTURE="brick"
ANCHOR=(-104.8293769, 41.1502409)
WKB="01030000000100000026000000cf4d9b711a355ac06d76ffb341934440b0e99cfa1b355ac01473b5ba41934440fee208081c355ac00c6d4ac33a934440cf92b6a71a355ac0fa2f6bbd3a934440a51309a61a355ac0f33ee99f3b934440053c1f5418355ac0f943d8953b934440c47aa35618355ac05fe16e5a3a934440a6d7c11c18355ac0a1a2ea573a9344402f76b11f18355ac00c59ddea399344408934e0e217355ac0a7655a5139934440b900344a17355ac0722486d33893444065a6b4fe16355ac0360cd58338934440f4ed6eaf16355ac0cb6f873c38934440bfdaac5516355ac0cb417518389344406c6924f815355ac01308e00b38934440bff451a115355ac060014c193893444025bd5e5015355ac0602f5e3d3893444043bf000c15355ac0bf93bb7438934440badbf5d214355ac0adb200b738934440781a7ad514355ac0b31314f5389344402b0a05b614355ac0725298f7389344406ccb80b314355ac08904f8133a934440c084c08014355ac0f44421133a9344409605137f14355ac0b89c01e43a934440e42c91b014355ac04d5cd8e43a934440840d4faf14355ac0ac4a6c883b93444040a4dfbe0e355ac01158946d3b9344409fc321c00e355ac023dd2ae33a9344408828cbb50d355ac0a65f22de3a934440f368f4b40d355ac0e8d8e66b3b934440a0c959330d355ac0299a62693b9344405e08de350d355ac059805b1c3a934440ca935ade0b355ac047437c163a934440e8da17d00b355ac0fcd4c27641934440a6b73f170d355ac07952cb7b4193444064f6c3190d355ac07ab42737409344408d8c1f741a355ac02c17e07140934440cf4d9b711a355ac06d76ffb341934440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

MAIN=(-31.0,38.0,1.0,17.8)     # 1945 component, north front v=17.8
ADD_W=(-38.4,-31.0,-1.1,22.3)  # 1952 west addition
ADD_E=(38.0,44.4,-3.4,21.6)    # 1952 east addition
GYM=[(-19.5,1.5),(-19.5,-2.5),(-18.0,-5.5),(-15.0,-8.2),(-11.0,-9.7),
     (-7.0,-10.3),(-3.0,-9.4),(-0.5,-7.2),(0.0,1.5)]  # rounded south wall

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(3.0,8.0)
    # Stage 1 massing: I-plan bars + rounded gym, flat roofs/parapets.
    for (u0,u1,v0,v1) in (MAIN,ADD_W,ADD_E):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,5.3,mat="wall",cap="roof")
    s.prism(GYM,0,6.0,mat="wall",cap="roof")
    # Raised entrance parapet block, north centre.
    s.box(0.0,7.0,17.8,18.7,0,7.0,"wall")  # stage-5: taller entrance parapet
    if stage<2: return s
    # Stage 2 openings. North main entrance + signboard + steps.
    s.win(((5.0,18.7),(2.0,18.7)),0.5,2.7,0.8,3.7,"door")
    s.box(0.7,6.3,18.65,18.85,4.5,5.7,"trim")   # signboard panel
    s.win(((4.1,18.7),(2.9,18.7)),0.5,1.1,5.75,6.3,"disc",mat="trim")
    s.steps(((6.4,19.0),(0.6,19.0)),0.5,w=5.4,top=0.8,n=4)
    # North window banks with opaque upper panels, alternating glass
    # block, between pilasters (stage 3).
    for i,u in enumerate(range(-28,37,6)):
        if abs(u-3)<5: continue
        if i%2:
            s.win(((u+1.3,17.8),(u-1.3,17.8)),0.5,2.6,1.55,4.35,"rect",mat="trim")
        else:
            # stage-5: wide bank, narrow two-light units below a large
            # pale opaque upper panel (photographed proportions)
            s.win(((u+2.3,17.8),(u-2.3,17.8)),0.5,4.4,1.55,2.6,"rect")
            s.box(u-2.3,u+2.3,17.72,17.94,2.6,4.35,"trim")  # opaque panel
    # Addition north faces continue the bank rhythm.
    for u in (-34.7,41.2):
        v=22.3 if u<0 else 21.6
        s.win(((u+2.3,v),(u-2.3,v)),0.5,4.4,1.55,2.6,"rect")
        s.box(u-2.3,u+2.3,v-0.08,v+0.14,2.6,4.35,"trim")
    # East/west addition entrances with stoops, windows flanking.
    for u,sgn,vc in ((-38.4,-1,10.6),(44.4,1,9.1)):
        seg=((u,vc+1.35),(u,vc-1.35)) if sgn<0 else ((u,vc-1.35),(u,vc+1.35))
        s.win(seg,0.5,2.5,0.7,3.6,"door")
        s.steps(((u+sgn*0.4,vc+2.2),(u+sgn*0.4,vc-2.2)),0.5,w=4.2,top=0.7,n=3)
        for v in (vc-6.5,vc+6.5):
            seg=((u,v+1.6),(u,v-1.6)) if sgn<0 else ((u,v-1.6),(u,v+1.6))
            s.win(seg,0.5,3.4,1.55,2.6,"rect")
    # South side: playground doors, windows (some filled), awnings.
    s.win(((11.3,1.0),(8.7,1.0)),0.5,2.4,0.5,3.4,"door")
    for i,u in enumerate(range(-28,37,6)):
        if u<2 and u>-20: continue  # gym occupies south centre-west
        if i%3==2:
            s.box(u-1.7,u+1.7,0.85,1.05,1.7,4.3,"wall")  # filled window
        else:
            s.win(((u-2.0,1.0),(u+2.0,1.0)),0.5,3.8,1.55,2.6,"rect")
            s.box(u-2.0,u+2.0,0.86,1.08,2.6,4.35,"trim")  # opaque panel
            s.box(u-2.2,u+2.2,0.1,1.05,4.35,4.55,"roof")  # metal awning
    # Gym rounded south wall windows following the arc.
    for (u,v) in ((-16.5,-6.8),(-11.0,-9.6),(-5.5,-10.1),(-1.2,-7.6)):
        s.win(((u-1.6,v),(u+1.6,v)),0.5,3.0,2.0,4.9,"rect",mat="trim")
    s.chimney(-24.0,14.0,5.3,8.6,w=1.5,mat="wall")  # tall north chimney
    if stage<3: return s
    # Stage 3 materials: lighter base + sill band, geometric band above
    # windows, fluted cast-stone parapet coping, pilasters with caps.
    for (u0,u1,v0,v1) in (MAIN,ADD_W,ADD_E):
        s.band(u0,u1,v0,v1,0,1.4,mat="wall",off=0.06)   # stage-5: lighter brick, not stone plinth
        s.band(u0,u1,v0,v1,1.4,1.58,mat="trim",off=0.15)  # narrow cast-stone sill band
        s.band(u0,u1,v0,v1,4.45,4.9,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,5.05,5.3,mat="trim",off=0.18)
    for u in range(-31,40,6):  # north pilasters, stage-5 aligned to banks
        if abs(u-3)<4: continue
        s.box(u-0.35,u+0.35,17.6,18.05,0,5.3,"wall")
        s.box(u-0.45,u+0.45,17.55,18.1,4.9,5.3,"trim")
    for u in (-0.2,7.2):  # entrance pilasters
        s.box(u-0.4,u+0.4,17.7,18.8,0,7.0,"wall")
        s.box(u-0.5,u+0.5,17.65,18.85,6.5,7.0,"trim")
    if stage<5: return s
    # Stage 5 fix 2: geometric decorative band as a patterned strip
    # (alternating dark/cream blocks) above the north windows, and
    # glass-block grid divisions on the alternating north bays.
    i=0; u=-30.8
    while u<37.8:
        if not (0.0<u<7.0):
            s.box(u,u+0.5,17.8,17.98,4.5,4.88,"accent" if i%2 else "trim")
        u+=0.56; i+=1
    for i,u in enumerate(range(-28,37,6)):
        if abs(u-3)<5 or not i%2: continue
        for du in (-0.87,-0.29,0.29,0.87):
            s.box(u+du-0.05,u+du+0.05,17.8,18.02,1.55,4.35,"accent")
        for h in (2.25,2.95,3.65):
            s.box(u-1.3,u+1.3,17.8,18.02,h,h+0.1,"accent")
    # Stage 5 fix 3: entrance -- signboard with raised lettering on the
    # taller parapet, geometric disc panel below it, twin-leaf doors
    # with transom, long step flight with cheek walls.
    s.box(0.55,6.45,18.62,18.84,5.95,6.85,"trim")
    GLYPH={"D":"110101101101110","E":"111100110100111","M":"101111111101101",
     "I":"111010010010111","N":"101111111111101","G":"011100101101011",
     "S":"011100010001110","C":"011100100100011","H":"101101111101101",
     "O":"010101101101010","L":"100100100100111","A":"010101111101101",
     ".":"000000000000010","1":"010110010010111","9":"010101011001110",
     "4":"101101111001001","5":"111100110001110"," ":"000000000000000"}
    for row,word in enumerate(("DEMING SCHOOL","A.D. 1945")):
        pitch=5.6/len(word); px=pitch*0.26; top=6.8-row*0.46
        for ci,ch in enumerate(word):
            cu=6.3-(ci+0.5)*pitch
            for k,bit in enumerate(GLYPH[ch]):
                if bit=="1":
                    gu=cu+(1-k%3)*pitch*0.27; gh=top-(k//3)*0.072
                    s.box(gu-px/2,gu+px/2,18.84,18.96,gh-0.034,gh+0.034,"accent")
    s.box(0.7,6.3,18.62,18.8,4.55,5.9,"wall")             # geometric panel, brick
    s.win(((4.15,18.8),(2.85,18.8)),0.5,1.25,4.7,5.7,"disc",mat="trim")
    for du in (-2.2,-1.5,1.5,2.2):
        s.box(3.5+du-0.14,3.5+du+0.14,18.8,18.92,5.06,5.34,"trim")
    s.box(2.05,4.95,18.62,18.78,3.7,4.45,"accent")        # transom
    s.box(2.05,4.95,18.78,18.86,4.02,4.12,"trim")
    s.box(3.45,3.55,18.62,18.8,0.8,3.7,"trim")            # door leaf division
    s.box(0.35,0.75,18.7,20.9,0,1.0,"wall"); s.box(6.25,6.65,18.7,20.9,0,1.0,"wall")
    s.box(0.35,0.75,18.7,20.9,1.0,1.15,"trim"); s.box(6.25,6.65,18.7,20.9,1.0,1.15,"trim")
    # Stage 5 fix 4: addition entrances get opaque-panel banks above
    # the flanking windows and stoop cheek walls; gym arc windows get
    # glass-block grids; chimney cap chunkier.
    for u,sgn,vc in ((-38.4,-1,10.6),(44.4,1,9.1)):
        for v in (vc-6.5,vc+6.5):
            s.box(min(u,u+sgn*0.16),max(u,u+sgn*0.16),v-1.7,v+1.7,2.6,4.35,"trim")
        s.box(min(u,u+sgn*2.0),max(u,u+sgn*2.0),vc-2.35,vc-1.95,0,0.85,"wall")
        s.box(min(u,u+sgn*2.0),max(u,u+sgn*2.0),vc+1.95,vc+2.35,0,0.85,"wall")
    for (u,v) in ((-16.5,-6.8),(-11.0,-9.6),(-5.5,-10.1),(-1.2,-7.6)):
        for du in (-1.0,0.0,1.0):
            s.box(u+du-0.04,u+du+0.04,v-0.18,v+0.02,2.0,4.9,"accent")
        for h in (2.95,3.9):
            s.box(u-1.5,u+1.5,v-0.18,v+0.02,h,h+0.08,"accent")
    s.box(-25.0,-23.0,13.0,15.0,7.9,8.35,"wall")
    s.box(-25.12,-22.88,12.88,15.12,8.35,8.6,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One story, parapet 5.3 m (footprint height 4.78 m), gym 6.0 m, entrance parapet 7.0 m (stage-5), chimney 8.6 m; pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
