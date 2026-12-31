#!/usr/bin/env python3
"""Mabel Fincher School (Triumph High School), 2201 Morrie Ave, Cheyenne
(05000700). Evidence read/seen: NPS nomination Section 7 continuation
sheets + Photos (north side, entrance detail, west entrance with
AD 1940 inscription) fetched paced to shared Wyoming NPS cache
2026-12-31. 1940 Art Deco one-story flat-roofed ell-shaped brick
school, long N-S component facing Morrie Ave (west) about 220x57 ft,
short E-W component facing E 23rd St (north) about 135x40 ft, full
basement, glazed-brick bands (dark brown base, tan middle with red
rows, chevron header band, cream band, fluted terra-cotta coping),
inscription extension + main west entrance with ornate terra-cotta
floral panel, similar north entrance, windowless south entrance
extension, alternating large 8-light and glass-block windows,
concrete stringer at sill level, brick chimneys. Detached 2001 metal
multipurpose building SE is noncontributing and NOT modelled.
Match: top candidate a44ac334 (245.9 m2) is that detached metal
building; reassigned to 0387d95c v2 named "Poder Academy" (1317.5 m2,
9.7 m from NRHP point) whose ell plan 65.5 m long x 39 m deep matches
the documented 220 ft / 135 ft components. footprintProblem: none
(ell footprint itself matches; reassignment recorded).
Frame u NNW along Morrie Ave front (ANG 117), v WSW (front v>0);
origin = footprint ring vertex-mean. Stage 1 massing, 2 openings,
3 materials (brick texture carries the tan colour). No arguments;
candidate.gltf == rounds/stage-5.gltf. No generator, no photo
textures, no Mapillary. Stage 5 fix (judge HELD 3.2): raised
terra-cotta floral relief panels, inscription lettering, polychrome
chevron/red-row banding, larger window bays, lighter tan brick,
muted roof, entrance cheek walls. Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '0387d95c-0837-4ed5-b353-44429528e33b', 'version': 2, 'outline': [[-104.8074232, 41.1431883], [-104.8078336, 41.1430368], [-104.8074903, 41.1425056], [-104.8073213, 41.1425702], [-104.8076056, 41.1430146], [-104.8074903, 41.143055], [-104.8074768, 41.1430267], [-104.8073749, 41.1430631], [-104.8073991, 41.1431015], [-104.8073722, 41.1431096], [-104.8074232, 41.1431883]]}]
import sys
from pathlib import Path
REF="05000700"; NAME="Mabel Fincher School"
GERS="0387d95c-0837-4ed5-b353-44429528e33b"
ANG=117; EAVE=5.4; TOTAL=7.6
WALL=[0.78, 0.62, 0.44, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16, 0.24, 0.32, 1]
TEXTURE="brick"
ANCHOR=(-104.8074787, 41.1429671)
WKB="0103000000010000000b00000007825bd2ac335ac0bdd584fe539244400927b38bb3335ac0ef0fa5074f9244409595cbebad335ac099bf9d9f3d9244404f37f526ab335ac02d3185bd3f924440410466cfaf335ac0deec6a4d4e9244409595cbebad335ac0bf4351a04f924440d7112cb3ad335ac0377aebb24e9244401fc7c507ac335ac0d7e143e44f9244407854466dac335ac01841632651924440c6ac72fcab335ac030df556a5192444007825bd2ac335ac0bdd584fe53924440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

MAIN=(-45.0,20.4,7.5,23.5)   # long N-S component, west front v=23.5
WING=(5.5,20.4,-15.0,7.5)    # short E-W north component, east face v=-15

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-12.0,12.0)
    # Stage 1 massing: ell plan, flat roof behind parapet.
    for (u0,u1,v0,v1) in (MAIN,WING):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,5.4,mat="wall",cap="roof")
    # Inscription extension (west, taller) + south entrance extension.
    s.box(14.5,19.5,23.5,24.6,0,6.9,"wall")
    s.box(-46.2,-45.0,11.0,17.0,0,4.6,"wall")
    if stage<2: return s
    # Stage 2 openings. West main entrance south of inscription tower,
    # terra-cotta floral panel above (trim panel, abstracted).
    s.box(9.0,13.5,23.5,24.4,0,6.6,"trim")
    s.win(((12.6,24.4),(9.9,24.4)),0.5,2.4,0.9,3.6,"door")
    s.box(10.0,12.5,24.35,24.55,4.2,6.3,"wall")
    s.steps(((13.2,24.7),(9.3,24.7)),0.5,w=3.6,top=0.9,n=4)
    s.box(15.0,19.0,24.55,24.75,4.6,6.5,"trim")  # inscription panel
    # West front: alternating 8-light and glass-block windows, basement.
    u=-41.0
    i=0
    while u<6.0:
        if i%2==0:
            s.win(((u+1.8,23.5),(u-1.8,23.5)),0.5,3.6,1.55,4.35,"rect")
        else:
            s.win(((u+1.0,23.5),(u-1.0,23.5)),0.5,2.0,1.55,4.35,"rect",mat="trim")
        s.win(((u+0.7,23.5),(u-0.7,23.5)),0.5,1.3,0.35,1.15,"rect")
        u+=5.9; i+=1
    # North side (u=20.4): entrance with floral panel + windows.
    s.box(20.4,21.3,-5.0,-0.5,0,6.6,"trim")
    s.win(((21.3,-1.4),(21.3,-4.1)),0.5,2.4,0.9,3.6,"door")
    s.box(21.25,21.45,-4.0,-1.5,4.2,6.3,"wall")
    s.steps(((21.6,-0.8),(21.6,-4.7)),0.5,w=3.6,top=0.9,n=4)
    for i,v in enumerate((-12.5,2.5,8.5,14.5,19.5)):
        mat="trim" if i%2 else "accent"
        s.win(((20.4,v+1.6),(20.4,v-1.6)),0.5,3.2,1.55,4.35,"rect",mat=mat)
    # South end: entrance only, no windows; low flanking walls.
    s.win(((-46.2,15.3),(-46.2,12.7)),0.5,2.3,0.7,3.4,"door")
    s.box(-46.6,-45.6,9.6,10.9,0,1.1,"wall")
    s.box(-46.6,-45.6,17.1,18.4,0,1.1,"wall")
    # East rear faces (undocumented elevation, regular rhythm labelled
    # in README): main rear v=7.5 and wing east v=-15.
    for u in range(-40,4,7):
        s.win(((u-1.5,7.5),(u+1.5,7.5)),0.5,3.0,1.55,4.35,"rect")
    for u in (9.0,15.0):
        s.win(((u-1.5,-15.0),(u+1.5,-15.0)),0.5,3.0,1.55,4.35,"rect")
    s.chimney(-37.0,15.0,5.4,7.6,w=1.3,mat="wall")
    s.chimney(-2.0,12.0,5.4,7.4,w=1.2,mat="wall")
    if stage<3: return s
    # Stage 3 materials: dark base, sill stringer, chevron band, cream
    # band + fluted coping, crenellated parapet, entrance pilasters.
    for (u0,u1,v0,v1) in (MAIN,WING):
        s.band(u0,u1,v0,v1,0,1.25,mat="roof",off=0.1)
        s.band(u0,u1,v0,v1,1.45,1.7,mat="trim",off=0.14)
        s.band(u0,u1,v0,v1,4.45,4.85,mat="trim",off=0.12)
        s.band(u0,u1,v0,v1,4.95,5.4,mat="trim",off=0.18)
    for u in range(-44,20,2):  # crenellation, west front
        s.box(u-0.35,u+0.35,23.15,23.65,5.4,5.75,"wall")
    for v in range(-14,23,2):  # crenellation, north side
        s.box(20.05,20.55,v-0.35,v+0.35,5.4,5.75,"wall")
    for u in (8.6,13.9,14.2,19.8):
        s.box(u-0.3,u+0.3,23.4,24.0,0,6.9,"wall")
    if stage<5: return s
    # Stage 5 fix 1: raised terra-cotta floral panels (pale panel +
    # darker geometric relief, not blank) over west + north doors,
    # with 4-light door divisions below.
    s.box(9.85,12.65,24.42,24.66,4.0,6.5,"trim")          # west panel
    s.box(21.32,21.56,-4.15,-1.35,4.0,6.5,"trim")        # north panel
    for du in (-1.05,-0.35,0.35,1.05):                   # west relief grid
        for h in (4.45,5.25,6.05):
            s.box(11.25+du-0.16,11.25+du+0.16,24.66,24.8,h-0.16,h+0.16,"accent")
    for dv in (-1.05,-0.35,0.35,1.05):                   # north relief grid
        for h in (4.45,5.25,6.05):
            s.box(21.56,21.7,-2.75+dv-0.16,-2.75+dv+0.16,h-0.16,h+0.16,"accent")
    s.win(((11.7,24.8),(10.8,24.8)),0.5,0.85,4.85,5.7,"disc",mat="roof")
    s.win(((21.7,-2.3),(21.7,-3.2)),0.5,0.85,4.85,5.7,"disc",mat="roof")
    for h in (1.7,2.6):                                  # 4-light door bars
        s.box(10.05,12.45,24.42,24.54,h,h+0.09,"trim")
        s.box(21.32,21.44,-4.0,-1.5,h,h+0.09,"trim")
    s.box(11.2,11.3,24.42,24.54,0.9,3.6,"trim")
    s.box(21.32,21.44,-2.8,-2.7,0.9,3.6,"trim")
    # Stage 5 fix 2: inscription lettering, raised dark pixels on the
    # pale panel of the taller west extension (reads from Morrie Ave;
    # first letter at the north/+u end, as seen facing the facade).
    s.box(14.85,19.15,24.58,24.78,4.45,6.65,"trim")
    GLYPH={"M":"101111111101101","A":"010101111101101","B":"110101110101110",
     "E":"111100110100111","L":"100100100100111","F":"111100110100100",
     "I":"111010010010111","N":"101111111111101","C":"011100100100011",
     "H":"101101111101101","R":"110101110101101","S":"011100010001110",
     "O":"010101101101010","D":"110101101101110","1":"010110010010111",
     "9":"010101011001110","4":"101101111001001","0":"010101101101010"," ":"000000000000000"}
    for row,word in enumerate(("MABEL FINCHER","SCHOOL AD 1940")):
        pitch=4.05/len(word); px=pitch*0.24; top=6.35-row*0.95
        for ci,ch in enumerate(word):
            cu=18.95-(ci+0.5)*pitch
            for k,bit in enumerate(GLYPH[ch]):
                if bit=="1":
                    gu=cu+(1-k%3)*pitch*0.27; gh=top-(k//3)*0.17
                    s.box(gu-px/2,gu+px/2,24.78,24.9,gh-0.075,gh+0.075,"accent")
    # Stage 5 fix 3: polychrome band system on west + north fronts:
    # dark base, red rows in the tan field, chevron header blocks
    # cycling cream/blue/dark-brown/tan, fluted cream coping.
    s.box(-45.0,20.4,23.5,23.68,0,1.2,"accent")
    s.box(20.4,20.58,-15.0,23.5,0,1.2,"accent")
    for h in (2.95,3.65):
        s.box(-45.0,20.4,23.5,23.62,h,h+0.14,"roof")
        s.box(20.4,20.52,-15.0,23.5,h,h+0.14,"roof")
    chev=("trim","accent","roof","wall")
    i=0; u=-44.7
    while u<20.2:
        s.box(u,u+0.52,23.5,23.72,4.45,4.87,chev[i%4]); u+=0.56; i+=1
    i=0; v=-14.7
    while v<23.2:
        s.box(20.4,20.62,v,v+0.52,4.45,4.87,chev[i%4]); v+=0.56; i+=1
    u=-44.7
    while u<20.2:                                        # coping flutes
        s.box(u,u+0.14,23.5,23.7,4.95,5.4,"accent"); u+=0.62
    v=-14.7
    while v<23.2:
        s.box(20.4,20.6,v,v+0.14,4.95,5.4,"accent"); v+=0.62
    # Stage 5 fix 5: long entrance flights with low brick cheek walls
    # (detail photo) and chunkier capped chimneys.
    s.box(8.85,9.25,24.4,26.6,0,1.05,"wall"); s.box(13.25,13.65,24.4,26.6,0,1.05,"wall")
    s.box(8.85,9.25,24.4,26.6,1.05,1.2,"trim"); s.box(13.25,13.65,24.4,26.6,1.05,1.2,"trim")
    s.box(21.3,23.5,-4.85,-4.45,0,1.05,"wall"); s.box(21.3,23.5,-1.05,-0.65,0,1.05,"wall")
    s.box(21.3,23.5,-4.85,-4.45,1.05,1.2,"trim"); s.box(21.3,23.5,-1.05,-0.65,1.05,1.2,"trim")
    # Glass-block bays get a dark grid so they read as glass block,
    # not blank tan panels (west alternating bays + north trim bays).
    u=-41.0; i=0
    while u<6.0:
        if i%2==1:
            for du in (-0.66,-0.22,0.22,0.66):
                s.box(u+du-0.035,u+du+0.035,23.5,23.66,1.55,4.35,"accent")
            for h in (2.25,2.95,3.65):
                s.box(u-1.0,u+1.0,23.5,23.66,h,h+0.07,"accent")
        u+=5.9; i+=1
    for i,v in enumerate((-12.5,2.5,8.5,14.5,19.5)):
        if i%2:
            for dv in (-1.06,-0.35,0.35,1.06):
                s.box(20.4,20.56,v+dv-0.035,v+dv+0.035,1.55,4.35,"accent")
            for h in (2.25,2.95,3.65):
                s.box(20.4,20.56,v-1.6,v+1.6,h,h+0.07,"accent")
    for (cu,cv) in ((-37.0,15.0),(-2.0,12.0)):
        s.box(cu-0.85,cu+0.85,cv-0.85,cv+0.85,6.9,7.35,"wall")
        s.box(cu-0.95,cu+0.95,cv-0.95,cv+0.95,7.35,7.6,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One story + full basement, parapet 5.4 m (footprint height 4.55 m), inscription/entrance towers 6.9 m, chimneys 7.6 m; stage-5 fix, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
